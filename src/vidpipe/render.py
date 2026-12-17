"""Offline render of a brief to a preview MP4 with manifest (tickets C1.2-C1.5).

Layout, per brief:
    runs/<brief-id>/<run-id>/            finished run (manifest status "ready")
    runs/<brief-id>/.<run-id>.partial/   work in progress; never ready

A run is moved from .partial to its final name only after every check passes,
so an interrupted render can never be mistaken for a finished one. Prior runs
are never modified.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import textwrap
import time
from datetime import datetime, timezone
from pathlib import Path

from . import __version__
from .brief import DURATION_TOLERANCE, Brief
from .media import check_environment, extract_frame, mean_volume_db, probe, require

WIDTH, HEIGHT, FPS = 720, 1280, 30
# Distinct original stand-in palettes per beat (background, shape).
PALETTE = [
    ("0x1d3557", "0xe9c46a"),
    ("0x2a9d8f", "0xf4a261"),
    ("0x6d597a", "0xe76f51"),
    ("0x264653", "0xa8dadc"),
]
TONES_HZ = [440, 554, 659, 784]


class RenderError(RuntimeError):
    pass


def runs_root() -> Path:
    return Path(os.environ.get("VIDPIPE_RUNS_DIR", "runs"))


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _git_revision() -> str:
    try:
        rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, check=True)
        dirty = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout.strip()
        return rev.stdout.strip() + ("-dirty" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def _q(path: str) -> str:
    """Quote a path for an ffmpeg filter option value."""
    return "'" + path.replace("\\", "/").replace("'", r"'\''").replace(":", r"\:") + "'"


def build_ffmpeg_cmd(brief: Brief, work: Path, font: str, out_name: str) -> list[str]:
    """Build the ffmpeg command. Caption text goes through files, never the graph."""
    total = brief.duration
    cmd = [require("ffmpeg"), "-v", "error", "-y", "-nostdin"]
    cmd += ["-f", "lavfi", "-i", f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}:d={total:g}"]
    for i, s in enumerate(brief.scenes):
        tone = TONES_HZ[i % len(TONES_HZ)]
        cmd += ["-f", "lavfi", "-i", f"sine=frequency={tone}:sample_rate=48000:duration={s.duration:g}"]

    vf: list[str] = []
    for i, s in enumerate(brief.scenes):
        bg, fg = PALETTE[i % len(PALETTE)]
        on = f"enable='between(t,{s.start:g},{s.end:g})'"
        (work / f"caption_{i}.txt").write_text("\n".join(textwrap.wrap(s.line, 18)), encoding="utf-8")
        (work / f"visual_{i}.txt").write_text(f"stand-in: {s.visual}", encoding="utf-8")
        # Background, then a simple original shape that moves position per beat.
        vf.append(f"drawbox=x=0:y=0:w=iw:h=ih:color={bg}:t=fill:{on}")
        x = 160 + 120 * (i % 3)
        vf.append(f"drawbox=x={x}:y=360:w=280:h=280:color={fg}:t=fill:{on}")
        vf.append(
            f"drawtext=fontfile={_q(font)}:textfile=caption_{i}.txt:fontcolor=white:fontsize=56:"
            f"line_spacing=12:box=1:boxcolor=black@0.55:boxborderw=18:"
            f"x=(w-text_w)/2:y=h*0.68:{on}"
        )
        vf.append(
            f"drawtext=fontfile={_q(font)}:textfile=visual_{i}.txt:fontcolor=white@0.8:fontsize=28:"
            f"x=(w-text_w)/2:y=300:{on}"
        )
    (work / "watermark.txt").write_text("FIXTURE - NOT FOR PUBLICATION", encoding="utf-8")
    vf.append(f"drawtext=fontfile={_q(font)}:textfile=watermark.txt:fontcolor=white@0.6:fontsize=24:x=(w-text_w)/2:y=60")

    n = len(brief.scenes)
    audio_in = "".join(f"[{i + 1}:a]" for i in range(n))
    graph = f"[0:v]{','.join(vf)}[v];{audio_in}concat=n={n}:v=0:a=1,volume=0.3[a]"
    (work / "filtergraph.txt").write_text(graph, encoding="utf-8")
    cmd += ["-filter_complex_script", "filtergraph.txt", "-map", "[v]", "-map", "[a]"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", "-crf", "23"]
    cmd += ["-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-t", f"{total:g}", out_name]
    return cmd


def _avg_rgb(video: Path, at: float) -> tuple[int, int, int]:
    out = subprocess.run(
        [require("ffmpeg"), "-v", "error", "-ss", f"{at:.3f}", "-i", str(video), "-frames:v", "1",
         "-vf", "scale=1:1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True, check=True,
    )
    r, g, b = out.stdout[:3]
    return (r, g, b)


def verify(brief: Brief, work: Path, video: Path) -> list[dict]:
    """Run C1.3 checks on the encoded preview. Returns a list of check records."""
    checks: list[dict] = []

    def add(name: str, ok: bool, detail: str) -> None:
        checks.append({"check": name, "pass": bool(ok), "detail": detail})

    info = probe(video)
    v = [s for s in info["streams"] if s["codec_type"] == "video"]
    a = [s for s in info["streams"] if s["codec_type"] == "audio"]
    dur = float(info["format"]["duration"])
    add("duration", abs(dur - brief.target_seconds) <= DURATION_TOLERANCE,
        f"{dur:.3f}s vs target {brief.target_seconds:g}s (tolerance {DURATION_TOLERANCE}s)")
    size = f"{v[0]['width']}x{v[0]['height']}" if v else "none"
    add("resolution", size == f"{WIDTH}x{HEIGHT}", size)
    vol = mean_volume_db(video) if a else None
    add("audio_audible", vol is not None and vol > -60, f"mean volume {vol} dB" if a else "no audio stream")

    # First, middle and last frames for human inspection.
    frames = {"first": 0.0, "middle": brief.duration / 2, "last": max(brief.duration - 0.1, 0)}
    for label, t in frames.items():
        extract_frame(video, t, work / f"frame_{label}.png")
    add("frames_extracted", all((work / f"frame_{k}.png").is_file() for k in frames), ", ".join(frames))

    # Each beat appears in order: sample mid-scene colour and require distinct beats.
    colours = [_avg_rgb(video, (s.start + s.end) / 2) for s in brief.scenes]
    distinct = all(
        sum(abs(x - y) for x, y in zip(colours[i], colours[i + 1])) > 30 for i in range(len(colours) - 1)
    )
    add("distinct_beats_in_order", distinct, "; ".join(f"{s.id}={c}" for s, c in zip(brief.scenes, colours)))
    return checks


def _write_summary(work: Path, manifest: dict) -> None:
    lines = [
        f"# Run {manifest['run_id']}",
        "",
        f"- Brief: `{manifest['brief']['id']}` ({manifest['brief']['mode']}), input sha256 `{manifest['brief']['sha256'][:12]}`",
        f"- Status: **{manifest['status']}**  ·  publishable: {manifest['publishable']}",
        f"- Preview: `{manifest['outputs']['preview']}`",
        f"- Elapsed: {manifest['elapsed_seconds']}s  ·  external charges: "
        f"{manifest['cost']['external_charges']} {manifest['cost']['currency']}",
        "",
        "| Scene | Start | End | Line |",
        "|---|---|---|---|",
        *[f"| {s['id']} | {s['start']:g} | {s['end']:g} | {s['line']} |" for s in manifest["scenes"]],
        "",
        "| Check | Pass | Detail |",
        "|---|---|---|",
        *[f"| {c['check']} | {'yes' if c['pass'] else 'NO'} | {c['detail']} |" for c in manifest["checks"]],
        "",
    ]
    (work / "summary.md").write_text("\n".join(lines), encoding="utf-8")


def render(brief: Brief, brief_bytes: bytes, root: Path | None = None) -> Path:
    """Render a brief. Returns the finished run directory. Raises RenderError on failure."""
    t0 = time.monotonic()
    env = check_environment()
    root = root or runs_root()
    brief_dir = root / brief.id
    brief_dir.mkdir(parents=True, exist_ok=True)

    # Recovery: earlier interrupted attempts are never ready; clear them out.
    recovered = sorted(p.name for p in brief_dir.glob(".*.partial"))
    for p in brief_dir.glob(".*.partial"):
        shutil.rmtree(p, ignore_errors=True)

    digest = _sha256(brief_bytes)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    run_id = f"{stamp}-{digest[:8]}"
    work = brief_dir / f".{run_id}.partial"
    work.mkdir()
    (work / "brief.json").write_bytes(brief_bytes)

    cmd = build_ffmpeg_cmd(brief, work, env["font"], "preview.mp4")
    proc = subprocess.run(cmd, cwd=work, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RenderError(f"ffmpeg failed (exit {proc.returncode}); partial output left in {work}:\n{proc.stderr}")
    if os.environ.get("VIDPIPE_FAULT") == "after_encode":  # test-only fault injection (T02)
        raise RenderError("injected fault after encode")

    checks = verify(brief, work, work / "preview.mp4")
    manifest = {
        "schema": "vidpipe.run/1",
        "run_id": run_id,
        "status": "ready" if all(c["pass"] for c in checks) else "failed_checks",
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "brief": {"id": brief.id, "mode": brief.mode, "sha256": digest, "file": "brief.json"},
        "publishable": False if brief.mode == "fixture" else "requires owner review",
        "code_revision": _git_revision(),
        "vidpipe_version": __version__,
        "tools": {"ffmpeg": env["version"]},
        "inputs": {"media": "local lavfi stand-ins only (colour boxes, sine tones); no fetched media"},
        "scenes": [{"id": s.id, "start": s.start, "end": s.end, "line": s.line, "visual": s.visual} for s in brief.scenes],
        "outputs": {"preview": "preview.mp4", "frames": ["frame_first.png", "frame_middle.png", "frame_last.png"]},
        "checks": checks,
        "command": [Path(cmd[0]).name, *cmd[1:]],
        "recovered_partials": recovered,
        "cost": {"currency": "USD", "external_charges": 0, "pending": 0, "network_calls": 0},
        "elapsed_seconds": round(time.monotonic() - t0, 2),
    }
    _write_summary(work, manifest)
    (work / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    if manifest["status"] != "ready":
        raise RenderError(f"checks failed; partial output left in {work}. See manifest.json")

    final = brief_dir / run_id
    os.replace(work, final)
    (brief_dir / "LATEST").write_text(run_id + "\n", encoding="utf-8")
    return final


def is_ready(run_dir: Path) -> bool:
    """A run is ready only if it is not a partial and its manifest says so."""
    if run_dir.name.endswith(".partial"):
        return False
    m = run_dir / "manifest.json"
    return m.is_file() and json.loads(m.read_text()).get("status") == "ready"
