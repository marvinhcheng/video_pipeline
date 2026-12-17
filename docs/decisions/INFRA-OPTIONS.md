# AI video pipeline: E2E infra and provider decisions

Dec 17, 2026 · @marv

The recommended stack is a local-first Python pipeline: Claude for scripts, ElevenLabs for voice, music and caption timing, fal.ai as one gateway for image and video models, and ffmpeg for rendering, with SQLite and a file store as the record of truth. Every external service sits behind a small adapter so it can be swapped by changing config, not code. A stills-based 60-second short should cost roughly $0.50 to $1 in usage; fully generated video clips push that to $5 to $9.

## Owner decisions needed

Only four choices change cost, rights or direction enough to need you. Everything else below is decided and reversible.

1. **First platform.** Recommended: YouTube Shorts. It has an official upload API and a free analytics API with retention metrics. TikTok and Instagram need app audits or a paid scheduler before posting can be automated.
2. **Visual style and cost tier.** Recommended: AI stills with motion (pans, zooms, cuts) plus at most one or two generated video clips per short. About $0.50 to $2 per short, versus $5 to $9 for fully generated video.
3. **Voice.** Recommended: a stock ElevenLabs voice. Cloning your own voice is possible but ties the channel to your identity and needs a consent step.
4. **Starting budget.** The spec defaults paid spend to $0. A cap of about $50 per month (part of it going to an ElevenLabs paid plan, which commercial use requires) covers C2 through C4 comfortably. Live generation stays blocked until you set a number.

## All decisions at a glance

| # | Decision point | Recommendation | Main alternatives | Swap boundary | Needed by |
| --- | --- | --- | --- | --- | --- |
| 1 | Language and tooling | Python 3.12, uv, Pydantic v2, Typer | Poetry, plain pip | n/a | C1 |
| 2 | Script and ideation LLM | Claude Opus 5.5 via Anthropic SDK, structured outputs | OpenAI, Gemini, Claude Sonnet 5.5 | `ScriptWriter` | C2 |
| 3 | Voice (TTS) | ElevenLabs, convert-with-timestamps | Gemini Flash TTS, OpenAI TTS, Cartesia, local Kokoro | `VoiceProvider` | C2 |
| 4 | Images | Gemini Nano Banana 2.1 via fal.ai | FLUX 3 Klein, Ideogram 4.5, GPT Image 2 | `ImageProvider` | C2 |
| 5 | Video clips | Kling 3.0 image-to-video via fal.ai, hero beats only | Veo 3.1 Fast, Wan 2.6, Runway Gen-4.5 | `VideoProvider` | C2 (optional) |
| 6 | Music and SFX | Licensed library tracks first, ElevenLabs Music and SFX when needed | Stable Audio, Suno (avoid) | `AudioProvider` + asset rights record | C2 |
| 7 | Composition and render | Own timeline JSON rendered by ffmpeg | MoviePy, Remotion, Shotstack | `Renderer` | C1 |
| 8 | Captions and alignment | TTS timestamps to ASS subtitles, WhisperX fallback | ElevenLabs forced alignment | `Aligner` | C1 |
| 9 | Records and assets | SQLite via SQLAlchemy plus content-addressed files | Postgres, S3 or R2 | Repository layer, `BlobStore` | C1 |
| 10 | Orchestration and runtime | Idempotent step runner on your Mac | DBOS, Prefect, Temporal; VPS or Modal | `Step` interface | C1, revisit W2 |
| 11 | Secrets | 1Password CLI `op run` injecting env vars | .env file, Doppler, Infisical | pydantic-settings | Before C2 |
| 12 | Operator UI | CLI plus static HTML review page, Streamlit queue at C3 | FastAPI with HTMX, NiceGUI | Service layer | C1, C3 |
| 13 | Cost and budget | Own ledger with reserve-then-settle and provider caps | LiteLLM spend tracking | `BudgetGate` | C2 |
| 14 | First platform and posting | YouTube Shorts, manual upload, API after audit | TikTok via scheduler, Instagram | `Publisher` | C3, W2 |
| 15 | Analytics | Manual entry, then YouTube Analytics API | Scheduler analytics, CSV exports | `MetricsSource` | C4, W2 |
| 16 | Trend research | Manual curation plus YouTube Data API and RSS | Exploding Topics, Glimpse | `SignalSource` | W1 |
| 17 | Observability | structlog JSON logs and run manifests, Sentry when unattended | Logfire, Grafana | Logging config | C1, W2 |
| 18 | CI and testing | GitHub Actions, ruff, pyright, pytest, golden render test | n/a | n/a | C1 |

## Architecture and swappability

The pipeline is a loop of eight stages over one shared core. Each stage calls a Python `Protocol` (the adapter name in grey), never a vendor SDK directly, so changing provider means adding one adapter class and changing a config line.

*Diagram: Every stage reaches providers only through an adapter (pipeline stages, chosen provider and adapter for each)*

Three rules keep swaps cheap:

1. **Our formats, not theirs.** Briefs, scripts, timelines and word timings are our Pydantic models. Adapters translate at the edge, so no vendor’s schema leaks into the core.
2. **Provider and model are config.** A `providers.yaml` maps each role to an adapter, model id and price entry. Every output records exactly which ones produced it.
3. **Every adapter has a local fake.** Fixture adapters (test tone, shapes, canned script) run the whole loop offline, which is how C1 and CI work and how a new provider is checked against the same tests.

## Generation providers

Generation is where cost and rights risk live, so every provider is called through an adapter that returns the asset plus a provenance record: provider, model id, settings, prompt version, cost and license terms. Prices below are list rates checked in Oct to Dec 2026 and change often; the price table lives in config, not code.

### Script and ideation LLM

**Recommendation: Claude Opus 5.5 through the official `anthropic` SDK, using structured outputs so every response validates against the Pydantic brief and script models.** A brief, three angles and a timed script use roughly 10k input and 4k output tokens, about $0.12 per draft at $4 and $20 per million tokens. Use Claude Haiku 5.5 ($0.10 and $0.50) for cheap bulk work like tagging trend signals.

| Option | Price per 1M tokens (in / out) | Tradeoff |
| --- | --- | --- |
| Claude Opus 5.5 | $4 / $20 | Strong writing and instruction following, native structured outputs, web search tool for sourced claims |
| Claude Sonnet 5.5 | $2 / $10 | Half the cost; test it against Opus on your rubric once drafts exist |
| OpenAI or Gemini | varies | Viable; adds a second SDK and prompt tuning |
| Router (LiteLLM, OpenRouter) | pass-through plus fee | One interface for many vendors, but hides provider features and adds a dependency |

Swap boundary: `ScriptWriter.generate(brief) -> Script`. Prompts are versioned files; the record stores model id and prompt version so drafts stay comparable.

### Voice (TTS)

**Recommendation: ElevenLabs, using the convert-with-timestamps endpoint.** It returns character-level timing with the audio, which drives captions and scene timing with no extra alignment step. A 60-second script is about 900 characters, so voice costs roughly $0.05 to $0.10 per short. Commercial use requires a paid plan; the free tier is non-commercial.

| Option | Approx. price per 1M characters | Tradeoff |
| --- | --- | --- |
| ElevenLabs v3 / Flash v2.5 | \~$100 / \~$50 effective | Best expressiveness, timestamps, same account covers music and SFX |
| Gemini 3.1 Flash TTS | token-priced, cheap | No cloning, preview status |
| MiniMax speech-2.8 | $60 to $100 | Good quality; weak consent checks on cloning |
| Cartesia Sonic | plan credits | Built for real-time agents, not narration |
| Local Kokoro or Piper | free | Fixture and offline tests only |

Swap boundary: `VoiceProvider.synthesize(text, voice) -> (audio, word_timings)`. If a provider lacks timings, the `Aligner` fills them in.

### Images

**Recommendation: Gemini Nano Banana 2.1 through fal.ai** (about $0.034 per 1K image), with FLUX 3 Klein (about $0.009) for cheap drafts. Gemini’s image model takes reference images, which helps keep a character or style consistent across scenes. Eight stills per short cost about $0.10 to $0.30.

**Gateway choice: fal.ai.** One account, one key and prepaid credit cover most image and video models, and switching models is a string change. Replicate is the close alternative. Going direct to Google or Kling is cheaper at scale but means one integration per vendor. Commercial terms still come from each underlying model, so the asset record stores the model’s license.

### Video clips

**Recommendation: use image-to-video only for one or two hero beats per short**, via Kling 3.0 on fal.ai (about $0.08 per second at 720p). Two 5-second clips add about $0.85. Generating a full 60 seconds of video costs $5 to $9 and multiplies retry cost, so it is a test treatment, not the default.

| Model | Approx. price per second | Notes |
| --- | --- | --- |
| Wan 2.6 flash | $0.025 silent, $0.05 with audio | Cheapest usable; good for drafts |
| Grok Imagine Video 1.5 Lite | $0.03 at 720p | Native audio |
| Kling 3.0 | \~$0.084 at 720p | Strong motion and consistency |
| Veo 3.1 Fast | $0.10 silent, $0.15 with audio | High quality, native audio |
| Runway Gen-4.5 | \~$0.12 | Strong editing tools, credit-based |

Swap boundary: `ImageProvider` and `VideoProvider`, both async submit-then-poll, because video jobs take minutes and the cost record must survive a crash mid-job.

### Music and sound effects

**Recommendation: start with a small library of royalty-free tracks you download once, with the license proof stored beside each file.** It costs nothing and rights are clear. Add ElevenLabs Music and SFX (same account as voice) when you want tracks matched to each video; ElevenLabs says its music model was trained on licensed data and is cleared for commercial use on paid plans. Avoid Suno: it has no official API and its ownership terms changed after its label deal. Stable Audio is the fallback if you want something self-hostable.

Swap boundary: `AudioProvider` for generation and an `Asset` record with usage terms, so unknown or expired rights block release as the spec requires.

## Assembly: composition and captions

### Composition and rendering

**Recommendation: define our own timeline as JSON (scenes, layers, timings, caption track, audio tracks) and render it with ffmpeg called from Python.** The timeline is the D02 contract: it is what the LLM plans, what the owner revises, and what any renderer consumes. ffmpeg is free, fast on a laptop CPU, deterministic, and handles pans and zooms on stills, crossfades, audio ducking, loudness normalization to -14 LUFS and burned-in captions. Pillow draws title cards and overlays.

| Option | Cost | Tradeoff |
| --- | --- | --- |
| ffmpeg behind own timeline | free | Full control and speed; filter graphs are verbose, so wrap them in a tested builder |
| MoviePy 2 | free | Easiest Python API; slow renders and memory heavy for 1080x1920 |
| Remotion (React) | free for teams of 3 or fewer; otherwise $0.01 per render, $100 monthly minimum | Best motion graphics and templates; adds a Node stack beside Python |
| Shotstack, Creatomate | per-render subscription | Hosted JSON templates; recurring cost and vendor lock-in |

Swap boundary: `Renderer.render(timeline) -> video`. If motion design becomes the bottleneck, a Remotion renderer can consume the same timeline without touching upstream steps.

### Captions and alignment

**Recommendation: build word timings from the TTS timestamps and write them as an ASS subtitle file, burned in by ffmpeg with word-by-word highlighting.** Also export SRT for platforms that accept caption files. When audio comes from somewhere without timings (imported narration, a different TTS), run forced alignment locally with WhisperX or stable-ts; ElevenLabs’ forced alignment API is the hosted fallback.

Swap boundary: `Aligner.align(audio, text) -> word_timings`. The caption styler only sees timings, so caption look changes never touch providers.

## Platform: storage, runtime, secrets, UI and budget

### Records and asset storage

**Recommendation: SQLite for every record in the spec’s contracts (briefs, revisions, assets, runs and attempts, releases, publications, observations, ledger), accessed through SQLAlchemy 2 with Alembic migrations, plus a content-addressed file store (`assets/<sha256>`) for media.** One file is trivially backed up and inspected, and it handles one operator easily. Media is never edited in place, so a revision can never rewrite an approved artifact.

Upgrade path: the same SQLAlchemy models run on Postgres (Neon, Supabase or a VPS) when two machines need the data. The `BlobStore` interface gets an S3-compatible backend (Cloudflare R2 has no egress fees) when rendering moves off your Mac. Back up the database and blob folder nightly to R2 or Backblaze B2 once real assets exist.

### Orchestration and where it runs

**Recommendation: a small in-house step runner, run from the CLI on your Mac, through C4.** Each step (script, voice, images, clips, render) is a function with typed inputs, a cache key computed from those inputs, and a Run and Attempt row written before and after. Rerunning skips finished steps, and a crash never marks partial output ready. This is the exact recovery behavior C1.5 and T02 require, and it needs no server.

| Option | When it fits | Tradeoff |
| --- | --- | --- |
| Own idempotent runner | C1 to C4 | Smallest; we own retries and status |
| DBOS (Python, SQLite or Postgres) | W2 unattended scheduling | Durable workflows as decorators; light footprint |
| Prefect | W2 with a UI for runs | Mature, hosted UI; heavier |
| Temporal, Dagster | Larger teams | Strong guarantees; too much ops for one person |

Runtime path: Mac for Crawl. At W2, scheduled uploads need an always-on host: a small VPS (Hetzner, about $5 to $10 per month) or Fly.io runs the same code. No GPU is needed because all inference is hosted. Modal is the option if we ever self-host a model.

### Secrets

**Recommendation: keep keys in 1Password and inject them with `op run -- vp ...`, read by pydantic-settings.** The repo holds only references like `op://video/elevenlabs/key`; no secret is ever in a file, prompt, log or fixture. A gitignored `.env` is the fallback if you prefer not to use 1Password. On a hosted runner, use that host’s secret store or GitHub Actions secrets. Create one scoped key per provider with a spending limit set at the provider, and add gitleaks to pre-commit to block accidental commits.

### Operator UI

**Recommendation: a Typer CLI (`vp brief`, `vp draft`, `vp review`, `vp publish-sheet`) plus a generated HTML review page that plays the preview beside script, costs, warnings and the release checklist.** At C3, add a small Streamlit app for the approval queue and metric entry, calling the same service layer as the CLI. If W2 needs a richer queue, FastAPI with HTMX replaces Streamlit without touching pipeline code.

### Cost tracking and budget enforcement

**Recommendation: our own ledger in SQLite with reserve, settle and release.** Before each paid call, the `BudgetGate` estimates cost from a versioned price table, reserves it against per-draft and monthly caps, and refuses if committed plus pending plus the estimate exceeds a cap (test T03). After the call it settles the actual charge, including billable failures. Provider-side limits are the second wall: an Anthropic workspace spend limit, prepaid fal.ai credit, and ElevenLabs plan credits. Reconcile the ledger against provider dashboards monthly. Router tools like LiteLLM can track spend, but they only see LLM calls, so they cannot be the source of truth.

## Distribution and feedback

### First platform and posting route

**Recommendation: YouTube Shorts first, uploaded manually from a generated posting sheet through C3 and C4, then the YouTube Data API at W2.** Every platform blocks public automated posting from an unaudited app, so manual upload is not a compromise in Crawl.

| Route | What it takes | Tradeoff |
| --- | --- | --- |
| Manual upload with posting sheet | Nothing | Zero risk; a few minutes per post |
| YouTube Data API direct | Google Cloud project, OAuth, compliance audit | Without the audit, API uploads are locked private with no appeal. Default quota is 10,000 units a day |
| TikTok Content Posting API | App review plus audit | Unaudited apps post private only, 5 users a day; TikTok rejects internal tools for accounts you manage. The upload-to-drafts route sends a draft you finish in the app |
| Scheduler API (Ayrshare, upload-post, Buffer) | Paid plan and OAuth | Already audited for TikTok and Instagram; monthly fee and another vendor holding tokens |

If TikTok becomes the second platform (W3), use a scheduler API rather than pursuing our own TikTok audit. Swap boundary: `Publisher.publish(release) -> PublicationStatus`, with a `ManualPublisher` that always remains available.

### Analytics ingestion

**Recommendation: manual entry and CSV import in C4, then the YouTube Analytics API at W2.** It is free with the same OAuth grant and exposes retention metrics such as average view percentage, which suits the spec’s preferred primary measure. TikTok’s API exposes only public counters; deeper metrics need the in-app export or a scheduler’s analytics. Every import keeps the source metric’s definition and observation time, as the Observation contract requires. Swap boundary: `MetricsSource.fetch(publication, window) -> [Observation]`.

### Trend and research sources

**Recommendation: owner-curated lists plus the YouTube Data API (search and most-popular charts) and RSS feeds for the niche, summarized by Claude with its web search tool so each idea carries cited evidence.** TikTok’s Creative Center is useful for manual browsing but grants no automated reuse, and its Research API is not available for commercial work. Paid sources like Exploding Topics or Glimpse are worth testing only after W1 shows which sources yield approved ideas. Swap boundary: `SignalSource.collect() -> [Signal]`, so a missing source never blocks production.

## Engineering: observability and CI

### Observability

**Recommendation: structured JSON logs with structlog, one log file and one manifest per run, so any output traces back to its inputs, model versions and costs.** Log redaction filters strip anything that looks like a key. Once work runs unattended (W2), add Sentry’s free tier for errors and a push alert through ntfy or email for failed or blocked publishes. Logfire (from the Pydantic team) is a good option if we later want traces of every LLM and provider call in one view.

### CI and testing

**Recommendation: GitHub Actions running ruff, pyright and pytest on every push, with ffmpeg installed so the golden fixture render (T01) runs in CI.** That test checks duration within 0.25 seconds, resolution, an audio stream, and decoded first, middle and last frames with ffprobe. Provider adapters are tested against recorded responses (respx or VCR cassettes), so CI never needs secrets or spends money. A manually triggered live smoke test, capped at a few cents, verifies real providers before a milestone demo. pre-commit runs ruff and gitleaks locally.

## Prerequisites these choices unlock

None of these are needed for C1, which runs fully offline. They become due at the milestone shown.

| Account or setup | Purpose | Due |
| --- | --- | --- |
| ffmpeg installed on your Mac (Homebrew) | Rendering and probing | C1 |
| 1Password vault for the project (or a local .env) | Secret references | Before C2 |
| Anthropic Console account with a workspace spend limit | Scripts and ideation | C2 |
| ElevenLabs paid plan | Commercial voice, timestamps, later music and SFX | C2 |
| fal.ai account with prepaid credit | Image and video models | C2 |
| Royalty-free music tracks with saved licenses | Background music | C2 |
| YouTube channel with recovery and MFA, Studio analytics access | First destination | C3 |
| Google Cloud project, OAuth consent screen, YouTube API audit request | Automated upload and analytics | W2 |
| Small VPS or Fly.io app, Sentry project | Unattended runs | W2 |

## Sources

Prices and terms checked 17 Dec 2026 unless noted; recheck before enabling billing.

- [Image and video API pricing, Oct 2026](https://www.developersdigest.tech/blog/image-video-generation-api-pricing-2026)
- [TTS pricing comparison, Aug 2026](https://invideo.io/blog/ai-voice-model-pricing/)
- [ElevenLabs create speech with timing](https://elevenlabs.io/docs/api-reference/text-to-speech-with-timestamps)
- [ElevenLabs forced alignment](https://elevenlabs.io/docs/capabilities/forced-alignment)
- [ElevenLabs vs Suno on music API and licensing](https://elevenlabs.io/blog/elevenlabs-vs-suno) (vendor-written)
- [Remotion license pricing](https://www.remotion.dev/docs/license/pricing)
- [TikTok Content Posting API guide, Nov 2026](https://www.socialync.io/blog/tiktok-content-posting-api-guide-2026)
- [TikTok content sharing guidelines](https://developers.tiktok.com/docs/en/content-sharing-guidelines)
- [YouTube API uploads and the private lock](https://www.codewords.ai/blog/automatic-youtube-uploader.md)
- [YouTube quota and compliance audits](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits?hl=en)
- Claude model pricing from Anthropic’s current model table (Nov 2026)
