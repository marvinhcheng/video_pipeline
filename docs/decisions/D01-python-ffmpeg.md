# D01: Language, runtime and operator interface for the first change

- Status: accepted
- Date: 2026-12-17 (UTC)
- Trigger: C0
- Decided by: owner chose Python; agent chose ffmpeg and the CLI (reversible)

## Context

The repository was empty (no commits, no conventions to follow). The owner
asked for a Python stack.

## Options

| Option | Cost | Reversibility | Notes |
|---|---|---|---|
| Python 3.11+ CLI calling ffmpeg/ffprobe | Free; ffmpeg via brew/apt | High: thin wrapper module | Owner's choice. Best ecosystem for media, ML and data work later |
| Python + MoviePy | Free | High | Wraps ffmpeg anyway; slower, extra dependency |
| Node + Remotion | Free for individuals; company licence above a size threshold | Medium | Strong templated motion graphics; second language |
| Small local web form | Free | High | Better UX, but premature before the workflow is proven |

## Decision and rationale

Python 3.11+ (stdlib only for C1) with a `vidpipe` command line, Makefile
targets, and the `ffmpeg`/`ffprobe` binaries for all media work.

- ffmpeg is the de facto offline media tool, free, scriptable and portable
  (macOS, Linux, Windows). It renders shapes, captions and tones with no
  fetched media, which C1 requires.
- A CLI plus `make demo` is the fastest path to a reproducible demo. An
  operator UI can be added on top of the same functions when C2 shows which
  screens the owner actually needs.
- All ffmpeg calls go through `src/vidpipe/media.py` and `render.py`, so the
  renderer can be swapped (D02) without touching briefs or manifests.

## Test that could disprove it

If C2 scene composition (real images, narration-timed captions, transitions)
needs more than about a day of filtergraph work per new visual treatment,
reconsider a templated renderer under D02.

## Revisit when

C2 starts (D02 composition choice), or the owner wants a UI instead of commands.
