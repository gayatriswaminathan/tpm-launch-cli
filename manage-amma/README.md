# Manage Amma — the one real tool for the first test

**The big idea:** let a Telugu-speaking parent book her own US doctor appointments by
voice, so her kids stop spending hours doing it. The first test fakes the booking (you
do it by hand) to learn one thing: *will she actually use it instead of calling you?*

**This folder is the only software in that test.** It turns appointment details into a
warm Telugu voice message you send her to confirm a booking.

## What happens in the test
1. Mom sends a Telugu voice note on WhatsApp to a dedicated number: *"I need the eye doctor next week."*
2. You hear it and book the appointment by phoning the clinic yourself. *(human, behind the curtain)*
3. You run this tool with the details → it makes a Telugu voice note → you send it back: *"Done — Dr. Rao, Tuesday at 10, bring your blue card."*

## Run it
```bash
# Just read what it would say (no account needed):
python3 amma_confirm.py

# Make the real voice file (needs a Sarvam key):
SARVAM_API_KEY=your_key_here python3 amma_confirm.py
# -> writes amma_confirmation.wav, which you play and send on WhatsApp
```

Edit the `APPOINTMENT` block at the top of `amma_confirm.py` for each booking.

## To go live you need two things
- **A Sarvam API key** — the Telugu voice service (₹1,000 free credits; ~₹0.20 per message).
- **A dedicated WhatsApp number** for Mom to message — *not* your personal one, so it
  feels like a real service rather than texting her daughter.

## Built-in quality fixes (so the voice never sounds robotic to an elder)
- Times and dates are written in **words** ("ten in the morning", not "10:00 AM").
- Doctor names are kept as proper names for Sarvam to transliterate ("Dr. Rao").
- Voice **pace is slowed** to 0.85 so it's easy to follow.
- Message is **scheduling-only** (no medical detail) — keeps it private and clean.
