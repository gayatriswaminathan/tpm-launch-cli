# TPM Agent Team

**A software org in a folder.** 23 specialized Claude Code subagents — a system analyst, a CTO advisor, designers, builders, and reviewers — plus a multi-phase build pipeline that orchestrates them. Built for a PM/TPM who directs AI to ship real software: *you hold the spec and the quality bar; the agents do the execution.*

## What's inside

```
agents/      → 23 role-based subagents (drop into .claude/agents/)
commands/    → build-pipeline.md (generic) + build-pipeline-mobile.md (Flutter/Firebase)
AGENT-TEAM-REFERENCE.md → what each agent does + how they fit the workflow
```

### The team, by stage
- **Discovery & strategy** — user-researcher · ideation-strategist · system-analyst · product-spec-architect · cto-advisor · orchestrator
- **Design** — design-agent · product-designer · brand-identity-architect · motion-designer · accessibility-specialist
- **Engineering review** — code-maintainability-guardian · performance-engineer · api-architect · ux-flow-architect · platform-architect · security-engineer
- **Build** — ui-builder · logic-architect · api-architect · ai-engineer · (+ the built-in general-purpose agent for backend)
- **Quality, legal & launch** — test-architect · analytics-engineer · product-counsel · release-manager

## Install
1. In your project (or `~` for user-scope), create `.claude/agents/` and `.claude/commands/`.
2. Copy everything from `agents/` into `.claude/agents/`.
3. Copy a command from `commands/` into `.claude/commands/`.
4. Restart Claude Code. Invoke an agent via the Task tool (`subagent_type="system-analyst"`), or run the pipeline with `/build-pipeline`.

## The idea
Modeled on a real engineering org: each agent has one narrow lens, so quality doesn't leak away the way it does when a single agent tries to do everything. The PM orchestrates; the agents build. See `AGENT-TEAM-REFERENCE.md` for the full breakdown.

*Used to build and ship a live app end-to-end — see the `wc26-fifa` and `agentforge` repos.*
