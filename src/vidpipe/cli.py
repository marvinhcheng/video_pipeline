"""Command line entry point: `vidpipe check|validate|render`."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .brief import BriefError, load
from .media import MediaToolError, check_environment
from .render import RenderError, render


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="vidpipe", description="Offline short-video pipeline")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="verify ffmpeg, ffprobe and caption font")
    v = sub.add_parser("validate", help="validate a brief without rendering")
    v.add_argument("brief", type=Path)
    r = sub.add_parser("render", help="render a brief to runs/<id>/<run-id>/")
    r.add_argument("brief", type=Path)
    r.add_argument("--runs-dir", type=Path, default=None)
    args = ap.parse_args(argv)

    try:
        if args.cmd == "check":
            info = check_environment()
            print(f"ok: {info['version']}\nfont: {info['font']}")
        elif args.cmd == "validate":
            b = load(args.brief)
            print(f"ok: {b.id} ({len(b.scenes)} scenes, {b.duration:g}s, mode={b.mode})")
        elif args.cmd == "render":
            b = load(args.brief)
            run = render(b, args.brief.read_bytes(), args.runs_dir)
            print((run / "summary.md").read_text())
            print(f"ready: {run / 'preview.mp4'}")
    except BriefError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    except (MediaToolError, RenderError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
