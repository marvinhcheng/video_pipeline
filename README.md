# video_pipeline

Offline-first pipeline that turns a short brief into a vertical short-form
video draft, with a manifest of exactly what produced it. Built in milestones
(Crawl C0-C4, Walk W1-W3, Run R1-R2) from `docs/AI-Video-Pipeline-Master.md`.

**Start here:** `docs/STATUS.md` (where things stand), `docs/PREREQUISITES.md`
(what the owner and agent each need to do), `CLAUDE.md` (agent rules).

## Why there is code at all

AI models generate the pieces (ideas, script, narration, images or clips).
The code is the glue that makes it repeatable and safe: validating briefs,
timing scenes, rendering captions and audio with ffmpeg, recording costs and
provenance, enforcing budget caps before any paid call, freezing the exact
package the owner approved, and tracking results afterward.

## Quick start (offline, free, no credentials)

Needs Python 3.11+ and ffmpeg (`brew install ffmpeg` or `sudo apt install ffmpeg`).

    make setup    # venv, dev deps, pre-commit secret scan
    make check    # ffmpeg, ffprobe, caption font
    make test     # 16 tests, ~25 s
    make demo     # renders examples/demo-001.json

The demo writes `runs/demo-001/<run-id>/` containing `preview.mp4`
(720x1280, 12 s, three captioned beats), `frame_*.png`, `manifest.json` and
`summary.md`. Try `.venv/bin/vidpipe validate examples/invalid-overlap.json`
to see validation name the overlapping scenes.

## Layout

    src/vidpipe/    brief.py (validation), render.py (ffmpeg render, checks, recovery),
                    media.py (ffmpeg wrappers), cli.py
    tests/          T01 happy path, T02 invalid input and crash recovery
    examples/       fixture briefs (never publishable)
    config/         intake.yaml: owner's creative brief and budget caps
    docs/           STATUS, PREREQUISITES, decisions/, master spec baseline
