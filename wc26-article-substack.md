# I directed a team of AI agents to ship a live app. The code was the easy part.

I'm a technical program manager. I don't write production software for a living — I run the programs that ship it. So when I set out to build and *actually deploy* a real app, I didn't open an IDE and start typing. I did the thing I do every day: I assembled a team and directed it. The only difference is that the team was a set of AI agents — a system analyst, designers, an AI engineer, builders — and I was the one holding the spec, making the calls, and refusing to accept "good enough."

The app is small and joyful: a World Cup 2026 companion. Live scores, your team, predictions, a bracket, the works. It's live on the open internet at a URL I can text to anyone. But the app isn't the point. What I learned about *building AI products by directing AI* is.

## The build was the short part. The decisions were the work.

Everyone fixates on "AI writes the code." Sure. The agents scaffolded screens, wired data, and implemented features faster than I could have specified them by hand. That part compressed to minutes.

The real work was everywhere the code *wasn't*: what are we actually building, in what order, with what tradeoffs, and what does "done" mean? That's program management, and it doesn't get automated away — it gets *amplified*. A sharp spec up front saved hours of agents confidently building the wrong thing. A vague one produced beautiful, useless output. The lesson every PM already knows turns out to be the whole game: **invest in the specification, and the building goes fast.**

## Then I hit the wall every builder hits.

My app needed live football data. I wired it to a real API and… nothing. `Failed to fetch`. The browser blocked it.

Here's the thing no demo tells you: a "just a static web page" app *cannot* safely use a real, keyed API. Two reasons. First, the API key can't live in the browser — anyone can read it. Second, most APIs won't even let a browser call them directly (CORS). So the cheerful "it works in five minutes" path is also the *insecure, doesn't-actually-work* path.

The fix is the oldest trick in real software: **put a small backend in front.** A tiny server that holds the key out of sight, calls the API, and hands clean data back to your app. I'd been building static files; the moment real data entered, that pattern dead-ended. So I rebuilt it the right way — one Cloudflare Worker that hosts the app, holds the key as an encrypted secret, proxies the API, and caches the results. The app talks only to *its own* backend, so there's no CORS and no exposed key. One account, no credit card, deployed in under a minute.

That's not a football-app insight. It's the durable shape for *any* app that touches live data: **one backend that holds the keys, proxies the call, and hosts the front end.** I'll never start with a naked static file again.

## Directing agents is a management skill, not a coding one.

The most useful muscle wasn't technical. It was knowing when to *not* do it myself.

Every time something broke, my instinct was to jump in and patch it. Wrong move. The right move was to hand the *corrected* problem back to the team — "the browser-direct approach failed, here's the error, validate the fix and spec the upgrade" — and let the AI engineer come back with a better answer than I'd have improvised. When the visual design came out flat, I didn't argue with pixels in my head; I gave the design agents a concrete reference and had them rebuild to it.

And here's the part that surprised me: **I consistently out-ideated the agents on what mattered.** Not on syntax — on judgment. They pattern-match "fan app → confetti and a countdown." I knew the app was dead without a reason to come back, so I pushed for streaks, a bracket, matchday alerts, shareable cards. The agents are phenomenal labor. The taste, the "this isn't good enough yet," the sense of what a real user actually wants — that stayed human. That's the job.

## What it actually felt like

It felt like running a high-velocity program with a team that never sleeps and never argues, but also never pushes back on a bad idea — so *I* had to be the one who pushed back. Spec it. Route it to the right specialist. Review the output like it's a PR from someone I respect. Reject the flat design. Ask for the retention loop. Ship.

The result is a real, live, polished thing I can hand to a friend. But the takeaway I'm keeping is bigger than the app: **in the agentic era, the scarce skill isn't writing the code. It's deciding what to build, sequencing it, holding the quality bar, and orchestrating the team that builds it.** That's been the technical program manager's job all along. The tools just got a lot faster — and the gap between the people who can direct them and the people who can't is about to get very wide.

*If you're a PM sitting on the sidelines of the AI wave: pick something small, assemble your agents, and go ship it. The hard part was never the typing.*
