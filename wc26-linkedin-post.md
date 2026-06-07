# LinkedIn post

I'm a TPM, not a full-time engineer. This week I directed a team of AI agents to build and *actually ship* a live app — a World Cup 2026 companion, real data, on a real URL I can text to anyone.

The app is fun. The lessons are the point:

→ The code was the short part. The work was the decisions — what to build, in what order, with what tradeoffs, and what "done" means. That's program management, and AI doesn't automate it. It amplifies it. A sharp spec made the agents fast; a vague one made them confidently build the wrong thing.

→ I hit the wall every builder hits. A "static" web app can't safely use a real, keyed API — the key can't live in the browser, and the browser gets blocked (CORS). The fix is the oldest trick in real software: a small backend that holds the key, proxies the call, and hosts the app. One Cloudflare Worker, no CORS, no exposed key, deployed in under a minute. That's the reusable shape for *any* app that needs live data.

→ The scarce skill wasn't coding. It was knowing when NOT to do it myself — routing the corrected problem back to the right agent, holding the quality bar, and out-ideating the agents on what actually matters (they pattern-match "fan app → confetti"; I knew it was dead without a reason to come back, so I pushed for streaks, a bracket, matchday alerts).

The agents are phenomenal labor. The taste, the "not good enough yet," the sense of what a user actually wants — that stayed human. That's the job.

In the agentic era, the gap between PMs who can direct these tools and those who can't is about to get very wide. If you're on the sidelines: pick something small, assemble your agents, and ship it. The hard part was never the typing.

🔗 [link to the app]

#ProductManagement #TechnicalProgramManagement #AI #AIagents #BuildInPublic #ShipIt
