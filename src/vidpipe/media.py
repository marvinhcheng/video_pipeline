"""Thin wrappers around the ffmpeg/ffprobe binaries (D01, D02 candidate).

Only local lavfi sources are used: no fetched media, no network.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

FONT_CANDIDATES = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
)


class MediaToolError(RuntimeError):
    pass


def require(tool: str) -> str:
    path = shutil.which(tool)
    if not path:
        raise MediaToolError(
            f"'{tool}' not found on PATH. Install ffmpeg (macOS: `brew install ffmpeg`; "
            "Ubuntu: `sudo apt install ffmpeg`) and rerun `make check`."
        )
    return path


def find_font() -> str | None:
    for f in FONT_CANDIDATES:
        if Path(f).is_file():
            return f
    fc = shutil.which("fc-match")
    if fc:
        out = subprocess.run([fc, "-f", "%{file}", "sans:bold"], capture_output=True, text=True)
        if out.returncode == 0 and Path(out.stdout.strip()).is_file():
            return out.stdout.strip()
    return None


def check_environment() -> dict:
    """Return a report of the local media toolchain. Raises if unusable."""
    ffmpeg = require("ffmpeg")
    ffprobe = require("ffprobe")
    version = subprocess.run([ffmpeg, "-version"], capture_output=True, text=True).stdout.splitlines()[0]
    filters = subprocess.run([ffmpeg, "-hide_banner", "-filters"], capture_output=True, text=True).stdout
    missing = [f for f in ("drawtext", "drawbox") if not re.search(rf"\s{f}\s", filters)]
    font = find_font()
    problems = []
    if missing:
        problems.append(f"ffmpeg lacks filters: {', '.join(missing)} (needs a build with libfreetype)")
    if not font:
        problems.append("no TrueType font found for captions; install DejaVu or set a font path")
    if problems:
        raise MediaToolError("; ".join(problems))
    return {"ffmpeg": ffmpeg, "ffprobe": ffprobe, "version": version, "font": font}


def probe(path: Path) -> dict:
    out = subprocess.run(
        [require("ffprobe"), "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)],
        capture_output=True,
        text=True,
    )
    if out.returncode != 0:
        raise MediaToolError(f"ffprobe failed on {path}: {out.stderr.strip()}")
    return json.loads(out.stdout)


def mean_volume_db(path: Path) -> float | None:
    out = subprocess.run(
        [require("ffmpeg"), "-hide_banner", "-nostats", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True,
        text=True,
    )
    m = re.search(r"mean_volume:\s*(-?[\d.]+|-inf) dB", out.stderr)
    if not m or m.group(1) == "-inf":
        return None
    return float(m.group(1))


def extract_frame(video: Path, at: float, dest: Path) -> None:
    subprocess.run(
        [require("ffmpeg"), "-v", "error", "-y", "-ss", f"{at:.3f}", "-i", str(video), "-frames:v", "1", str(dest)],
        check=True,
    )
