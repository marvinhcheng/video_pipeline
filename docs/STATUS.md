# STATUS: single source of truth

Any session, on any platform, resumes from this file. Update it before ending
a session (see CLAUDE.md). Times are UTC.

## Now

- **Current milestone:** C1 demonstrated, awaiting owner acceptance. C0 accepted-ready.
- **Next smallest ticket:** C2.1 brief schema (extend `brief.py` with audience,
  payoff, format version, duration range, sources, exclusions, budget,
  destination), using a fictional brief. Offline, free.
- **Owner actions blocking progress:** see `docs/PREREQUISITES.md` section "Before C2".
- **In flight elsewhere:** infra/provider decisions (D03-D12 options) are being
  researched in a separate project thread. Do not pick providers here.

## Blockers

| ID | Blocker | Blocks | Owner action |
|---|---|---|---|
| B1 | No creative brief (audience, promise, tone, exclusions, sample topic) | C2 real drafts | Fill `config/intake.yaml` creative fields |
| B2 | No provider decisions (D04) or paid budget (default 0) | C2 live generation | Approve D04, set caps |
| B3 | No destination or account chosen (D03) | C3 | Decide platform; create/secure account |
| B4 | Repo is public | Privacy of briefs, budgets, drafts | Decide public vs private |

## Decisions

| ID | Question | Trigger | Status | Record |
|---|---|---|---|---|
| D01 | Language, runtime, operator interface | C0 | accepted: Python + ffmpeg CLI | [D01](decisions/D01-python-ffmpeg.md) |
| D02 | Scene, narration and caption composition | C1/C2 | proposed: ffmpeg filtergraph now, ASS captions at C2 | [D02](decisions/D02-composition.md) |
| D03 | Audience, platform, duration, revenue mechanism | C2 | open, owner | |
| D04 | Hosted models vs local vs supplied media, per step | C2 | open, being researched | |
| D05 | Where assets, revisions, approvals, spend live | C2 | open; leaning files + SQLite | |
| D06 | Permitted observation sources and calculations | C4 | open | |
| D07 | External trend signals | W1 | open | |
| D08 | Posting via native tools, scheduler or API | W2 | open | |
| D09 | Where unattended work runs and recovers | W2 | open | |
| D10 | Shared vs destination-specific creative | W3 | open | |
| D11 | Whether and how to automate optimization | R1 | open | |
| D12 | Actions allowed without fresh human decision | R2 | open, owner | |

## Regression suite coverage (spec section 10)

| Test | Status |
|---|---|
| T01 offline happy path | passing (`tests/test_render.py::test_t01_*`) |
| T02 invalid timing and crash | passing (`tests/test_brief.py`, `test_t02_*`) |
| T03-T12 | not started (introduced at C2+) |

## Milestone log

Format (spec section 10): milestone / date / revision; status; operator journey;
commands and observed results; fixture vs live evidence; owner minutes,
confirmed cost, pending cost; defects, missing permissions, unresolved
decisions; next smallest ticket and owner action.

### C0 / 2026-12-17 / initial commit
- Status: demonstrated
- Inventory (C0.1): repo was empty (no commits, instructions or tests).
  Container: Linux x86_64, 4 CPU, 15 GB RAM, no GPU, Python 3.13.18,
  ffmpeg 6.1.1 with drawtext/drawbox/libass, DejaVu fonts. No pre-existing failures.
- Operator journey (C0.3): the owner writes a JSON brief, runs `make demo`,
  opens `runs/<brief>/<run>/preview.mp4` and `summary.md`, and sees what
  produced it (manifest: input hash, code revision, ffmpeg command, checks, cost).
- Commands: `make setup`, `make check`, `make test`, `make demo`.
- Evidence: fixture only. Cost: $0 confirmed, $0 pending. Owner minutes: 0.
- Unresolved: D03-D12.
- Next: C1.

### C1 / 2026-12-17 / see PR
- Status: demonstrated (awaiting owner acceptance)
- Journey: `vidpipe validate` rejects bad timing naming scene IDs;
  `vidpipe render` writes a playable 720x1280, 12.000s MP4 with three distinct
  captioned beats and audible tones, frames, manifest and summary.
- Commands and results: `pytest` 16 passed (~25s). `vidpipe render
  examples/demo-001.json` ready in ~4.5s, all five checks pass. Render also
  ran inside a network namespace with no interfaces (`unshare -rn`), proving
  zero outbound access. A SIGKILL mid-render leaves only a `.partial` dir that
  is never ready; the rerun clears it and records it in `recovered_partials`.
- Evidence: fixture only, never publishable. Cost: $0 confirmed, $0 pending.
- Known limits: stand-in visuals are colour blocks; tones not narration;
  captions use fixed 18-char wrapping; Windows untested.
- Next smallest ticket: C2.1 brief schema. Owner action: creative brief (B1).
