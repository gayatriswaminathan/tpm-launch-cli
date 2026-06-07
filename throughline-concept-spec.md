# ChatTPM — Concept & Spec Brief
### The AI copilot that runs the program with you

*Co-authored by the TPM agent team: ideation-strategist, system-analyst, cto-advisor, analytics-engineer. Synthesized June 2026.*

---

## 0. TL;DR

**ChatTPM is an AI copilot for Technical Program Managers** — the tool that drafts your status, keeps your risk log honest, and tells you when a program is quietly going off track.

The defining design choice: most AI writing tools are **artifact-first and stateless** — every output starts from a blank prompt and is forgotten. But a TPM's job isn't producing one artifact; it's keeping *a living system of programs on track over time*. So ChatTPM is **state-first and longitudinal**: it remembers your programs week over week and reasons over the deltas ("3 risks aged past their mitigation date; this dependency slipped and now threatens the launch gate"). That memory is the product.

> **One-liner:** *The AI chief of staff for your programs — it runs your operating cadence, keeps your RAID log and status rollups honest, and flags risk before it slips.*

It operates at **two altitudes**: **PROGRAM** (scope, plan, RAID, stakeholders/comms, OKR progress, weekly/monthly/quarterly status, launch readiness) and **PORTFOLIO** (OKRs + progress, portfolio health, cross-program rollups) — where portfolio health is the *automatic up-altitude view* of the same program state, not a separate product.

It is powered by the already-authored **`tpm-playbook.md`** as its expertise layer, and it ships with a **visible eval harness** — which is exactly the craft edge (a stateful, data-connected, *evaluated* app) and the Anthropic-TPM portfolio signal worth proving.

---

## 1. Positioning & the wedge

**Lead with the weekly cross-program Status Rollup** — the "Monday-morning status." Not OKRs, not launch readiness. Why:

- **Highest frequency.** Status is written every week across 3–8 programs and re-rolled for leadership. OKR check-ins are quarterly; launch readiness is episodic. Status is the metronome.
- **Highest pain + highest visibility.** Assembling status is the most-repeated, most-hated TPM chore (chasing updates, reconciling altitudes, reformatting for eng vs. exec) *and* the artifact leadership actually sees — so quality is career-visible. Perfect for a portfolio piece.
- **It's the data spine.** A good rollup already references scope, RAID, OKR progress, and launch gates. Nail status and you've defined the schema everything else hangs off; the other features become *views into the same state*, not new products.

**The sequence:** Status rollup (spine + weekly hook) → RAID log (what status keeps surfacing) → OKR progress (the quarterly altitude rollups feed) → Launch-readiness gates (episodic, highest-stakes, the showcase). **Portfolio health falls out of the data** once multiple programs exist — don't build it as a standalone feature.

This is how ChatTPM serves "portfolio AND program" without choosing: you *enter* at program-level weekly status, and portfolio health is the automatic up-altitude view of the same state. **One spine, two altitudes.**

### Name — decided: **ChatTPM**

Chosen because it says exactly what it is on sight — a conversational AI assistant for TPMs — with zero explanation needed. No competing product exists by this name. Domain: **chattpm.app** (the .com/.ai are held by a parker; .app is clean, at-cost on Cloudflare, and HTTPS-only — well suited to a web app).

| Candidate | Verdict |
|---|---|
| **ChatTPM** ✅ | **Decided.** Self-explanatory — "AI chat assistant for TPMs"; clean in the PM-software space. |
| Throughline | Strong runner-up — evocative + literal (the spine from intent to launch). Namesake is a consulting firm (throughline.com taken). Keep as a rename option. |
| Keel | The structural spine of a ship; short, calm, likely available. Needs a tagline to land. |
| Watermark | Plays on the "watermelon-green status" coaching insight. Memorable but inside-baseball. |
| Cadence / OnTrack | Dropped — both crowded with existing PM products. |

---

## 2. Who it's for

| Role | Altitude | Relationship to product |
|---|---|---|
| TPM / Sr TPM | Program | Primary daily user; owns RAID, status, plan, launch gates |
| Program Lead | Program (multi-team) | Heavy user; cross-team dependency + critical-path focus |
| Director of TPM / Head of PM | Portfolio | **Buyer** + power user; OKR rollups, portfolio health, predictability |
| PMO / Chief of Staff | Portfolio | **Buyer**; standardization, governance, decision discipline |
| Eng Lead / PM partner | Program (read-mostly) | Consumes status + RAID; light edits via integrations |

**Jobs to be done:**
1. *When a date slips or a risk emerges, show me the downstream impact and update every dependent artifact* — so I don't ship a stale plan.
2. *When it's Monday, draft my status that rolls up at three altitudes from a single source of truth* — so I stop spending 3 hours re-keying.
3. *When I approach a launch, hold me to a real go/no-go gate (incl. an eval gate for AI features)* — so "ready" is defined, not argued.
4. *When my Director asks "how's the portfolio against OKRs?", give a trustworthy rollup with trends* — so I answer in minutes.
5. *When I make a non-trivial call, capture it durably with rationale and a reopen trigger* — so it isn't relitigated in three months.

---

## 3. How it works — the core loop

```
  messy input            generate / update             review & coach            push to record
  (notes, voice,   ─►   stateful artifact      ─►   Director-of-TPM scores  ─►   Jira / Confluence
  Jira state,            (typed JSON +               it vs. the playbook,        / Slack — TPM-gated,
  "vendor slipped")      markdown, cited)            flags gaps + a score        score travels with it
                              │                                                         
                              ▼   every change writes an immutable VERSION
                    ┌─────────────────────────────────────────────┐
                    │  Persistent state: Portfolio → Programs →     │
                    │  Artifacts → Versions, OKRs, RAID, decisions  │
                    │  → enables rollups, trends, "what changed"    │
                    └─────────────────────────────────────────────┘
```

Because everything **persists and is versioned**, ChatTPM can answer "what changed since last week," compute portfolio rollups, and show quality and predictability *trends* — the statefulness that separates it from one-shot generation.

---

## 4. The artifact catalog

The concrete things ChatTPM generates and keeps current, each grounded in a specific `tpm-playbook.md` section that supplies its structure and rules.

### Program altitude

| Artifact | What it maintains | Playbook § |
|---|---|---|
| Intake triage queue | Single front door; Accept/Clarify/Defer/Decline w/ logged reason; RICE **or** WSJF score | §3 |
| Program plan (epics→stories) | INVEST decomposition; epic owner; testable acceptance criteria | §4 |
| Dependency / critical-path map | Directed, classified links (internal/cross-team/external/technical); computed critical + near-critical path | §4 |
| **RAID log** | Risks/Assumptions/Issues/Dependencies; required fields; severity→review-cadence; dated next action | §5 |
| **Weekly status rollup** | RAG + headline + confidence + trend; next milestone; risks/deps/decisions-needed | §5 |
| Launch go/no-go gate | 8 dimensions Met/Not-Met/Waived-with-a-name; AI eval gate as blocker | §6 |
| Stakeholder comms (3 altitudes) | Same facts → exec 5-line / eng detailed / partner targeted / customer plain-language | §7 |
| Decision log entry | The call, exactly one Accountable, options, rationale, reopen trigger | §8 |
| RACI per decision area | Exactly one Accountable; R/C/I assigned | §8 |
| Cadence scaffolding | Standing agendas with owner/duration/single-output | §2 |

### Portfolio altitude

| Artifact | What it maintains | Playbook § |
|---|---|---|
| OKR tree + progress | Portfolio OKRs → program contributions; % to target; confidence | §9, §5 |
| Portfolio health board | Per-program RAG **normalized to consistent meaning**; risk concentration; aging | §1, §9 |
| Cross-program dependency map | Dependencies that cross program boundaries; slip propagation | §4, §5 |
| Predictability / metrics scorecard | 4-lens metrics with trends | §9 |
| "What changed since last week" digest | Diff across all programs: new reds, new criticals, slipped milestones, closed risks | §5 + state |
| Quarterly plan rollup | Cross-program capacity, commitments, dependency contention | §2, §4 |

---

## 5. The coaching layer — the Director-of-TPM review

ChatTPM coaches like a **Senior Director of TPM / PMO chief** reviewing your *program*, not your prose. It scores any artifact 0–100 across five weighted dimensions, each decomposed into concrete checks tied to playbook rules. Scores are re-runnable and versioned, so the quality band **trends over a program's life** — turning a one-shot review into a visible measure of whether the program is getting healthier or sloppier.

| Dimension | Weight | Sample checks |
|---|---|---|
| **Status honesty** (watermelon detection) | 25% | Color matches signals (no "green" over a slipped milestone or aging red risk); trend stated; bad news in the first third, not buried |
| **RAID hygiene** | 20% | Every item has owner + dated next action; nothing aged past its severity SLA; deps have counterparty + commit date; no orphaned owners |
| **OKR linkage** | 20% | Every workstream maps to an OKR; progress quantified vs. target (not "on track"); at-risk KRs flagged with delta |
| **Launch readiness** | 20% | Checklist scored; eval/quality gate referenced w/ pass state; go/no-go criteria explicit; rollback named *and rehearsed* |
| **Altitude fit** | 15% | Program docs carry execution detail; portfolio docs roll up without leaking task noise; audience-appropriate framing |

**Output:** overall score + band (**90–100 Ship-ready · 75–89 Solid · 60–74 Needs work · <60 Not credible**), top-3 strengths, and must-fix gaps — each gap naming the failed check, the violated playbook rule, and a one-click fix. Never just a grade.

---

## 6. Differentiation

**Vs. generic AI writing tools (ChatGPT, doc generators)** — those are stateless: every output starts from a blank prompt and is forgotten, so they can draft a status once but can't reason about what changed since last week or roll up a portfolio. ChatTPM is state-first and longitudinal; it remembers programs week over week, reasons over deltas, and coaches a program's *trajectory*.

**Vs. Jira / Confluence / monday / Smartsheet / Asana portfolios** — those are systems of **record**: you do the thinking, they store the result and show dashboards. ChatTPM is a system of **reasoning** that sits on top: it reads the record and produces the synthesis, risk judgment, and honest narrative a TPM currently assembles by hand at 11pm Sunday. None of the incumbents will tell you your green is watermelon-green or write you a credible exec narrative. AI-native wins because the TPM's real value-add — synthesis and risk judgment across altitudes — is exactly the part dashboards can't do.

---

## 7. Feature set — epics → stories

Nine epics, ~35 stories with testable acceptance criteria. **E1 (generation) and E8 (integrations) are foundational/cross-cutting; E7 (portfolio rollup) and E9 (review) are the differentiating layers that depend on program-altitude state.**

| Epic | Theme | Depends on | Representative stories (with acceptance criteria) |
|---|---|---|---|
| **E1** | Playbook-powered generation engine | — | Generate any artifact from messy input → output conforms to the matching template, every required field present or flagged "missing". Voice/dictation feeds the same path; transcript stored with the version. |
| **E2** | RAID & execution control surface | E1 | Severity auto-sets review cadence (C/H/M/L → daily/2×wk/wk/bi-wk); items overdue for review flagged. Save blocked without owner + dated next action. Promote risk→issue preserving the original ID. |
| **E3** | Planning, dependencies & critical path | E1 | Stories require ≥1 testable AC; untestable ones flagged. Dependencies captured as directed + classified links w/ counterparty + committed date. Critical path recomputed on any date change. External deps prompt for slack + fallback. |
| **E4** | Launch readiness & eval gate | E2, E3 | Go/no-go across 8 dimensions; a Waiver requires a named approver + logged risk. AI eval gate is a release blocker; below-bar forces NO-GO. NO-GO generates a reconvene date + re-test plan. |
| **E5** | Status reporting & 3-altitude comms | E2, E3, E8 | Weekly status auto-drafted from live state incl. prior-week RAG for trend. One generate → exec 5-line + eng detailed + partner note, facts identical. Amber/Red blocked without a reason citing a RAID id. |
| **E6** | Governance & decision log | E1 | Save blocked with ≠1 Accountable; options + rationale + reopen trigger required. Decisions link to the artifacts they affect; reopen trigger resurfaces them. RACI per area enforces exactly one A. |
| **E7** | Portfolio rollup & OKRs | E2, E3, E5 | OKR tree maps programs→KRs; KR progress aggregates contributions w/ confidence. Portfolio health board w/ normalized RAG + reason. "What changed since last week" diff. Cross-program dependencies surfaced. |
| **E8** | Integrations & sync | — | Push status/RAID to Confluence + tickets to Jira; round-trip preserves artifact ID for re-sync. Pull live Jira/Linear state w/ stale-since timestamp. Post exec 5-line to Slack, links back to source. |
| **E9** | Director-of-TPM review layer | E1 (reviews E2–E7) | Returns 0–100 + per-dimension breakdown + specific gaps with fixes. Each gap cites the violated playbook rule. |

*(Full story-level breakdown with IDs and ACs is preserved in the system-analyst output and can be expanded into Jira epics directly.)*

---

## 8. Architecture (cto-advisor recommendation)

**One Cloudflare Worker monolith + Claude Agent SDK generation/review loop + D1/R2 persistence + a versioned eval harness.** One backend, one deploy target, agent-friendly by design — and an Anthropic-stack proof.

```
Browser (SPA + SSE)  ─►  Cloudflare Worker API
                          ├─ Generation subagent (Agent SDK) ─┐ grounded on
                          ├─ Director-of-TPM reviewer subagent ┘ playbook (chunked in R2/KV)
                          ├─ D1 (SQL): portfolio/program/artifact/version
                          ├─ R2: artifact snapshots + chunked playbook
                          └─ Connectors: Jira/Confluence/Slack (read via MCP, write via REST)
   Eval harness (CI) reads fixtures → calls the reviewer scorer → gates on thresholds
```

**AI layer — use the playbook three ways, not RAG-first:**
1. **Structured templates (primary):** each artifact type = JSON schema + markdown template. The model fills a contract, not a blank page → kills format drift, makes Jira/Confluence mapping deterministic.
2. **System prompt (doctrine):** the playbook's *judgment* (triage rules, cadence, critical-path logic, the go/no-go bar) condensed into the generator's system prompt.
3. **Section-addressed retrieval (long tail):** chunk the playbook by section, inject the relevant 2–3 sections by name — deterministic and citeable, **no vector DB** until the playbook outgrows ~15k tokens.

**Two subagents only** — a generator and an *independent* Director-of-TPM reviewer with a separate prompt/rubric and **no shared scratchpad** (so the generator can't grade its own homework). Specialist lenses (risk, comms) are *rubric sections the reviewer applies*, not separate processes. Resist replicating all 23 agents in the runtime.

**Persistence — append-only versioning.** Never mutate an artifact; every generation writes a new `artifact_version` pointing at its parent, with `current_version_id` as the pointer. "What changed since last week" = latest version vs. newest version older than 7 days, computed as a **structured diff on `content_json`** (added/removed/changed risks, status deltas, new deps), then narrated by a small model. Portfolio rollups and trends fall out of this model for free.

**Connectors — read via MCP, write via direct REST.** Ship pull (Jira→state, Confluence→context) before push. Idempotent re-sync via `external_refs` + a stable `throughline_artifact_id` carried as a Confluence property / Jira label, so re-sync never duplicates. Tokens in encrypted secrets, never the front end. **Every write is TPM-gated** and carries the review score.

**Agent-friendly by design.** Expose ChatTPM *itself* as an MCP server (`list_programs`, `get_artifact`, `get_portfolio_rollup`, `whats_changed(since)`) so other agents can query live TPM state, and ship a root **`/AGENTS.md`** documenting artifact types, doctrine, MCP tools, and the eval rubric. Strongest "agent-friendly, stateful, public" signal, nearly free.

---

## 9. The eval harness — the craft-edge proof

Two **separate** evaluation systems (conflating them is the classic mistake):

**(A) The Director-of-TPM review** judges the *artifact's content quality* (§5 rubric). It doubles as the in-app coaching layer — eval and runtime share the scorer, which is the elegant part.

**(B) The AI trust eval** judges whether we can trust the *generation itself*. Build a labeled golden set (~150–250 cases: messy-input→artifact gold pairs, adversarial watermelon/missing-owner traps, altitude-translation pairs, citation cases; 2 raters + tiebreak; refreshed quarterly).

| Eval | Method | Pass bar (gates release) |
|---|---|---|
| Groundedness / citation | Claim-level entailment + citation-present check | ≥95% claims grounded; **0% uncited risks (hard gate)** |
| No-hallucinated-risk | Set diff of generated RAID vs. source | 100% (hard gate) |
| Format / template conformance | Structural validator | ≥98% |
| Watermelon detection | Precision/recall on adversarial set | Recall ≥0.90, Precision ≥0.85 |
| Altitude-translation fidelity | LLM-judge vs. gold rollup + leakage check | ≥90% fidelity, <5% noise leak |

**Gating:** runs in CI on every change to prompts, playbook, or schemas. Merge requires all hard gates at target, soft gates clearing bars, and no case regressing beyond a tolerance vs. the last green run. Version the eval set + rubric *together with* the playbook (`playbook_version` stamps every result). Publish a one-page eval report — **that's the artifact you show in interviews.**

---

## 10. Metrics

**North-star:** **Weekly Approved-and-Pushed Artifacts per active TPM** (captures full-loop value, not generation vanity).

**Activation / "aha":** within session one — messy input → generate → run review → **resolve ≥1 must-fix gap → approve → push to a connected tool**. The aha is *seeing a low score rise after acting on the review* — the coaching loop landing.

**Outcome metrics (does it make TPMs better?), mapped to the playbook's 4 lenses, measured pre/post per program:**

| Lens | Metric | How measured |
|---|---|---|
| Delivery | Milestone hit-rate ↑; scope-change stabilized | Planned vs. actual dates in Jira |
| Quality | Eval-gate pass rate ↑; change-failure ↓ | Launch-readiness scores |
| Predictability | **Say/do ratio lift**; forecast stability ↑ | Committed-vs-delivered, trended |
| Program health | **RAID freshness** ↑; blocker-resolution time ↓; dependency-slip ↓ | RAID timestamps; blocker durations |
| Cross-cutting | **Time-to-status** ↓ (target −70%) | Input → approved status time |

**Instrumentation → decision (no vanity):** north-star → GA vs. iterate; activation rate → onboarding investment; gap-resolution rate → is the scorecard actionable; watermelon-recall → ship/block the model release; score-trend slope → does use raise quality (the coaching-ROI proof); say/do lift → the buyer ROI story.

---

## 11. Build sequence

| Phase | Deliverable | Riskiest bet |
|---|---|---|
| **0** | Author/extend `tpm-playbook.md` + JSON schemas for 2 artifact types (the spec is the investment) | — |
| **1** | Thin **stateful vertical slice**: one artifact type end-to-end (input → generate → store version in D1 → render) | Reliable schema-valid, grounded generation |
| **2** | The **eval/review loop**: reviewer subagent + 3 scorers + ~15 fixtures + CI gate. Now it's the *evaluated* app | LLM-as-judge stable enough to gate on |
| **3** | Versioning UX + "what changed since last week" diffs; add 2–3 more artifact types | — |
| **4** | Connectors: Jira/Confluence read, then gated write with idempotent refs | Idempotent two-way sync |
| **5** | Expose as MCP server + `/AGENTS.md`; portfolio polish | — |

**Recommended wedge build order within this:** start the vertical slice (Phase 1) on the **weekly status rollup** artifact, since it's the spine.

---

## 12. Risks & objections

1. **"This is just ChatGPT with a prompt / a doc generator."** → Make state **visible and load-bearing from screen one** — open to a portfolio of *persistent programs*, not a blank prompt. The demo must show week-2 reasoning over week-1 data.
2. **Garbage-in: TPM data is messy and fragmented.** → Single-source sync (Jira/Linear) as the v1 seed + light manual override, and **cite which data each claim came from** — verifiable, not hallucinated. The eval gate is the proof.
3. **Trust on risk calls — a TPM's name is on the status.** → AI is **draft + challenge, never autosend**; it proposes, the TPM approves; and a visible eval gate makes reliability a feature, not a hope.
4. **Judge instability (gating on a noisy signal).** → Keep rubric checks mostly binary/programmatic, low temperature, run each case 3× for consistency, anchor with gold-reference cases; flappy criteria become code, not model.
5. **Scope creep into 23 runtime agents.** → Two subagents (generate + review); specialist lenses are rubric sections.

---

## 13. Assumptions & open questions

**Assumptions (labeled, reasonable calls):** v1 is a public web app, single-user, read-mostly integrations; Jira *or* Linear is an acceptable single seed source (not both day one); buyer is the Director of TPM / PMO, land-and-expand from an individual seat; SOC2 + no-training-on-customer-data is table stakes from day one; critical path is dependency-graph on committed dates (not PERT/Monte-Carlo) for v1; OKR progress is a confidence-weighted rollup the TPM sets (not auto-computed); custom personas / team spaces deferred past v1; eval gate is **track-only** in v1 (tracks the reported score; doesn't run the team's eval set).

**Open questions:**
1. **OKR source of truth** — native OKRs (v1 default) or integrate Workboard/Lattice/Ally?
2. **Two-way sync conflict** — if Jira and the ChatTPM artifact disagree on a story's status, which wins and how is the conflict surfaced?
3. **Eval-gate execution** — does the product *run* the eval set (needs compute + the feature's harness) or only *track* the reported score? (Track-only is the safe v1 scope.)
4. **Cross-program dependency authority** — when a dependency crosses two programs owned by different TPMs, who owns the canonical link?
5. **Review-layer calibration** — how is the 0–100 weighting validated against real senior-TPM judgment so the grade isn't hollow?

---

## Appendix — How the agent team contributed

- **ideation-strategist** → positioning, the status-rollup wedge + sequence, the name *ChatTPM*, v1 in/out scope, differentiation, top risks.
- **system-analyst** → problem/users/JTBD, the artifact catalog mapped to playbook sections, 9 epics / ~35 stories with acceptance criteria, the review layer, data model, integrations, success metrics.
- **cto-advisor** → the Cloudflare-monolith + Agent-SDK architecture, three-way playbook use, append-only versioning, read-MCP/write-REST connectors, the MCP/`/AGENTS.md` angle, the phased build.
- **analytics-engineer** → the review scorecard rubric + bands, the two-system eval design with pass bars, the event taxonomy/activation/north-star, outcome metrics mapped to the 4 lenses, and the instrumentation→decision map.

*Grounding source: `tpm-playbook.md` (the authored TPM expertise layer).*
