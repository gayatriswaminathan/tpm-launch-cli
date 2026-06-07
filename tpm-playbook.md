# Technical Program Manager Playbook

*A working operating system for running complex technical programs. Built to be run from, not read once.*
*Authored by the system-analyst agent. To be published to Confluence once Confluence access is added.*

---

## 1. Purpose & How to Use This Playbook

### Why this exists
Programs fail in predictable ways: unclear intake, invisible dependencies, risks that surface too late, status that doesn't roll up, and launches that slip because "ready" was never defined. This playbook is the standing set of mechanisms that make those failures rare and recoverable. It is not a methodology religion — it borrows from Agile, lean, and classic program management and keeps only what holds weight under pressure.

### Who it's for
The TPM running the program, and anyone the TPM works with: eng leads, PMs, design, QA, partner teams, and the steering group. Eng and PM partners should read sections 2–8 so the rituals don't feel like overhead imposed on them.

### How to use it
- **Stand up a new program?** Run sections 3 (intake) → 4 (planning) → 8 (governance) before you write a single ticket.
- **Running an existing program?** Sections 2 (cadence), 5 (RAID + status), and 9 (metrics) are your weekly loop.
- **Approaching a launch?** Section 6 is your gate. Don't improvise it.
- **Need a template right now?** Jump to section 10.

### Operating principles
1. **One front door.** Every request enters the same way, gets triaged the same way. No side channels.
2. **Make the invisible visible.** Dependencies, risks, and decisions are tracked artifacts, not hallway memory.
3. **Define "done" and "ready" up front.** Ambiguity at the end is a planning failure at the start.
4. **Roll up cleanly.** A status should be readable in 30 seconds by an exec and in 5 minutes by an engineer — from the same source of truth.
5. **Decisions are durable.** If it isn't in the decision log, it didn't happen and it will be relitigated.
6. **Drive with mechanisms, not heroics.** A program held together by one person's memory is already failing.

---

## 2. Operating Cadence
The cadence is the heartbeat. Each ritual has an owner, a fixed duration, and a single output. If a meeting has no output, kill it.

| Rhythm | Ritual | Duration | Owner | Output |
|---|---|---|---|---|
| Daily | Async standup (written) | — | Team | Blockers surfaced; RAID updated |
| Daily | Blocker triage (only if blockers exist) | 15 min | TPM | Unblock action with owner + date |
| Weekly | Program sync | 30–45 min | TPM | Updated plan, RAID review, next-week commitments |
| Weekly | Status report published | — | TPM | Rolled-up status |
| Bi-weekly | Sprint planning / review | 60 min | EM + TPM | Committed scope, demoed work |
| Monthly | Steering committee | 45–60 min | TPM | Decisions, escalations resolved |
| Monthly | Metrics review | 30 min | TPM | Scorecard; trend call-outs |
| Quarterly | Planning / roadmap | Half-day | TPM + PM + Eng | Next-quarter commitments, capacity, dependencies |
| Quarterly | Retrospective | 90 min | TPM | 3–5 process changes with owners |

Rules of thumb: async by default, sync for decisions and conflict; the weekly sync is for the top 3 risks/decisions/dependencies, not status reading; protect the quarterly; cancel low-value rituals openly.

---

## 3. Intake & Prioritization

### The single front door
All incoming work enters through one intake form / one queue. If it's not in the queue, it doesn't exist. The form captures: requester, problem statement (not solution), desired outcome, urgency + why, affected users/systems, rough size.

### Triage (weekly, 20 minutes)
Each new item gets one disposition: **Accept** (enters backlog, gets scored), **Clarify** (bounced with questions), **Defer** (parked with revisit date), **Decline** (logged with a one-line reason). Always log Decline/Defer reasons — the graveyard stops the same request arriving four times.

### Scoring: RICE vs. WSJF
Use **one** model per program, consistently.

**RICE** — (Reach × Impact × Confidence) ÷ Effort. Best for prioritizing discrete features against a user/business outcome when you can estimate reach.

**WSJF** — Cost of Delay ÷ Job Size. Best for sequencing a delivery backlog where timing, dependencies, and deadlines matter. Cost of Delay = Value + Time Criticality + Risk Reduction/Opportunity Enablement (score 1,2,3,5,8,13).

| Situation | Use |
|---|---|
| Comparing features for a product roadmap | RICE |
| Sequencing a delivery backlog with deadlines & dependencies | WSJF |
| Heavy time-criticality / regulatory clocks | WSJF |
| You can credibly estimate Reach | RICE |
| Many small items, need order not magnitude | WSJF |

Guardrails: score in a group; treat the score as a ranking aid, not an oracle; re-score quarterly not weekly; keep a small expedite lane that requires a name attached.

---

## 4. Program Planning

### Decompose: epics → stories
- **Epic** = a meaningful outcome, ~a quarter, owned by one team.
- **Story** = a vertical slice of value, completable in a sprint, independently testable.
- **Task** = engineering steps inside a story (team owns these).

Good stories are **INVEST**: Independent, Negotiable, Valuable, Estimable, Small, Testable. If it isn't testable, it isn't a story.

### Dependency mapping
For every epic, list what it needs (upstream) and what needs it (downstream). Classify: Internal, Cross-team (get a dated written commitment), External/vendor (highest risk — add slack + fallback), Technical (defines sequencing). Capture as directed links, not prose.

### Critical path
The longest chain of dependent work — slip anything on it and the program slips. Staff and de-risk it first; watch the near-critical path; compress only by shortening the critical path.

### Sequencing principles
De-risk early; vertical slices over horizontal layers; respect build order then optimize for value; plan to ~80% capacity; name a milestone every 2–4 weeks.

---

## 5. Execution & Tracking

### The RAID log
Risks, Assumptions, Issues, Dependencies — the single execution control surface, reviewed weekly, owned by the TPM. Each entry has an owner, a status, and a dated next action.

| Category | Definition | Key fields |
|---|---|---|
| Risk | Might happen and would hurt | Probability, Impact, Severity, Mitigation, Owner, Review date |
| Assumption | Treated as true but unconfirmed | Validation plan, Owner, Confirm-by, Impact if false |
| Issue | A risk that has materialized | Severity, Resolution action, Owner, Target date |
| Dependency | Relies on / relied upon by others | Direction, Counterparty, Committed date, Status |

Severity → review cadence: Critical (daily), High (twice weekly), Medium (weekly), Low (bi-weekly). Every review ask: has severity changed? is the next action still right? is the date still real? Close items explicitly.

### Example RAID entries
> **RISK · R-014 · High** — Vertex AI embedding latency may exceed 400ms p95 under launch load. Prob: Med · Impact: High · Owner: A. Patel. Mitigation: load test at 2× QPS by 6/20; caching fallback. Review: twice weekly.

> **ASSUMPTION · A-007** — We assume rule-book PDF licensing permits server-side indexing for RAG. Impact if false: blocks primary KB. Owner: Legal. Validate by 6/12.

> **ISSUE · I-003 · Critical** — TestFlight build rejected (missing privacy manifest). Owner: J. Kim. Resolution: add PrivacyInfo.xcprivacy, re-submit. Target: 6/06. Review: daily.

> **DEPENDENCY · D-009** — Front-end chat screen depends on Design delivering final Figma. Inbound · Committed: 6/10 · On track.

### Status reporting that rolls up
Write once, read at every altitude. RAG status with a reason ("Amber — vendor slip threatens 6/30, mitigation in flight (R-014)"). Show the trend, lead with the headline, state your confidence.

---

## 6. Launch / Release Readiness
A launch is a decision, not an event — made at a go/no-go gate against pre-agreed criteria by named owners. Set the criteria before you're emotionally invested in shipping.

Go/No-Go dimensions (each Met / Not Met / Waived-with-a-name): Functional, Quality, Performance, Security & Privacy, Operational, Legal/Compliance, Support & Comms, Rollback (documented **and rehearsed**).

### The eval / quality gate
For any AI feature, "tests pass" isn't enough — a fixed evaluation set scored against a defined bar, run as a release blocker. Define the eval set and bar before the build; score automatically and gate on it; cover failure modes (groundedness, refusal correctness, latency, cost, regression); version the eval set.

### Example go/no-go (RuleAsk v1.0 beta)
| Criterion | Status |
|---|---|
| All P0/P1 stories accepted | ✅ Met |
| Zero Critical/High bugs | ✅ Met |
| Eval gate: groundedness ≥ 0.90 | ⚠️ Not Met (0.87 — blocker) |
| p95 chat latency < 2.5s @ 2× load | ✅ Met (2.1s) |
| Privacy manifest review | ✅ Met |
| Rollback rehearsed | ✅ Met |

**Decision: NO-GO.** Re-test after retrieval-prompt fix; reconvene 6/30. A no-go is a successful use of the gate.

---

## 7. Stakeholder Communication
Same facts, three altitudes — the TPM translates, doesn't forward.

| Audience | Cares about | Format | Cadence |
|---|---|---|---|
| Exec / Steering | On track? Risks to the date? Decisions needed? | 5-line brief | Weekly written; monthly live |
| Eng / Delivery | What's blocked, next, dependency dates, tech risks | Detailed status + RAID + board | Weekly + daily async |
| Partner teams | Their interface to/from us, dates, changes | Targeted note | On change + weekly digest |
| Customers / Field | What's shipping, when, what it means | Plain-language, benefit-led | At milestones |

Escalation ladder: Direct → Lead-to-lead → Steering. Escalate well: issue, impact (dates/dollars/quality), what you tried, decision needed, recommended option + by-when. An escalation without a recommendation is a complaint with a calendar invite.

---

## 8. Governance & Decision-Making

### RACI — exactly one Accountable per decision
R (does the work, can be several), A (owns the outcome, exactly one), C (consulted before deciding), I (informed after).

| Decision area | PM | Eng Lead | TPM | Security | Steering |
|---|---|---|---|---|---|
| Scope / prioritization | A | C | R | I | C |
| Technical architecture | C | A | R | C | I |
| Launch go/no-go | C | C | R | C | A |
| Schedule / sequencing | C | C | A | I | I |
| Security exceptions | I | C | R | A | I |

### Decision log
Log every non-trivial decision: the call, who made it, when, why, options considered, reopen trigger. Non-trivial = reversing it costs real work, people disagreed, or someone will ask "why?" in three months.

### Steering
Pre-read mandatory; the agenda is decisions not updates; every item arrives with a recommendation; decisions logged in the room and broadcast same day.

---

## 9. Metrics That Matter
A small set across four lenses. Vanity metrics banned — measure outcomes and predictability, not activity.

**Delivery:** Milestone hit rate · Cycle time · Throughput (trend only) · Scope change rate.
**Quality:** Escaped defects · Eval gate pass rate · Change failure rate · Defect trend.
**Predictability:** Estimate accuracy · Say/do ratio · Forecast stability.
**Program health:** RAID aging · Dependency slip rate · Blocker resolution time · Team load/morale signal.

Rules: trends beat snapshots; pair every metric with a decision it informs; never weaponize velocity (Goodhart's law); review monthly, act on outliers.

---

## 10. Templates & Checklists

### Weekly status template
```
PROGRAM: [name]                 WEEK OF: [date]
OVERALL: 🟢/🟡/🔴 (was: [last])  CONFIDENCE: High/Med/Low
HEADLINE: [on track for next milestone? the one thing that matters]
NEXT MILESTONE: [name] — [date] — [On track/At risk/Slipped]
PROGRESS THIS WEEK: - [outcome]  - [outcome]
PLANNED NEXT WEEK: - [commitment]  - [commitment]
TOP RISKS & ISSUES: - 🔴 [id]: [impact + mitigation + owner]
DEPENDENCIES NEEDING ATTENTION: - [id]: [counterparty] — [date] — [status]
DECISIONS NEEDED: - [decision] — owner — by [date]
METRICS: Milestone hit rate · Defect trend · Forecast
```

### RAID entry template
```
[RISK/ASSUMPTION/ISSUE/DEPENDENCY] · [ID] · Severity: [C/H/M/L]
DESCRIPTION: [one or two plain sentences]
RISK: Probability/Impact/Mitigation · ASSUMPTION: Impact if false/Validation/Confirm-by
ISSUE: Resolution/Target date · DEPENDENCY: Direction/Counterparty/Committed date
OWNER: [name] · NEXT ACTION: [action] by [date] · REVIEW: [cadence] · STATUS: [...]
```

### Launch-readiness checklist
```
LAUNCH: [name/version]  TARGET: [date]  GATE: [date/time]  OWNERS: [names+RACI]
FUNCTIONAL  [ ] P0/P1 accepted  [ ] acceptance tests pass
QUALITY     [ ] zero Critical/High  [ ] defect trend flat/down  [ ] eval gate passed (bar: __)
PERFORMANCE [ ] p95 latency SLO  [ ] error rate SLO
SECURITY    [ ] sec review signed  [ ] secrets in vault only  [ ] privacy review
OPERATIONAL [ ] monitoring+alerting  [ ] on-call+runbook  [ ] rollback rehearsed
LEGAL       [ ] required approvals
SUPPORT     [ ] support briefed+docs  [ ] rollout+comms approved
WAIVERS: [criterion] — approver — risk logged
DECISION: GO / NO-GO   Reconvene if no-go: [date]
```

### Decision-log entry template
```
DECISION ID: [D-###]   DATE: [date]
DECISION: [the call, one sentence]   ACCOUNTABLE: [name]   CONSULTED: [names]
CONTEXT: [the fork]   OPTIONS: 1) [pro/con]  2) [pro/con] ← chosen
RATIONALE: [why]   IMPLICATIONS: [...]   REOPEN TRIGGER: [...]   LINKS: [...]
```

---

## 11. Glossary
Acceptance criteria · Assumption · Cost of Delay · Critical path · Cycle time · Dependency · Epic · Eval gate · Escaped defect · Float/Slack · Go/No-Go gate · INVEST · Issue · Milestone · RACI · RAG status · RAID · RICE · Say/do ratio · SLO · Steering committee · Story · WSJF. (Definitions per standard TPM usage.)

---
*This playbook is a living document. Review it at the quarterly retro: what mechanism saved you, what ritual was theater, and cut accordingly.*
