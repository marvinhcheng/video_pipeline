"""T01 offline happy path and T02 crash recovery (C1.2-C1.5)."""

import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from vidpipe.brief import load
from vidpipe.render import RenderError, is_ready, render

pytestmark = pytest.mark.ffmpeg
EXAMPLES = Path(__file__).resolve().parents[1] / "examples"
FIXTURE = EXAMPLES / "demo-001.json"


def do_render(root: Path) -> Path:
    return render(load(FIXTURE), FIXTURE.read_bytes(), root)


def test_t01_offline_happy_path(tmp_path):
    run = do_render(tmp_path)
    assert is_ready(run)
    m = json.loads((run / "manifest.json").read_text())
    assert all(c["pass"] for c in m["checks"]), m["checks"]
    assert m["cost"] == {"currency": "USD", "external_charges": 0, "pending": 0, "network_calls": 0}
    assert m["publishable"] is False
    assert [s["id"] for s in m["scenes"]] == ["s1", "s2", "s3"]
    for f in ("preview.mp4", "summary.md", "brief.json", *m["outputs"]["frames"]):
        assert (run / f).is_file(), f


def test_repeat_preserves_prior_runs(tmp_path):
    first = do_render(tmp_path)
    first_bytes = (first / "manifest.json").read_bytes()
    second = do_render(tmp_path)
    assert first != second
    assert (first / "manifest.json").read_bytes() == first_bytes
    m1, m2 = (json.loads((r / "manifest.json").read_text()) for r in (first, second))
    assert m1["scenes"] == m2["scenes"]
    assert m1["brief"]["sha256"] == m2["brief"]["sha256"]
    assert (tmp_path / "demo-001" / "LATEST").read_text().strip() == second.name


def test_t02_fault_after_encode_never_ready_then_recovers(tmp_path, monkeypatch):
    monkeypatch.setenv("VIDPIPE_FAULT", "after_encode")
    with pytest.raises(RenderError):
        do_render(tmp_path)
    partials = list((tmp_path / "demo-001").glob(".*.partial"))
    assert len(partials) == 1 and not is_ready(partials[0])
    assert not (tmp_path / "demo-001" / "LATEST").exists()

    monkeypatch.delenv("VIDPIPE_FAULT")
    run = do_render(tmp_path)
    assert is_ready(run)
    assert not list((tmp_path / "demo-001").glob(".*.partial"))
    m = json.loads((run / "manifest.json").read_text())
    assert m["recovered_partials"] == [partials[0].name]


def test_t02_killed_process_never_ready_then_recovers(tmp_path):
    """Hard-kill a real render mid-flight, then rerun."""
    env = {**os.environ, "VIDPIPE_RUNS_DIR": str(tmp_path)}
    proc = subprocess.Popen(
        [sys.executable, "-m", "vidpipe.cli", "render", str(FIXTURE)],
        env=env, start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    brief_dir = tmp_path / "demo-001"
    deadline = time.time() + 20
    while time.time() < deadline and not list(brief_dir.glob(".*.partial/filtergraph.txt")):
        time.sleep(0.05)
    os.killpg(proc.pid, signal.SIGKILL)
    proc.wait()
    assert not [p for p in brief_dir.iterdir() if p.is_dir() and is_ready(p)]

    run = do_render(tmp_path)
    assert is_ready(run)


def test_missing_ffmpeg_is_actionable(tmp_path, monkeypatch):
    from vidpipe.media import MediaToolError
    monkeypatch.setenv("PATH", str(tmp_path))
    with pytest.raises(MediaToolError, match="Install ffmpeg"):
        do_render(tmp_path)


def test_cli_invalid_brief_exit_code():
    out = subprocess.run(
        [sys.executable, "-m", "vidpipe.cli", "validate", str(EXAMPLES / "invalid-overlap.json")],
        capture_output=True, text=True,
    )
    assert out.returncode == 2 and "s1" in out.stderr and "s2" in out.stderr
