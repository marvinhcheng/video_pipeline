# D02: How scenes, narration timing and captions are composed

- Status: proposed (C1 uses option A; final choice at C2 with real assets)
- Date: 2026-12-17 (UTC)
- Trigger: C1 (provisional), C2 (final)
- Decided by: agent, provisional and reversible

## Options

| Option | Cost | Reversibility | Notes |
|---|---|---|---|
| A. ffmpeg filtergraph generated from the brief | Free | High | Used for C1. Exact timing, no extra deps. Styling is verbose |
| B. ffmpeg + ASS subtitles (libass) for captions | Free | High | Better caption styling, word-level highlight; same renderer |
| C. Templated renderer (Remotion, MoviePy templates) | Free to licence-dependent | Medium | Richer motion design; adds a runtime |
| D. Hosted editing API | Per-render fees | Low | Least local work; vendor lock-in and cost |

## Decision and rationale

C1 renders with A: per-scene coloured stand-ins, caption text via files (no
escaping hazards), one sine tone per beat, H.264/AAC 720x1280 MP4. It meets
every C1.3 check. Recommend B for C2 captions timed to real narration.

## Test that could disprove it

Render one real C2 brief with narration-timed, word-highlighted captions in
option B. If sync is off by more than one frame or styling needs hand edits,
try C on the same brief.

## Revisit when

C2 asset pipeline is chosen (D04), or the infra-decisions thread recommends otherwise.
