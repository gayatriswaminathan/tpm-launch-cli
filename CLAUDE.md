# Project context — Technical Project Manager

This file is loaded as context for work in this project. It captures the source material and the working approach.

## Source

This project is built around a podcast episode with **Gabor Mayer**, a Product Manager at Google and "AI Product Builder," on using a team of specialized AI agents to build and ship real apps. His public resources: GitHub **github.com/gabormayer** (repo `pm`, CC BY-NC 4.0) and a Maven course, "Go from PM to AI builder with Claude Code."

## The core idea

Gabor uses Claude Code as a **startup operating system**, not just a PM assistant — ~21 agents replicating a full software-engineering org (system analyst, CTO, designers, coders, performance, legal/privacy, test, UX flow, code-maintainability). He goes from **idea → prompt → code → product**, shipping an app to TestFlight in a few hours.

Key beliefs:
- **Specification is the investment.** A good, well-decomposed spec prevents "spaghetti code" (his framing: vibe coding is "the rebranding of unmaintainable low-quality source code"). Coding is the short part once the backbone is right.
- **Replicate real team roles.** Each agent has a distinct perspective (maintainability, privacy, performance, brand). Too much context in one agent → compression → lost detail → AI-slop output.
- **Talk, don't type.** He uses voice dictation to give deep, rich context to the system analyst.
- **Ask one question at a time.** Tell the analyst not to start writing until it fully understands; ask clarifying questions linearly so the user isn't overwhelmed.
- **Document as you go** (Confluence for docs, Jira for tickets) so the build is replicable and maintainable.
- **The PM gap.** In two years the gap between PMs who build AI products and those who don't will be huge. Build something shippable — even a portfolio app — to prove you can.

## His workflow (idea → TestFlight)
1. **Ideate** in the Claude app acting as a system analyst (voice mode).
2. **Spec:** system analyst asks clarifying questions, then writes documentation to Confluence.
3. **Design brief:** Figma Make creates a brand/style guide (typography, colors, CTAs, states) from inspiration screenshots ("use as inspiration, do not copy").
4. **Screens:** Claude Code drives Figma (via MCP) to build a small number of high-quality screens from the style guide; UX-flow agent wires the clickable prototype.
5. **Tickets:** system analyst + the whole agent team create Jira epics/stories; front-end tickets must have a screenshot or Figma link attached (or you get the generic black-and-purple "AI app").
6. **Build:** the `/build-pipeline` multi-phase pipeline runs review → build → quality gates (generic + mobile-specific versions).
7. **Ship:** build runs in the iOS simulator, then uploads to TestFlight.

## Stack
Flutter (front end) · Firebase + Vertex AI (backend, vector embeddings/RAG) · Jira + Confluence (Atlassian MCP) · Figma Make + Figma (MCP) · Chrome DevTools MCP · TestFlight (iOS). Secrets live ONLY in Firebase Secret Manager — never in source or the front end.

## The example app (RuleAsk)
An iOS-only AI chat app that answers ice-hockey-rules questions for fans/players/refs. Knowledge bases: official IIHF rule book (primary) + situation book (secondary), with web search as fallback; flags outdated online sources. No login/account; all user data stored on-device, processed server-side only. 20,000-word-per-user rolling limit, then a 24h cooldown. iOS 16+.

## The agent team
The full reusable agent set lives in `agent-team/` (23 specialized subagents + the built-in general-purpose agent, plus the `build-pipeline` command in generic and mobile flavors). All agents are named for their role and are stack-agnostic. See `agent-team/AGENT-TEAM-REFERENCE.md`.

## Working approach for this project
When acting as the **system analyst** here: ask clarifying questions one at a time, don't start writing the spec until the build is fully understood, and structure output as epics → stories with explicit dependencies.
