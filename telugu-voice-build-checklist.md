# Telugu Voice — build checklist (v1)

*From the system-analyst. The simple app: type in English → get a Telugu voiceover clip. Broken into epics → stories, in build order.*

## Assumptions (tell me if any are wrong)
- **Stack:** one Cloudflare Worker hosts the app, holds the secret keys, and proxies the AI calls — the same pattern you already shipped with the World Cup app. Front end is plain HTML/CSS/JS.
- **Voice + language:** Sarvam AI for both translation (English → Telugu) and text-to-speech. Telugu only for v1. Two voices to start (one man, one woman).
- **Secrets:** Sarvam (and later Stripe) keys live only in the Worker's secret store, never in the browser.
- **Free tier:** short clips (~30 sec) with a watermark; a small monthly cap tracked per device.
- **Pro tier:** removes the watermark, allows longer clips, more minutes. Paid via Stripe.

## Phase 1 — the working demo (build this first)
Goal: a live link where you type English and hear/download a Telugu clip. Enough to show creators and test demand.

**EPIC 1 — Core voice generation** *(the heart)*
- Worker scaffold: serve the app, store the Sarvam key as a secret.
- `/api/translate` — English text → Telugu text (Sarvam translation).
- `/api/tts` — Telugu text → audio (Sarvam TTS), with a voice parameter.
- Front end: text box → "Make Telugu voice" → audio player → download.
- Edge-cache identical requests; basic input validation.

**EPIC 2 — Freshness controls** *(depends on Epic 1)*
- Mood presets (Upbeat reel / Calm story / Urgent ad / News read) → map each to Sarvam emotion + pace settings.
- Voice picker (man / woman).
- Speed slider.
- "Try again" re-render button.

**EPIC 3 — Free-tier guardrails** *(depends on Epic 1; protects your wallet)*
- Per-device free quota, enforced **on the server** (never trust the browser's count).
- 30-second / character cap on free clips.
- Watermark on free output (a short branded audio tag).
- Hard global spend cap on Sarvam + rate limiting.

➡️ **Ship Phase 1, get the live link, show it to creators.** This is the validation point.

## Phase 2 — turn it into money (build after Phase 1 works)
Goal: let people pay to unlock more.

**EPIC 4 — Accounts + payments**
- Simple login (email magic link or Google).
- Minutes "wallet" tracked on the server.
- Stripe checkout + webhook → upgrade the account to Pro.
- Gate Pro perks: no watermark, longer clips, more minutes.

**EPIC 5 — Share + measure**
- Shareable output (clean MP3; optional square audiogram for posting).
- Track the few numbers that matter: first clip made, free-limit hit (and *why*), upgrade.
- Brand + landing page polish (good use of Kimi here).

## Phase 3 — later (only after people are paying)
- "Clone your own voice" premium tier (via Sarvam's consent-based cloning) — the big upsell.
- More voices, more languages, the mom-helper app on the same backend.

## Build order (dependencies)
Epic 1 → (Epic 2 + Epic 3 in parallel) → **ship + validate** → Epic 4 → Epic 5 → Phase 3.

## Open questions for you (one at a time)
1. **Biggest one:** Do you want v1 to include payments (Phase 2) so it can make money on day one — or ship Phase 1 free first, confirm creators want it, *then* add payments? This changes how much we build before launch.

*(More to settle later: exact free limits, app name, domain, which two voices.)*
