# Telugu Voice

Type in English, get a Telugu voiceover clip. A simple web app for Telugu content creators — no Telugu keyboard, no recording, no app store. One Cloudflare Worker hosts the app and safely proxies the AI calls.

**What it does:** English (or Telugu) text → translated to Telugu → spoken in a natural Telugu voice (Sarvam Bulbul v3) → play, download, share. Pick a mood, a voice, and a speed.

---

## Try it in 2 minutes (demo mode, no key)

```bash
cd telugu-voice
npx wrangler dev
```

Open the local URL. With no key set, it runs in **demo mode** — the button plays a real Telugu sample so you can click through the whole flow. (It won't yet speak *your* text — that needs the key below.)

## Go live for real

```bash
# 1. Get a free Sarvam key (₹1,000 free credits, no card): https://dashboard.sarvam.ai
# 2. From this folder:
npx wrangler login
npx wrangler secret put SARVAM_KEY      # paste your Sarvam key
npx wrangler deploy                     # prints your live URL
```

Open the URL and type in English — it generates real Telugu speech.

---

## How it works

```
Browser ── POST /api/generate ──▶ Cloudflare Worker ──┬─▶ Sarvam /translate   (English → Telugu)
   ▲                                                  └─▶ Sarvam /text-to-speech (Telugu → audio)
   └────────────── audio (data URL) ──────────────────┘   key stays in the Worker secret store
```

- The browser only ever calls **its own** `/api` — no key in the browser, no CORS.
- The Worker holds `SARVAM_KEY` as an encrypted secret and makes the two calls.
- If the text is already Telugu, translation is skipped.

## Free-tier guardrails (cost protection)

- **Character cap** (`FREE_CHAR_CAP`, ~30-sec clips) enforced server-side, so one request can never run up a big bill.
- **Spoken watermark** — free clips end with a short Telugu brand tag; Pro removes it.
- **Set a hard spend cap on the Sarvam dashboard** as a backstop.

## What's deliberately NOT here yet (Phase 2)

Login, a minutes wallet, Stripe payments, and the Pro tier (no watermark, longer clips, more minutes). And later: clone-your-own-voice (via Sarvam's consent-based cloning). Build these only after creators confirm they want the free version. See `../telugu-voice-build-checklist.md`.

## To verify before launch

- Confirm the available **Bulbul v3 speaker names** in the Sarvam dashboard (`SPEAKERS` in `src/index.js` uses `shubh` / `shreya`).
- Confirm the **translation** request shape (Sarvam may want a `model` field) and that translated Telugu reads naturally.
- Test that mood/speed settings sound right.

## Tech
Vanilla HTML/CSS/JS · Cloudflare Workers (host + proxy + secret) · Sarvam AI (translation + Bulbul v3 TTS).
