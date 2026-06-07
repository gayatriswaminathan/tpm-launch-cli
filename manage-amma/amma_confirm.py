#!/usr/bin/env python3
"""
Manage Amma - Telugu appointment confirmation generator (the ONE real piece of the v1 test).

What this does, in plain terms:
  You type in an appointment (doctor, date, time, what to bring).
  This turns it into a warm, natural-sounding Telugu voice message you can send Amma.

Two modes:
  - DRY RUN (no key needed): prints the message it WOULD speak, so you can read it.
  - LIVE (set SARVAM_API_KEY): calls Sarvam to produce a real audio file you can play & send.

Everything else in the test is done by hand (you book the appointment by phone).
This is the only software.

Run:
  python3 amma_confirm.py                 # dry run, uses the sample appointment below
  SARVAM_API_KEY=xxxx python3 amma_confirm.py   # live, writes amma_confirmation.wav
"""

import os
import json
import base64
import urllib.request

# ---------------------------------------------------------------------------
# 1) THE APPOINTMENT  --  this is the only thing you change per booking.
#    (In the real test you'd type these in; here's a sample so it runs instantly.)
# ---------------------------------------------------------------------------
APPOINTMENT = {
    "doctor": "Dr. Rao",            # proper name - kept as-is, Sarvam transliterates
    "specialty": "eye doctor",
    "day_words": "Tuesday, June tenth",   # ALWAYS spell dates in words (not 6/10)
    "time_words": "ten in the morning",   # ALWAYS spell times in words (not 10:00 AM)
    "place": "the City Eye Clinic",
    "bring": "your blue insurance card",
}

# ---------------------------------------------------------------------------
# 2) BUILD THE ENGLISH SCRIPT
#    We author in English, then let Sarvam translate -> Telugu. The warm
#    opener/closer ("Amma" / "we are here with you") carry the right family tone.
#    NOTE: times & dates are pre-spelled in WORDS on purpose - the #1 fix the
#    AI-engineer flagged, so the voice never says "ten colon zero zero".
# ---------------------------------------------------------------------------
def build_english_script(appt: dict) -> str:
    return (
        f"Amma, this is a reminder about your appointment. "
        f"You are seeing {appt['doctor']}, the {appt['specialty']}, "
        f"on {appt['day_words']}, at {appt['time_words']}. "
        f"The clinic is {appt['place']}. "
        f"Please remember to bring {appt['bring']}. "
        f"Take care, Amma. We are here with you."
    )

# A hand-written Telugu PREVIEW so you can see the shape of the message in dry run.
# (In live mode, Sarvam produces the real, model-quality Telugu - this is just a sketch.)
TELUGU_PREVIEW = (
    "అమ్మా, మీ అపాయింట్‌మెంట్ గురించి గుర్తు చేస్తున్నాను. "
    "మీరు మంగళవారం, జూన్ పదవ తేదీన, ఉదయం పది గంటలకు "
    "డాక్టర్ రావు గారిని — కంటి డాక్టర్‌ని — కలవాలి. "
    "క్లినిక్ సిటీ ఐ క్లినిక్‌లో ఉంది. "
    "మీ నీలం రంగు ఇన్సూరెన్స్ కార్డు తీసుకురావడం మర్చిపోకండి. "
    "జాగ్రత్త అమ్మా. మేము మీతోనే ఉన్నాం."
)

# ---------------------------------------------------------------------------
# 3) SARVAM CALLS (only run in LIVE mode)
# ---------------------------------------------------------------------------
SARVAM_TRANSLATE = "https://api.sarvam.ai/translate"
SARVAM_TTS = "https://api.sarvam.ai/text-to-speech"


def _post(url: str, payload: dict, api_key: str) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("api-subscription-key", api_key)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def translate_to_telugu(english_text: str, api_key: str) -> str:
    out = _post(
        SARVAM_TRANSLATE,
        {
            "input": english_text,
            "source_language_code": "en-IN",
            "target_language_code": "te-IN",
            "speaker_gender": "Female",
            "model": "mayura:v1",
        },
        api_key,
    )
    return out.get("translated_text", "")


def telugu_to_speech(telugu_text: str, api_key: str, out_path: str = "amma_confirmation.wav") -> str:
    out = _post(
        SARVAM_TTS,
        {
            "inputs": [telugu_text],
            "target_language_code": "te-IN",
            "speaker": "anushka",     # warm female voice; swap to taste
            "model": "bulbul:v2",
            "pace": 0.85,             # slower = easier for an elder to follow
            "enable_preprocessing": True,
        },
        api_key,
    )
    audio_b64 = out["audios"][0]
    with open(out_path, "wb") as f:
        f.write(base64.b64decode(audio_b64))
    return out_path


# ---------------------------------------------------------------------------
# 4) MAIN
# ---------------------------------------------------------------------------
def main():
    english = build_english_script(APPOINTMENT)
    api_key = os.environ.get("SARVAM_API_KEY")

    print("=" * 64)
    print("MANAGE AMMA  ·  appointment confirmation")
    print("=" * 64)
    print("\nEnglish script (what we'll translate):\n  " + english)

    if not api_key:
        print("\n[DRY RUN] No SARVAM_API_KEY set, so no audio was made.")
        print("Here's roughly what Amma would HEAR, in Telugu:\n")
        print("  " + TELUGU_PREVIEW.replace(". ", ".\n  "))
        print("\nTo make the real voice file: set SARVAM_API_KEY and run again.")
        print("=" * 64)
        return

    print("\n[LIVE] Translating to Telugu via Sarvam...")
    telugu = translate_to_telugu(english, api_key)
    print("  Telugu: " + telugu)

    print("\n[LIVE] Generating the voice note...")
    path = telugu_to_speech(telugu, api_key)
    print(f"  Done -> {path}  (play it, then send to Amma on WhatsApp)")
    print("=" * 64)


if __name__ == "__main__":
    main()
