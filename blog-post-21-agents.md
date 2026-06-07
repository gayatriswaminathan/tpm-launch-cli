# I Hired 21 AI Agents and Shipped an App to TestFlight in an Afternoon

Most people who try "vibe coding" do the same thing. They open an AI tool, type one prompt — "build me an app that does X" — and wait for magic. Half an hour later they're staring at something that half-works, can't be extended, and falls apart the moment they ask for a change.

Gabor Mayer, a product manager at Google, thinks that's the wrong mental model entirely. "It's the equivalent of wanting to build a house," he says, "and going to one guy and telling him: build me a three-bedroom house. Half a year later you come back, and surprise — the house is not how you like it." The fix isn't a better prompt. It's a better team.

So he built one. Not of people — of agents. Twenty-one of them, running inside Claude Code, organized exactly like a real software company: a system analyst, a CTO, designers, front-end and back-end engineers, a performance specialist, a privacy council, a test architect, even a "spaghetti code" guardian whose only job is to stop the codebase from rotting. Over five months of staying up until 4 a.m., Gabor turned this setup into a repeatable machine for going from an idea to a real app in the App Store in a couple of hours.

I sat down with him to watch it work, start to finish. Here's what I learned.

## The most important agent isn't the one that writes code

When I asked Gabor which agent mattered most, I expected him to name a coding agent. He named the **system analyst**.

The system analyst is the agent that takes everything fuzzy in your head and turns it into something a development team — human or AI — can actually build from. It breaks requirements into epics and stories, sizes each one to a day or three of work, maps the dependencies between them, and flags anything ambiguous before a single line of code exists.

Watch how he starts a project and you'll see why. He doesn't open Claude Code. He opens the Claude app on his phone, puts it in voice mode, and talks — sometimes while walking his dog. "Act like a good system analyst," he tells it. "Your goal is to help me create comprehensive documentation for an app we'll build. Don't write anything yet. Ask me clarifying questions until you have a complete understanding — but ask them one at a time, because I get overwhelmed if you ask twenty-five at once."

Two instructions in that prompt do enormous work. *Don't start writing yet* fights the model's urge to leap straight to output. *One question at a time* keeps the conversation linear and human. The result is a back-and-forth that feels like a real intake interview, and at the end of it, the analyst writes the entire specification into Confluence — product overview, target audience, technical architecture, the AI agent's retrieval logic, all of it.

## Specification is the investment. Code is the cheap part.

The thread running through everything Gabor does is this: **if you build a good specification and break it down properly, you get a much better product.** Garbage spec, garbage product. He repeats it like a mantra, and by the end of the session it's obvious he's right.

Because here's the surprise. When the spec was done, the design was done, and the tickets were written, the actual coding took just a handful of prompts. "The coding was the short part," I said to him as a working build appeared in the iOS simulator. He nodded. "The definition is really the investment. Once that's done, the coding goes quite fast. And that's what holds back most product managers — they don't know where to start. But once you set it up, it gets quick."

This reframes the whole "AI writes code" conversation. The bottleneck was never typing speed. It was clarity. Agents are fast at producing code and slow to argue with about intent — so you move all the thinking to the front, where it's cheap to change your mind.

## The spaghetti guardian, and other agents that exist to say no

A Reddit comment stuck with Gabor: *vibe coding is just the rebranding of unmaintainable, low-quality source code.* It hit home, because he has an engineering background but hasn't written production code in fifteen years — exactly the kind of person who can't eyeball a codebase and see the rot setting in.

So he built an agent to do it for him. The **code-maintainability guardian** — he calls it the spaghetti agent — watches for circular references, bad naming, missing comments, functions that grow too long, files that grow too big. The first time he ran it on a codebase, it caught real problems.

It's not alone. Several of his agents exist specifically to push back. A **product counsel** agent does first-pass legal and privacy review — GDPR, CCPA, App Store guidelines, whether any user data is leaving the device when it shouldn't. A **CTO advisor** validates architecture and acts as the final tiebreaker when two review agents disagree. A **test architect** enforces a hard rule that a verification checklist is never a substitute for actual passing tests.

This is the deeper insight of the whole approach. A single agent given the entire project tends to compress context and lose detail — Gabor showed me where his design came out a little flat because he'd handed one agent too much at once, and a whole slice of the color palette simply never got used. Giving each concern its own agent, with its own narrow lens, is how you keep quality from quietly leaking away.

## From idea to TestFlight, in one sitting

The full pipeline is genuinely something to watch:

1. **Ideate** by voice with the system analyst.
2. **Spec** written to Confluence after a round of one-at-a-time clarifying questions.
3. **Design brief** generated in Figma Make — a full style guide of typography, colors, buttons, and states, built from a couple of inspiration screenshots ("use as inspiration, do not copy").
4. **Screens** built when Claude Code drives Figma directly through an MCP connection, then wired into a clickable prototype by a UX-flow agent.
5. **Tickets** created in Jira by the system analyst and the whole agent team — every front-end ticket carrying a screenshot or Figma link, so the build agents reproduce the real design instead of defaulting to the generic black-and-purple "AI app" look.
6. **Build** run through a seven-phase sprint pipeline: spec validation, ten parallel review agents, parallel build agents with strictly separated file ownership, then hard quality gates for tests, code review, and security.
7. **Ship** — the app runs in the simulator, then uploads to TestFlight.

The app he built live was *RuleAsk*: an AI chat app that answers ice-hockey-rules questions, grounded in the official IIHF rule book and situation book, with a voice modeled on a referee of twenty years — which Gabor happens to be. By the end of the session it was processing real questions, citing the exact rule, and offering to open the source PDF.

## Why a PM should care

Gabor's not subtle about the stakes. "The gap between you and the other PM in two years," he told me, "is going to be huge." His reasoning is straightforward: most PMs won't get to build AI products in their day jobs, because AI initiatives don't trickle down to every team that fast. Those PMs are left trying to make themselves marginally more productive with a chatbot — which won't cut it. The ones who build, even outside of work, even just a portfolio app, will pull away.

And building teaches you something a course never will. "If you understand how today's agents behave — their limitations, their ups and downs — it's much easier to understand how your own product should serve users," he said. When he decided to use Atlassian partly because it had an MCP server he could plug into, that was a product decision of exactly the kind PMs will increasingly have to make. You can only develop that instinct by doing it.

You don't need to know how to code. You need a willingness to understand how software works, and the patience to invest in the specification before you reach for the build button. Get those two things right, and a team of agents will handle the rest.

---

*Built on Gabor Mayer's published agent set (github.com/gabormayer/pm, CC BY-NC 4.0). Gabor is a PM at Google and teaches a Maven course, "Go from PM to AI builder with Claude Code."*
