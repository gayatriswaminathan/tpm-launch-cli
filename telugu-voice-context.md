# Telugu Voice — project context & decisions (saved June 2026)

A record of what we decided while exploring the Telugu-language AI voice product, so it carries forward even if we pivot.

## The idea
A Telugu-language AI voice platform. **v1 = "type in English → get a Telugu voiceover clip"** for Telugu content creators (no Telugu keyboard, no recording, no app store). Origin: founder's mom speaks Telugu; creators are the first monetizable audience; the same engine later powers a "helper for mom" app (reads US mail / medical letters aloud in Telugu).

## Voice engine — Sarvam AI (decided)
- **Sarvam Bulbul v3** for both translation (English→Telugu) and text-to-speech.
- **Commercial use allowed, no restrictions.** 35+ natural Indian voices incl. Telugu. ~₹15–30 per 10K characters. ₹1,000 free credits, no card.
- **Data in India, no training on user inputs, consent-based voice cloning** built in (clean on DPDP / data-trust).
- Endpoints: `POST https://api.sarvam.ai/text-to-speech` and `/translate`, header `api-subscription-key`, `target_language_code: "te-IN"`.
- **Validated:** founder confirmed the Telugu voice sounds natural. (Biggest risk cleared.)

## Key product decisions
- **Use Sarvam's stock voices as-is.** Do NOT bolt on free tools (FFmpeg pitch/formant, RVC voice-conversion) to "make voices different" — they degrade the natural quality, add GPU/cost/abuse load, and raise license + impersonation risk. Verdict from two agent panels: no.
- **Differentiation is NOT voice novelty.** It's Telugu correctness (mixed English-Telugu, names, numbers, pacing) + creator workflow (fast re-render, easy export/share, English input).
- **Why people pay** = finishing their content effortlessly + capacity (no watermark, longer clips, more minutes) — not new voices. Most exciting paid hook later = **clone-your-own-voice** (via Sarvam's consent cloning).
- **Freshness without complexity:** mood presets (Upbeat reel / Calm story / Urgent ad / News read) mapped to Sarvam emotion+pace, a speed slider, a "try again" re-render, shareable output.

## Kimi (Moonshot) — decided role
- Kimi K2.6 is a writing/UI builder, **not** a voice engine. Use it as a **build tool** (scaffold app/brand/site), not inside the product for v1. Telugu-writing quality unproven; China-hosting is a data-trust concern (esp. for the sensitive mom-helper). Don't ship its output in v1.

## Architecture & plan
- **One Cloudflare Worker** hosts the app, holds the Sarvam key as a secret, and proxies translate + TTS (same pattern as the WC2026 app). Vanilla HTML/JS front end.
- **Decision: validate free first.** Phase 1 = working free app (watermark + 30-sec cap + spend guard). Phase 2 = login + Stripe + Pro tier. Phase 3 = clone-your-own-voice, more apps on a shared "minutes wallet."
- **Phase 1 is built** in `telugu-voice/` (runs in demo mode with no key; add `SARVAM_KEY` to go live). Build breakdown in `telugu-voice-build-checklist.md`; full plan in `telugu-voice-plan.md`.

## Open / to verify before launch
Exact Bulbul v3 speaker names; the translate request shape (maybe needs a `model` field); that translated Telugu reads naturally; free-tier limits; app name; domain.
