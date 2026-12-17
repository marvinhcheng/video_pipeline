# AI video pipeline | Product and implementation master

Version 0.1 · 16 December 2026 · Proposed scope for one owner and a coding agent

**First assignment** — Complete C0 and C1. Demonstrate a playable, reproducible offline draft from a test brief. No accounts, credentials, paid calls or public posts are required. Read sections 1–5 before changing code. Section 11 contains the handoff prompt.

**MVP exit** — Complete C0 through C4. One operator can turn a topic into an original, reviewed short, publish it manually, record its results, and use the evidence to select the next test. A working renderer alone does not complete the MVP.

[Product](#1-product) · [Roadmap](#2-roadmap) · [Human setup](#3-human-setup) · [Decisions](#4-decisions) · [Crawl](#5-crawl) · [Contracts](#6-contracts) · [Measurement](#7-measurement) · [Walk](#8-walk) · [Run](#9-run) · [Verification](#10-verification) · [Handoff](#11-handoff) · [References](#12-references)

## 1. Product

### Who uses it and why

A solo operator wants to test whether original short-form series can generate supplemental income with limited weekly attention. The operator sets editorial direction, acceptable costs and publishing authority. The system handles repetitive production, preserves evidence and recommends the next experiment. The viewer should get a specific payoff worth their time.

Four questions drive development, in order.

1. Can we repeatedly make something the owner would put their name on?
2. Can we do it within a measured time and cost budget?
3. Does a repeatable format attract and retain an audience?
4. Does the revenue justify more production, including labor and failed attempts?

A profitable outcome is unproven. Earlier view, RPM, posting volume and hit-rate scenarios are illustrations. Do not encode them as priors, forecasts or platform thresholds.

### Scope conventions

- **Required** means observable behavior for the named milestone. The implementation remains open.
- **Proposed** means an editable experiment setting. Record changes and their effective date.
- **Open** means a decision the owner and agent should make together when needed. Prior stack suggestions are candidates only.
- **External gate** means continue independent work with fixtures while the owner handles a specific prerequisite. Never report simulated results as live evidence.

### What the operator experiences

| Job | Crawl | Walk | Run |
|---|---|---|---|
| Find a topic | Enter a seed and reference notes | Review a ranked opportunity list | Refresh approved sources and propose a slate |
| Produce | Start a draft, inspect, revise and export | Queue a small batch and regenerate individual scenes | Allocate production under caps |
| Distribute | Owner uploads an approved package | Schedule through a supported route | Adapt to multiple destinations with exceptions surfaced |
| Learn | Enter snapshots and review a report | Import permitted metrics and compare experiments | Test allocation policies against a baseline |

The intended daily experience is a short queue showing what needs a decision, what it costs and what happens next. A single operator should be able to pause work without debugging infrastructure.

## 2. Roadmap

| ID | Depends on | Deliverable and proof | What it unlocks |
|---|---|---|---|
| C0 | None | Repository inventory, example brief and proposed decisions | Safe first change |
| C1 | C0 | Playable offline fixture and recovery test | Validate media assembly |
| C2 | C1, editorial input | Original AI-assisted draft with cost record | Evaluate actual creative quality |
| C3 | C2, owner review | Approved export and one confirmed manual publication | Real audience data |
| C4 | C3, elapsed observation time | Pilot scorecard and next experiment | MVP decision |
| W1 | C4 | Repeatable opportunity collection and experiments | Better topic selection |
| W2 | C4, platform access | Verified single-platform publishing and reporting path | Lower operator time |
| W3 | W1, W2 | Second destination and shared-cost reconciliation | Evidence of modularity |
| R1 | W1, W2, adequate observations | Evaluated recommendations in shadow mode | Evidence for allocation |
| R2 | R1, explicit operating limits | Limited autonomous operation with rollback | Controlled expansion |

W1 and W2 may proceed independently. R1 can stay on one platform. A second platform is optional if it does not serve the business. Advance on evidence. A failed commercial pilot can end with a well-supported decision to stop.

### MVP boundaries

Proposed pilot settings are one audience, one niche, one account, one platform, one repeatable format and one language. Start with three private drafts on distinct topics. If the operator approves the quality, aim for six distinct public posts across two hook treatments. This is a feasibility sample, insufficient for strong causal claims. No obligation to publish weak drafts to reach a count.

Defer custom dashboards, continuous crawling, automated public posting, multi-account operations, distributed infrastructure, provider marketplaces, fine-tuning and predictive models. A readable report and a consistent operator workflow are sufficient. Keep an explicit path to manual completion at every external boundary.

## 3. Human setup

### What you need to do and when

| When | Owner action | Ready when | If unavailable |
|---|---|---|---|
| C0 | Point the agent to the intended repository and applicable instructions | It can inspect and run the project | Draft the plan in scratch, avoid inventing a production stack |
| C1 | If starting from an empty repo, resolve D01 with the agent | A reversible local demo choice is recorded | Prepare examples and acceptance cases |
| Before C2 | Pick an audience, series promise, language, tone, exclusions and a sample topic | One brief and a rubric are approved | Continue using the fictional fixture |
| Before C2 | Choose the first destination and intended revenue path | Target format and disclosure requirements checked | Keep outputs labeled as drafts |
| Before live generation | Choose local, owner-supplied or hosted inputs. For a paid service, create the account, review commercial rights, enable billing, set limits and provision scoped credentials | A small authorized test succeeds with usage visible | Import owner-generated AI output or use local tools |
| Before incurring cost | Set per-draft and period limits, allowed retries and a time budget | Limits have currency, period and owner sign-off | Default paid budget is zero |
| Before C3 | Create or select a social account, secure recovery and MFA, choose profile and privacy, confirm upload and insights access | Owner can upload a test privately where supported and find analytics | Keep private exports |
| Each public release | Review the final media, title, caption, rights, factual claims, synthetic media labels, commercial disclosures and visibility | Exact revision and destination recorded, owner uploads in Crawl | Leave pending or reject |
| C4 | Supply permitted metrics or exports and actual revenue when available | Observations have timestamps, definitions and source | Record missing data and next check |
| W2 only | If needed, create developer or scheduler account, review plan cost, authorize OAuth scopes, complete any required review | Test account can publish and retrieve status within approved permissions | Keep manual handoff |
| W3 only | Connect second account and verify destination-specific usage rights | Second export and permissions tested | Continue first channel |
| Before collecting payouts | Personally complete any required program enrollment, identity, tax and payout setup | Platform confirms status and effective date | Mark earnings unknown or ineligible as applicable |
| R2 only | Define allowable actions, hard limits, alert route, quiet hours and emergency stop owner | A pause and recovery drill succeeds | Stay in review mode |

No cloud subscription, paid trend data, scheduler subscription or developer application is needed to begin. Payment details, passwords, tax documents, MFA codes and secret values stay with the owner. Give the agent secret references through the chosen environment. Keep credentials out of prompts, logs, test fixtures, exports and source control.

### Owner intake to copy into the project

Fill only the fields needed for the next gate. A blank answer grants no spending or posting authority.

~~~yaml
project_location: null
audience_and_region: null
series_promise: null
language_and_tone: null
topics_to_avoid: []
example_topic_and_sources: []
first_destination_and_account_alias: null
revenue_hypothesis: null
assets_and_rights: []
allowed_generation_methods: []
currency: USD
max_paid_cost_per_draft: 0
max_paid_cost_per_month: 0
max_paid_retries: 0
weekly_operator_minutes: null
pilot_review_date: null
public_upload_by: owner
automated_publication_allowed: false
~~~

## 4. Decisions

Resolve each question at its trigger. For each consequential choice, present the owner with viable options, a recommendation, cost, reversibility, and a small test that could disprove the recommendation. Record status, date, rationale and revisit condition. Do not implement several competing stacks to preserve optionality.

| ID and trigger | Open design question | Tradeoff or deciding test |
|---|---|---|
| D01 · C0 | What existing language, runtime and operator interface should the first change use? | Inspect the repo. Compare a command, small local form or existing app flow by setup time and owner usability. For greenfield work, agree on the demo path before scaffolding. |
| D02 · C1 | How should scenes, narration timing and captions be composed? | Compare a timeline renderer, programmatic templates or an editing service using one fixture. Check sync, editability, portability and license. |
| D03 · C2 | Which audience, platform, duration and revenue mechanism deserve the first test? | Compare actual eligibility, available data, publishing friction and viewer payoff. Avoid padding a clip to fit an unverified rule. |
| D04 · C2 | Which steps should use hosted models, local inference or supplied media? | Compare the same short brief for quality, usage rights, privacy, latency, retry cost and hands-on time. |
| D05 · C2 | Where do assets, revisions, approvals and spend records live? | Test restart recovery and export. Revisit files, embedded storage or a service when concurrency or backup requirements change. |
| D06 · C4 | What observation sources and calculations are permitted? | Confirm field definitions, retention, deletion, derived use and training rights per source. Separate approved business data from restricted data. |
| D07 · W1 | How do we obtain timely external signals? | Compare manual curation, permitted feeds and licensed intelligence on freshness, coverage, legal use and cost per useful idea. |
| D08 · W2 | Should posting use native tools, an authorized scheduler or a direct API? | Prove access, required consent, labels, status reconciliation, revocation and real total cost before building. |
| D09 · W2 | Where should unattended work execute and how should it recover? | Compare a local process, hosted jobs and durable orchestration using a crash during a scheduled upload. Decide storage, secrets and alerting alongside it. |
| D10 · W3 | Which creative elements are shared and which are destination-specific? | Adapt one concept twice. Check duplicated effort, rights, safe zones, attribution and how much code changes. |
| D11 · R1 | Is optimization worth automating? What objective and evaluation design are defensible? | Compare a simple allocation rule to a challenger on later data with uncertainty and costs. |
| D12 · R2 | Which actions may execute without a fresh human decision? | Owner specifies account, content class, allowed action, expiry, spend and rollback. Platform-required consent always applies. |

No database, framework, cloud, model vendor, deployment topology or API contract is selected by this document. Keep decisions close to the first concrete need.

## 5. Crawl

### C0 · Establish the starting point

- **C0.1** Inspect project instructions, dependencies, existing test commands, media tools, supported OS and local resource constraints. Record what actually ran and any pre-existing failures.
- **C0.2** Map the smallest change to D01 and D02. Use existing conventions where available. If a material decision is unresolved, bring the options to the owner together. Continue unrelated fixture and test design.
- **C0.3** Create a fictional example, expected outcomes and a one-paragraph operator journey. Define the exact demo and test commands in the project's own documentation.

**Exit** — A reviewer can tell which files will change, what the demo proves, and how to run it without credentials.

### C1 · Offline vertical slice

**Story** — As the owner, I can provide a brief, get a playable preview and inspect what produced it, even without a model or social account.

Proposed test fixture, independent of provider formats.

~~~json
{
  "id": "demo-001",
  "mode": "fixture",
  "series": "Tiny mysteries",
  "premise": "A key turns up inside a sealed jar.",
  "language": "en",
  "target_seconds": 12,
  "scenes": [
    {"id": "s1", "start": 0, "end": 4, "line": "How did the key get inside?", "visual": "key in jar"},
    {"id": "s2", "start": 4, "end": 8, "line": "The lid was never opened.", "visual": "sealed lid"},
    {"id": "s3", "start": 8, "end": 12, "line": "The jar was built around it.", "visual": "jar halves joining"}
  ]
}
~~~

The 12-second fixture tests assembly only. Use simple original shapes, timed captions and a generated test tone or local narration. No fetched media. A fixture is never eligible for approval or publication.

| Ticket | Behavior | Acceptance |
|---|---|---|
| C1.1 | Validate required fields, unique scene IDs, time order, non-overlap and final duration | Overlapping scenes fail before rendering and identify the offending IDs |
| C1.2 | Build a timed sequence from supplied assets or local stand-ins | Three distinct beats appear in order with matching captions and audible audio |
| C1.3 | Produce preview, readable manifest and result summary | Proposed fixture target is a playable 720 × 1280 MP4 within 0.25 seconds of 12 seconds. Inspect decoded audio, first, middle and last frames |
| C1.4 | Record input revision, output location, checks, elapsed time and cost | A repeat preserves prior work, gives the same scene order and timing, and records zero external charges |
| C1.5 | Fail safely and recover | Interrupt a render and rerun. Partial output is never marked ready. Missing assets yield an actionable error |
| C1.6 | Document the first-run path | After documented dependency setup, one local action renders the fixture with outbound access disabled. Tests run without secrets |

**Demo** — Show the preview, manifest, invalid-input test and interrupted-run recovery. Report actual commands, results and unresolved limitations. Stop this assignment here unless further milestones are authorized.

### C2 · One real creative workflow

**Story** — The owner enters a seed and approves an idea. The system carries the selected concept through to a reviewable video with no hand-editing of internal records.

1. **C2.1 — Brief.** Capture audience, specific viewer payoff, format version, duration range, source notes, exclusions, budget and destination. Allow an evergreen or expiring idea. Block stale time-sensitive claims pending review.
2. **C2.2 — Ideation.** Propose three distinct angles with hook, payoff, required evidence, differentiation and estimated cost. Show prior similar ideas. Owner selects or edits one. A single structured model response can cover this and the outline.
3. **C2.3 — Script.** Produce timed scene intentions, narration, visual requirements and caption text. Distinguish fiction from factual claims. Attach evidence to factual claims and flag unresolved assertions. Validate structure and reading time before generating assets.
4. **C2.4 — Assets.** Use one approved path for narration and visuals. Reuse eligible assets. Record provenance, review rights and costs. Time scenes against actual audio. A failed scene may be replaced without purchasing unrelated assets again.
5. **C2.5 — Preview.** Render captions and audio, verify duration, legibility, continuity and playback. Show the operator the video, copy, costs, warnings and missing approvals together. Permit rejection with a reason and targeted revision.
6. **C2.6 — Learning record.** Capture owner edit minutes, rejection reason, model or input version and material changes. Separate fixture, imported AI output and live model calls in reporting.

**Exit** — Produce three original private drafts on distinct briefs using real AI assistance. At least one generation step must run from the workflow to claim automated generation. An imported response tests downstream behavior only. Revise one scene and verify prior output and costs remain traceable. If the owner would publish none, revisit the premise or production method before adding features.

### C3 · Release and reconcile

**Story** — The owner sees exactly what will be posted and can associate the published result with the correct revision.

- **C3.1** Show one review checklist. Does the first beat make a clear promise? Does the ending deliver it? Are captions readable on a phone, audio understandable and visuals intentional? Are factual support, usage rights and required disclosures resolved? Record pass, revise or reject by item. Technical, rights and unresolved factual failures block release.
- **C3.2** Freeze the approved media revision, account alias, destination, copy, visibility and disclosure choices. Any material edit invalidates approval. Export the video and a human-readable posting sheet together. Include a thumbnail or subtitle file only if useful.
- **C3.3** Owner uploads through the chosen platform and records external ID or URL, actual publication time and any edits made during upload. Record platform edits as a new reviewed release record. Export alone never counts as published.
- **C3.4** Match on destination, account and external ID. Re-entry updates the same publication. When status is ambiguous, ask the owner to verify the live account before trying again. Allow removed, private and failed outcomes without deleting history.

**Exit** — One real approved post has a confirmed destination reference. A repeated confirmation produces one publication. Editing the approved caption forces re-review. If the owner declines release, mark live validation pending.

### C4 · Close the loop

**Story** — The owner can determine what the pilot cost, what happened to the posts and which creative change deserves another test.

- **C4.1** Support manual entry or a documented import with field validation and a preview of additions, updates and rejected rows. Use synthetic snapshots first.
- **C4.2** Collect proposed 24-hour and 7-day observations. Keep actual observation age. Flag overdue entries. Never reconstruct an earlier reading from a current cumulative counter.
- **C4.3** Produce the report in section 7 for the agreed pilot. Provide a path from each summary to its input records and a list of missing data.
- **C4.4** Write the next experiment brief using one learning, one uncertainty and one change. The owner records continue, revise or stop and the reason.

**Exit** — At least one real post has an observed outcome and a next decision. For the planned six-post comparison, show coverage by treatment and wait until each included post is old enough. If the pilot stops early, label it incomplete, explain why and omit any winner claim. A fixture-only run cannot pass C4.

## 6. Contracts

These are logical records and behavioral guarantees. They may share a file, table or application boundary. Build only fields needed by the current ticket.

| Record | Minimum information | Invariant |
|---|---|---|
| Brief and idea | Identity, audience, niche, angle, format version, evidence, expiry, hypothesis | Preserve what was proposed separately from what was chosen |
| Creative revision | Parent, script, scene timing, asset references, generator settings, prompt version | Revising cannot rewrite an approved artifact |
| Asset | Source, usage terms, allowed destinations, proof, expiry, fingerprint | Unknown or expired rights block affected releases |
| Run and attempt | Mode, operation, revision, status, timestamps, estimate, charge, error, retry link | A retry is separately traceable, including billable failures |
| Release | Revision, destination, account, copy, disclosure choices, approval time and reviewer | Approval binds the exact package |
| Publication | Release, external reference, visibility, status, actual publish time | A schedule or export is distinct from a confirmed publication |
| Observation | Publication, source, metric definition, value, unit, observed time, reporting interval, permission | Missing, withheld, ineligible and true zero remain distinct |
| Financial entry | Amount, currency, period, attribution, status, source reference | Estimates and settled amounts cannot both count as realized revenue |
| Experiment | Hypothesis, assignment, treatment version, primary outcome, window, exclusions, decision | Preserve original intent when later interpretation changes |

Use stable identifiers and UTC instants. Display the owner's timezone for scheduling and the budget timezone for caps. Keep revisions of corrected imports. Prefer references over retaining unnecessary third-party media. Respect source-specific deletion and refresh requirements even where historical detail must be discarded.

### Failure behavior

| Condition | Required result |
|---|---|
| Estimated call plus committed and pending spend exceeds a cap | Stop before the call. Show remaining allowance and cheaper options |
| Unknown maximum cost or provider timeout after submission | Hold the allowance, reconcile provider status or request owner review before paid retry |
| Invalid generated structure | Return field errors. Retry only within authorized limits or accept corrected input |
| Asset or narration changes | Invalidate dependent timing, captions, render and approval as applicable. Preserve unrelated assets |
| Authentication expires | Pause affected external work. Continue unrelated local work |
| Outcome of publish request unknown | Reconcile against provider status and destination before retrying. Never blindly resubmit |
| Imported metric changes or decreases | Retain correction and provenance within allowed retention. Flag for review |
| Owner pauses | Prevent new paid and publish actions. Surface already submitted jobs requiring separate cancellation |

Treat external text as untrusted input. Isolate it from instructions, credentials and tool permissions. Never let model output authorize spending, publishing or account changes.

## 7. Measurement

### Proposed first experiment

**Question** — Within one series, does a question hook or an immediate consequence produce a more promising audience response at comparable cost?

- Preassign three original briefs per treatment across similar topic and time blocks. Keep narrator, format, duration band and production quality as consistent as practical. Avoid posting duplicate edits.
- Select one primary observable measure before publishing. Prefer a consistently defined retention measure if available. Otherwise use an authorized reach measure and explicitly state that retention remains unknown.
- Proposed measurement bands are 24 hours ± 3 hours and 7 days ± 12 hours. Keep off-window data visible but outside matched summaries. Define tie handling and exclusions before reading results.
- Record suppressed, removed and failed posts separately from creative outcomes. Report how many never went live. Do not remove low performers merely because they are inconvenient.
- Six posts can reveal workflow problems and generate hypotheses. Topic differences, timing and recommendation variance remain serious confounders.

### Scorecard

Show one row per platform, account, niche, format version, treatment and age band where permitted. Include sample size, eligible observations, missingness, individual results, median and range where allowed. Keep platform-defined metrics separate. Never assume views mean the same thing across providers.

| Question | Measure | Interpretation |
|---|---|---|
| Can we make good drafts? | First-pass approvals divided by reviewed first drafts | Show rejection reasons alongside rate |
| What effort does it take? | Total operator minutes divided by distinct approved creatives | Include time spent on rejected drafts. Undefined with no approvals |
| What does one successful creative cost? | All pilot variable production charges divided by distinct approved creatives | Include failed generations and retries. Count shared generation once |
| Did viewers respond? | Chosen native outcome at matched age | Preserve source definition. Use only authorized comparisons |
| Can we earn? | Confirmed attributable earnings less variable costs | Mark incomplete when revenue coverage is unknown |
| Is it worth the owner's time? | Contribution less fixed costs and owner hours × chosen hourly value | Display cash result and labor-adjusted result separately |

**Worked acceptance fixture** — Three drafts, two approvals, three publications, $6 of shared production including $1 of failed attempts, $1 of incremental distribution and 40 minutes of labor. Expected production cost per approval is $3 and time per approval is 20 minutes. With complete confirmed earnings of $9, contribution is $2 before fixed costs and labor. If earnings are unavailable, show $7 known spend and unknown contribution. A duplicate import must leave every total unchanged.

**Decision rule** — Show separate quality, cost, audience and revenue findings. If production exceeds the owner's budget, fix the expensive step. If quality passes but the audience signal is weak, revise the creative hypothesis. If data are sparse, collect more observations or stop. Scale only when the owner accepts the evidence and downside. A composite score must never hide missing revenue or weak evidence.

## 8. Walk

Automate the most expensive recurring manual task first. Use C4 time and rejection records to decide whether that is research, editing, posting or data entry.

### W1 · Market intelligence and experiment planning

1. Start with an owner-curated list plus one permitted recurring source. Record origin, retrieval time, region, audience, topic, creative technique, supporting evidence, coverage and expiry. Distinguish observed signals from AI interpretation.
2. Group related examples by topic and format. Show a representative example, contradictory evidence and possible sampling bias. Separate search demand, observed creator supply and performance on owned accounts.
3. Where permitted, compare changes over equal time intervals across independent creators. A single viral example has low confidence. Lack of accessible data is unknown competition. Never call it an underserved market on that evidence alone.
4. Produce a weekly shortlist with audience fit, freshness, confidence, estimated cost, differentiated angle and reason to pass. Start with explained high, medium or low ratings. Calibrate against later outcomes before introducing numeric weights.
5. Convert an accepted opportunity into a brief. Track which sources yielded approved ideas and whether trend-led content justified the effort versus evergreen content.

**Exit test** — Feed two duplicate signals, one expired topic, one evergreen idea and an unsupported popularity claim. The shortlist groups duplicates, excludes expired opportunities, labels uncertainty and links the selected brief back to evidence. A missing source cannot halt ordinary production.

### W2 · One reliable publishing and reporting integration

- Document a capability matrix per account covering upload, schedule, status lookup, required user actions, visibility, labels, media limits, obtainable metrics, quotas, retention and allowed analysis. Unsupported capabilities return an explicit reason and manual path.
- Prove a minimal private or test flow where supported. Verify the owner can revoke access. Move to real publishing only with appropriate authorization. Scheduling must retain destination timezone and handle ambiguous local times.
- Add a review queue with preview, due time, spend, blockers, retry and cancellation. Recheck approval, rights and expiry at dispatch. Track accepted, processing, confirmed, failed and unknown outcomes separately.
- Import at least one permitted metric and reconcile against the native interface at a comparable time. Document lag and discrepancies. Continue manual entry for unavailable fields.

**Exit test** — An expired credential pauses only the affected account. Simulate a lost upload response and a replayed callback. Confirm no duplicate publication or duplicate charges. If automatic posting is unavailable, retain assisted publishing and report that limitation explicitly.

### W3 · Second platform

Adapt a single approved concept for a second destination. Verify aspect ratio, duration, caption layout, title, audio license, labeling, calls to action and visibility independently. Permit independent approval and failure. Preserve shared costs once and separate per-destination costs. Compare additional operator time and incremental earnings where attributable.

**Exit test** — One concept yields two traceable releases. A failure on one leaves the other intact. A destination-specific edit invalidates only its approval. Adding the second platform should not require rewriting ideation or scene generation.

## 9. Run

### R1 · Test the recommendations before acting on them

- Choose a simple baseline such as an owner-selected weekly mix. Define the objective, minimum useful improvement, attribution window and data permissions before evaluating alternatives.
- In shadow mode, record what the system would have recommended, its evidence, uncertainty and cost before outcomes arrive. Keep human choices unchanged. Historical comparisons cannot reveal the outcomes of unmade videos.
- Use mature observations and chronological holdouts. Group variants of the same creative to avoid leakage. Compare against the baseline with uncertainty. Test whether one outlier dominates.
- Where justified, design a prospective, limited comparison with a predefined stopping rule and owner-approved downside. Keep exploring new formats within budget. Use a fixed rule when evidence cannot support a more complex model.

**Exit** — A dated evaluation explains whether the challenger improved the chosen objective, what remains unknown and whether to promote, revise or retire it. Predictive accuracy alone does not prove incremental profit.

### R2 · Bounded autonomy

Authorize actions separately for ideation, rendering, scheduling and publication. Persist policy scope and expiry. Apply independent account and aggregate spend caps, concurrency limits, daily volume ceilings, freshness checks and quality gates. Escalate exceptions to an owner-visible queue. Default back to review when policy, permission or outcome is uncertain.

**Exit drill** — Trigger a sudden cost increase, stale trend, revoked credential, missing analytics and global pause. Verify the system blocks affected actions, explains outstanding work, reconciles in-flight charges and can revert to the last approved configuration. External publications may require manual takedown. Never promise that rollback removes public copies.

## 10. Verification

### Minimum regression suite

| Test | Introduce by | Expected evidence |
|---|---|---|
| T01 · Offline happy path | C1 | Playable fixture, audio, timed frames, manifest, zero external traffic |
| T02 · Invalid timing and crash | C1 | Named validation errors and successful recovery without false readiness |
| T03 · Budget boundary | C2 | With $0.80 committed against $1, a $0.21 reservation fails. A $0.20 reservation succeeds exactly once |
| T04 · Targeted edit | C2 | Unrelated assets reused, dependent outputs refreshed and all costs preserved |
| T05 · Stale approval | C3 | Changing destination, caption or media prevents release until reviewed |
| T06 · Duplicate confirmation | C3 | Repeated entry yields one publication |
| T07 · Observation integrity | C4 | Null, zero, off-window and corrected metrics remain distinguishable |
| T08 · Accounting | C4 | Worked fixture in section 7 passes, including missing revenue and duplicate import |
| T09 · Trend hygiene | W1 | Stale, duplicated and weakly supported signals handled explicitly |
| T10 · Uncertain upload | W2 | Lost response reconciled without a blind repost |
| T11 · Destination isolation | W3 | Independent approvals and no duplicated shared costs |
| T12 · Policy rollback | R2 | Pause, reconciliation, alert and recovery demonstrated |

### Milestone completion record

For each milestone, update a short project log with the following fields.

~~~text
Milestone / date / revision
Status (planned, in progress, blocked, demonstrated, accepted)
Operator journey demonstrated
Commands run and observed results
Fixture evidence vs live evidence
Owner minutes, confirmed cost, pending cost
Defects, missing permissions, unresolved decisions
Next smallest ticket and owner action, if any
~~~

A ticket is ready for review when its acceptance checks run, failures are explained, setup instructions are current and no secret or paid action is hidden in the ordinary test path. Keep the master document as a baseline. Record deliberate scope changes with the owner rather than silently expanding a milestone.

## 11. Handoff

### Copy this into the first coding session

> Read AI-Video-Pipeline-Master.md and the repository instructions. Work on C0 and C1 only. First inspect the repository and existing media tooling. Report the smallest viable offline path and surface any material D01 or D02 decision with alternatives, costs and a recommendation. Follow existing conventions where they resolve the choice. If the project is greenfield, prepare the example fixture and acceptance plan while awaiting agreement on the demo implementation. Do not commit the project to a production stack.
>
> Implement the offline brief-to-preview workflow, manifest, validation, recovery test and concise operator instructions. Use original local stand-ins. No hosted inference, social accounts, payments, external publishing or deployment. Run T01 and T02, inspect actual playback or decoded frames and audio, and distinguish checks you performed from checks still pending. Deliver the exact commands, changed files, preview location, remaining decisions and the smallest owner checklist for C2. Do not build future milestones speculatively.

### Next planning conversation

After the demo, decide which audience promise is specific enough to test, what would make the owner reject a draft, what amount of time and money the pilot can lose, and which observable result would justify a second batch. Resolve D03–D05 with those answers. Do not ask for every future infrastructure preference up front.

## 12. References

Use these primary documentation entry points during feasibility checks. Recheck current terms for the actual account, region and integration before enabling live behavior. Record verification date, approved scopes, restrictions and fallback in the capability matrix.

| Source | Implementation consequence |
|---|---|
| [TikTok content sharing guidelines](https://developers.tiktok.com/docs/en/content-sharing-guidelines) | Private team upload utilities face Direct Post eligibility constraints. Check consent, review and visibility before investing in direct integration. |
| [TikTok video fields](https://developers.tiktok.com/docs/en/tiktok-api-v2-video-object) | Confirm actual accessible fields. Do not promise retention or payouts from public counters. |
| [TikTok Research API eligibility](https://developers.tiktok.com/docs/en/research-api-faq) | Commercial market intelligence should not depend on research access. |
| [TikTok trend discovery](https://ads.tiktok.com/resources/help/article/how-to-use-trends) | Candidate manual research source. Availability in a UI does not grant automated reuse rights. |
| [YouTube uploads](https://developers.google.com/youtube/data/reference/rest/v3/videos/insert) | Verify audit and visibility restrictions for the project. |
| [YouTube Analytics definitions](https://developers.google.com/youtube/analytics/metrics) | Keep native definitions and reporting windows explicit. |
| [YouTube developer policies](https://developers.google.com/youtube/terms/developer-policies/) | Check derived metrics, permitted analysis, data retention and any additional approvals before custom scoring. |
| [Instagram API documentation](https://www.postman.com/meta/instagram/documentation/6yqw8pt/instagram-api) | Verify account type, publishing permissions and available insights. |
| [Buffer scheduling documentation](https://developers.buffer.com/guides/posts-and-scheduling.html) | Example of automatic and notification workflows to evaluate under D08. No vendor commitment. |
