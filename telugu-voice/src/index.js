// Telugu Voice — Cloudflare Worker
// Serves the static app AND proxies the two AI calls so the Sarvam key never
// reaches the browser. Same "one backend holds the key" pattern as the WC2026 app.
//
// Flow for POST /api/generate { text, mood, voice, speed }:
//   1. If the text isn't already Telugu, translate English -> Telugu (Sarvam /translate)
//   2. Map mood + speed to voice controls, pick the speaker
//   3. Synthesize Telugu speech (Sarvam /text-to-speech) -> base64 wav
//   4. Return a data: URL the browser can play and download
//
// Secrets: set SARVAM_KEY with `npx wrangler secret put SARVAM_KEY`.
// With NO key set, the Worker runs in DEMO mode and returns a sample Telugu clip
// so the whole flow is clickable before you wire up billing on the Sarvam side.

const SARVAM_TTS = "https://api.sarvam.ai/text-to-speech";
const SARVAM_TRANSLATE = "https://api.sarvam.ai/translate";

// Free-tier guardrails (the cheap, server-side cost controls).
const FREE_CHAR_CAP = 300;                 // ~30 seconds of speech
const FREE_WATERMARK = " ... టెలుగు వాయిస్."; // spoken brand tag appended on free tier

// bulbul:v3 speakers — verify the exact available names in the Sarvam dashboard.
const SPEAKERS = { man: "shubh", woman: "shreya" };

// Mood -> base voice controls. Speed slider (0/1/2) scales the pace.
const MOODS = {
  reel:  { pace: 1.10, pitch: 0.00, loudness: 1.20 },
  story: { pace: 0.90, pitch: 0.00, loudness: 1.00 },
  ad:    { pace: 1.15, pitch: 0.05, loudness: 1.30 },
  news:  { pace: 1.00, pitch: 0.00, loudness: 1.10 },
};
const SPEED_MULT = { 0: 0.85, 1: 1.0, 2: 1.15 };

// Public Sarvam sample clips used only in demo mode (no key configured).
const DEMO_CLIPS = {
  man:   "https://assets.sarvam.ai/Pages/tts/languages/telugu/codeswitch-finance-emi-ratan.mp3",
  woman: "https://assets.sarvam.ai/Pages/tts/languages/telugu/expressive-cab-rant-neha.mp3",
};

const hasTelugu = (s) => /[ఀ-౿]/.test(s);
const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { "Content-Type": "application/json" } });

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (url.pathname === "/api/generate" && request.method === "POST") {
      return handleGenerate(request, env);
    }
    if (url.pathname.startsWith("/api/")) {
      return json({ error: "Not found" }, 404);
    }
    // Everything else is the static app.
    return env.ASSETS.fetch(request);
  },
};

async function handleGenerate(request, env) {
  let body;
  try { body = await request.json(); } catch { return json({ error: "Bad request" }, 400); }

  let text = String(body.text || "").trim();
  if (!text) return json({ error: "Please type something first." }, 400);

  const mood = MOODS[body.mood] ? body.mood : "reel";
  const voice = SPEAKERS[body.voice] ? body.voice : "man";
  const speedMult = SPEED_MULT[body.speed] ?? 1.0;

  // Free-tier cap: keep clips short so a single request can never cost much.
  if (text.length > FREE_CHAR_CAP) text = text.slice(0, FREE_CHAR_CAP);

  const key = env.SARVAM_KEY;

  // DEMO MODE — no key yet. Return a real Telugu sample so the flow is clickable.
  if (!key) {
    return json({ demo: true, telugu: "(demo sample)", audioUrl: DEMO_CLIPS[voice] });
  }

  try {
    // 1. Translate to Telugu unless the user already typed Telugu.
    let telugu = text;
    if (!hasTelugu(text)) {
      const tr = await fetch(SARVAM_TRANSLATE, {
        method: "POST",
        headers: { "api-subscription-key": key, "Content-Type": "application/json" },
        body: JSON.stringify({
          input: text,
          source_language_code: "en-IN",
          target_language_code: "te-IN",
        }),
      });
      if (!tr.ok) throw new Error("Translation failed (" + tr.status + ")");
      const td = await tr.json();
      telugu = td.translated_text || text;
    }

    // Free-tier spoken watermark.
    const spoken = telugu + FREE_WATERMARK;

    // 2. Synthesize speech.
    const m = MOODS[mood];
    const ttsRes = await fetch(SARVAM_TTS, {
      method: "POST",
      headers: { "api-subscription-key": key, "Content-Type": "application/json" },
      body: JSON.stringify({
        inputs: [spoken],
        target_language_code: "te-IN",
        speaker: SPEAKERS[voice],
        model: "bulbul:v3",
        pitch: m.pitch,
        pace: +(m.pace * speedMult).toFixed(2),
        loudness: m.loudness,
        speech_sample_rate: 22050,
      }),
    });
    if (!ttsRes.ok) throw new Error("Voice generation failed (" + ttsRes.status + ")");
    const tts = await ttsRes.json();
    const b64 = (tts.audios && tts.audios[0]) || null;
    if (!b64) throw new Error("No audio returned");

    return json({ telugu, audioUrl: "data:audio/wav;base64," + b64 });
  } catch (err) {
    return json({ error: err.message || "Something went wrong" }, 502);
  }
}
