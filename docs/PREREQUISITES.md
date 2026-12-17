# Prerequisites: everything needed to go full steam ahead

Last updated 2026-12-17. Ordered by the milestone each item blocks.
Spec references are to `docs/AI-Video-Pipeline-Master.md`.

**Provider-neutral on purpose.** The owner wants infra and provider decisions
(D03-D12) made before acting on any prerequisite. Items marked
**[pending decision]** depend on that work and should not be started until the
matching decision record is accepted. Cost figures are rough planning ranges
as of late 2026, to be re-verified when the decision is made.

## Summary: what only the owner can do, in order

| # | Action | Blocks | Your time | Cost |
|---|---|---|---|---|
| 1 | Decide whether this repo stays public | Now (privacy) | 2 min | $0 |
| 2 | Watch the C1 fixture preview and accept or reject C1 | C1 sign-off | 10 min | $0 |
| 3 | Review and accept the infra/provider decisions (D03-D05 first) | Everything paid | 30-60 min | $0 |
| 4 | Write the creative brief and rejection rubric | C2 | 60-90 min | $0 |
| 5 | Choose first platform and revenue path (D03) | C2 format, C3 | 20 min | $0 |
| 6 | Set money and time limits | C2 live generation | 15 min | $0 |
| 7 | Create provider accounts, billing caps, scoped API keys **[pending decision]** | C2 live generation | 20-30 min each | ~$5-50/month during pilot |
| 8 | Create and secure the channel account **[pending decision]** | C3 | 45-60 min | $0 |
| 9 | Review each release, upload manually, record the URL | C3, every post | ~10-15 min/post | $0 |
| 10 | Enter 24 h and 7 day metric snapshots and any revenue | C4 | ~5 min/post/snapshot | $0 |
| 11 | Start platform API access and audits early if you want W2 **[long lead]** | W2 | 1-2 h, then days to weeks of waiting | $0 |
| 12 | Monetization enrollment, tax and payout setup (when eligible) | Collecting revenue | 30-60 min | $0 |

Everything else is agent work and is listed per milestone below.

## Long-lead items (start these early if you are serious about them)

- **Platform API audits.** Direct-upload APIs usually start restricted: uploads
  from unaudited apps are typically forced private until the platform reviews
  the app (YouTube Data API audit; TikTok Content Posting API review). Reviews
  take days to weeks and need a privacy policy, demo video and OAuth consent
  screen. Only needed for W2 automated publishing. Manual upload covers C3-C4.
- **Monetization eligibility.** Revenue programs have audience thresholds
  (subscribers, views or watch hours over a window) and these rules changed
  during 2026. Expect revenue to be zero or unknown for the whole pilot; the
  spec's C4 accounting already handles "unknown". Verify current rules at D03.
- **Account trust.** New accounts can see limited distribution or extra
  verification (phone, ID) for features like custom thumbnails or longer
  uploads. Creating the account a week or two before C3 avoids surprises.

## Now (C0-C1): nothing blocks the agent

| Item | Who | Status | Notes |
|---|---|---|---|
| Point the agent at the repo | Owner | Done | `marvinhcheng/video_pipeline` |
| D01 language and interface | Owner + agent | Done | Python + ffmpeg CLI, see `docs/decisions/D01-python-ffmpeg.md` |
| Repo visibility | Owner | **Open** | Repo is public. Briefs, budgets, drafts and metrics will land here. A private repo is free on GitHub. Recommendation: make it private before C2 |
| Local setup (only if you want to run it on your Mac) | Owner | Optional | `brew install ffmpeg python@3.12`, then `make setup && make demo`. 10 min. Cloud sessions already work without this |
| C1 acceptance | Owner | **Open** | Open the preview from the PR, check captions and beats, say accept or what to change |
| Scaffold, tests, secret scan, fixture render, recovery | Agent | Done | See `docs/STATUS.md` |

## Before C2: one real creative workflow

### Owner

| Item | Time | Cost | Ready when |
|---|---|---|---|
| **Creative brief** in `config/intake.yaml`: audience and region, series promise (the specific payoff a viewer gets), language and tone, topics to avoid, one example topic with sources | 60-90 min | $0 | One brief you would put your name on |
| **Rejection rubric**: 5-8 reasons you would reject a draft (e.g. weak hook, wrong tone, factual doubt, ugly visuals) | 15 min | $0 | Agent can turn it into the C3.1 checklist |
| **D03 destination and revenue path**: which platform first, target duration, how money would come in (ad share, affiliate, sponsorship, own product) | 20 min after agent's memo | $0 | Target format and disclosure rules checked |
| **Limits** in `config/intake.yaml`: max cost per draft, per month, retries, weekly minutes, your hourly value (for labor-adjusted results) | 15 min | $0 | Caps have currency, period and your sign-off. Until then paid budget is $0 |
| **Voice choice**: synthetic narrator, your own voice, or a cloned voice of yours (consent and terms differ) | 10 min | $0 | Recorded under D04 |
| **Music and sound policy**: none, a royalty-free library you license, or generated | 10 min | $0-15/month if licensed | Rights recorded per asset |
| **Assets you own** (logos, photos, footage) and their rights, if any | 15 min | $0 | Listed under `assets_and_rights` |

### Owner, before the first paid generation **[pending decision D04]**

For each provider the decision selects (typically one LLM for ideas and
scripts, one text-to-speech, one image or video generator):

1. Create the account under an address you control. Turn on MFA.
2. Read the commercial-use and output-rights terms; note anything about
   AI-content labeling or likeness. 10 min each.
3. Enable billing with a **hard monthly limit** or prepaid credits only.
4. Create a key scoped to the minimum (one project, no admin rights).
5. Store it as an environment secret, never in chat or the repo: locally in
   `.env` (gitignored), and for cloud agent sessions in the environment's
   secret settings. The agent reads it by variable name only.
6. Let the agent run one tiny authorized test and confirm usage shows up.

Rough cost per 30-45 second short, to be verified at D04:

| Step | Free/local option | Hosted range |
|---|---|---|
| Ideas and script (LLM) | Owner pastes a response (tests downstream only) | cents per draft |
| Narration (TTS) | macOS `say` / open-source TTS (quality varies) | ~$0.01-0.30 per draft |
| Still images, animated in ffmpeg | Owner-supplied or stock you license | ~$0.02-0.15 per image, ~$0.20-1.50 per draft |
| Generated video clips | n/a | roughly $0.05-0.50+ per second of output, so ~$2-20 per draft, more with retries |

The spec's three-draft C2 exit likely fits in **$5-60 total** depending on
whether video clips are generated or stills are animated. The agent will give
a per-draft estimate before every paid call and stop at your cap.

### Agent

| Ticket | What | Depends on |
|---|---|---|
| C2.1 | Brief schema and validation, expiring vs evergreen ideas | Nothing (fixture first) |
| C2.2 | Three-angle ideation with cost estimate; owner selects | D04 LLM, or pasted response |
| C2.3 | Timed script, fact vs fiction split, evidence links, reading-time check | C2.2 |
| C2.4 | Asset step with provenance, rights, cost records; per-scene regeneration | D04, budget caps |
| C2.5 | Preview with narration-timed captions (D02 option B), review screen | C2.4 |
| C2.6 | Learning record: edit minutes, rejection reasons, model versions | C2.5 |
| T03 | Budget boundary test ($0.80 committed of $1: $0.21 fails, $0.20 succeeds once) | Before any paid call |
| T04 | Targeted edit reuses unrelated assets, keeps all costs | C2.4 |
| D05 memo | Storage for assets, revisions, approvals and spend (recommend files + SQLite) | C2.4 |
| D03/D04 memos | Options, costs, rights and a disproving test, for owner decision | In progress in a separate thread |

## Before C3: release and reconcile

### Owner **[pending decision D03]**

| Item | Time | Cost |
|---|---|---|
| Create or pick the channel account with a dedicated email, password manager entry, MFA, saved recovery codes | 30 min | $0 |
| Channel name, handle, avatar, bio (agent drafts options, you choose) | 15 min | $0 |
| Confirm you can upload privately and find the analytics screen | 10 min | $0 |
| Learn the platform's AI-generated / synthetic content label and where to set it | 10 min | $0 |
| For each release: review the exact video, title, caption, rights, claims, disclosure and visibility; upload yourself; record URL and publish time | 10-15 min per post | $0 |

### Agent

C3.1 review checklist from your rubric, C3.2 frozen release package plus
posting sheet, C3.3 publication record, C3.4 reconciliation; tests T05 (stale
approval) and T06 (duplicate confirmation). Platform format checklist
(safe zones, caption placement, length, disclosure fields) for the chosen D03.

## Before C4: close the loop

| Who | Item | Time |
|---|---|---|
| Owner | Enter (or export) metrics at 24 h ±3 h and 7 days ±12 h per post | ~5 min per post per snapshot |
| Owner | Enter actual revenue when known, else leave unknown | 5 min/month |
| Owner | Approve which metrics and sources may be used (D06) | 10 min |
| Owner | Final call: continue, revise or stop, with a reason | 15 min |
| Agent | Snapshot entry and import with validation, scorecard, accounting fixture (T07, T08), next-experiment brief | n/a |

Elapsed time is the real constraint: six posts across two hook treatments plus
a 7-day window means **C4 needs roughly 2-4 calendar weeks** after the first
approved post.

## Walk (W1-W3): only after C4 says continue

| Milestone | Owner | Agent | Lead time / cost |
|---|---|---|---|
| W1 trends | Curate a list of sources you trust; approve one permitted recurring source (D07) | Collection, dedupe, expiry, weekly shortlist, T09 | Free with manual curation; paid trend data is optional and should be justified by C4 |
| W2 publishing | Developer account, OAuth consent, app audit or review, scheduler choice (D08); decide where unattended jobs run (D09) | Capability matrix, private test flow, review queue, reconciliation, T10 | **Days to weeks** for audits. Hosting $0 (your Mac) to ~$5-20/month (small VPS or hosted jobs). Schedulers ~$0-15/month |
| W3 second platform | Second account, destination-specific rights | Adaptation, independent approvals, cost split, T11 | 45-60 min owner setup |

## Before collecting payouts

Owner only: program enrollment, identity verification, tax forms and payout
account on the platform once eligible. Decide how you will track this income
(personal vs a business entity or separate account); a tax professional can
advise. The agent never handles tax documents, bank details or IDs.

## Run (R1-R2)

| Item | Owner | Agent |
|---|---|---|
| R1 shadow-mode recommendations | Choose the baseline and objective | Evaluation design, T-series holdouts |
| R2 bounded autonomy (D12) | Define allowed actions, hard limits, alert route (email/phone), quiet hours, who can hit the emergency stop | Policy engine, global pause, rollback drill, T12 |

## What the agent will not do, at any milestone

Enter or see passwords, MFA codes, payment details, tax documents or IDs;
create accounts; enable billing; publish or schedule posts; or spend money
beyond limits you set in writing. See `CLAUDE.md`.
