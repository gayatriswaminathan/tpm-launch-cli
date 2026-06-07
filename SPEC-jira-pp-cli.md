# Build Spec — `jira-pp-cli` (TPM Printing Press)

> A printed, agent-native CLI + MCP server that turns a Jira program into a **launch-risk early-warning system**.
> Built in the spirit of [cli-printing-press](https://github.com/mvanhorn/cli-printing-press): absorb every feature, then transcend with compound insight commands only possible on a local data layer.
>
> **Owner:** Gayatri Swaminathan (TPM) · **Executors:** the 23-agent team · **Reference program:** Unified Intake Backlog (UIB)
> **Status:** Draft for system-analyst review · **Format:** build spec (epics → stories → acceptance criteria)

---

## 0. The Non-Obvious Insight (Phase 0 — cannot proceed without this)

> **A Jira backlog isn't a list of tickets. It's a launch-risk early-warning system. Every stale blocker, lopsided assignee load, and aging PR is a signal that a date will slip — before anyone says so in standup.**

The whole CLI exists to extract that signal. A flat backlog hides it; a stateless API can't compute it. The creative DNA of every command below traces back to this sentence. If a command doesn't surface launch risk, it doesn't belong in Rung 4–5.

**Reference pathology (from the UIB model):** the *canonical intake schema* ticket transitively blocked 21 of 22 open issues while sitting in a 9-day-old PR; two P0 security reviews were unowned; one engineer held the entire ingest backbone. None of that is visible in a board view. All of it is one command away here.

---

## 1. Problem Statement

A TPM running a multi-team program (e.g. UIB — one backlog for low-discretionary tech-lifecycle work: Photon OS upgrades, dependency EOL migrations, cert rotations) spends hours each week clicking through Jira to answer the same questions — *what's actually blocking us, who's overloaded, will we make the date, what do I write in the status* — and still misses the silent risks (keystone blockers, unowned critical work) until they've already moved the date. Jira's UI and API answer "what is this ticket"; they cannot answer the **compound, cross-resource** questions that constitute program management. The cost of not solving it: slipped launches discovered late, status written by hand, and a TPM doing manually what an agent could do in one call.

---

## 2. Goals

1. **Cut weekly status production from ~2 hours to <2 minutes** — `status` auto-writes a stakeholder-ready rollup where every claim traces to an issue.
2. **Surface the keystone blocker on demand** — `bottleneck` ranks blockers by transitive blast radius so the single highest-leverage unblock is obvious.
3. **Give a defensible GO/NO-GO** — `launch-readiness` returns a gated, one-screen verdict for launch reviews.
4. **Be agent-first** — every command is callable by a Claude agent with ~100x fewer tokens than an MCP-only path; typed exit codes let the agent self-correct without parsing prose.
5. **Run offline in ~50ms** — a local SQLite mirror makes compound queries instant and the tool usable without hammering the Jira API.

## 2a. Non-Goals

1. **Not a Jira replacement / write-heavy tool.** v1 is read + analyze. Issue mutation (create/transition) is P1 at most — the risk read is the wedge.
2. **Not a dashboard/BI product.** No hosted web UI in v1; output is terminal + JSON + MCP. (A persisted artifact view can come later.)
3. **Not multi-tool ingestion in v1.** Jira only. GitHub/Slack joins are P2 (designed-for, not built).
4. **Not predictive ML.** `forecast` is transparent arithmetic (velocity × remaining × date), not a model. Explainability > sophistication for a launch review.
5. **Not a generic OpenAPI wrapper.** The value is the Project-Management *archetype* commands, not breadth of endpoint coverage.

---

## 3. Users & Personas

- **TPM / Program lead (primary).** Directs the program, owns the date and the status. Wants the risk read and the rollup without manual digging. Runs commands directly or via an agent.
- **The TPM's AI agent (primary, non-human).** Calls the CLI thousands of times; needs clean JSON, typed exit codes, `--compact`, `--dry-run`. This is the user the agent-native design serves.
- **Eng lead / EM (secondary).** Consumes `load`, `bottleneck`, `health` to rebalance and unblock.
- **Launch reviewer / leadership (secondary).** Reads the `launch-readiness` and `status` outputs; never touches the CLI.

---

## 4. Architecture Concept (the printing-press model)

Three ideas, inherited directly from the press:

**a) Absorb → Transcend.** Layer 1: match every feature existing TPM tools ship (so nobody has a reason to keep them). Layer 2: once all data is in local SQLite, add compound commands a stateless wrapper *cannot* do.

**b) The creativity ladder.** Rung 1 wrap → 2 agent output → 3 local data layer → 4 workflow analytics → 5 behavioral insight. Most tools stop at 1. This ships 1–5.

**c) Dual interface from one spec.** One core (`internal/client`, `internal/store`, auth) emits both `jira-pp-cli` (Cobra, for shell agents) and `jira-pp-mcp` (MCP server, for IDE agents). Zero logic duplication.

```
Jira  ─sync→  local SQLite (FTS5)  ─→  jira-pp-cli   (Cobra)   ← shell agents (Claude Code, Codex)
                                   └─→  jira-pp-mcp   (MCP)     ← IDE agents (Claude Desktop, Cursor)
```

---

## 5. Absorb Manifest (Layer 1 — table stakes, must ship before Rung 5)

| Feature | Source we're matching | Our equivalent |
|---|---|---|
| JQL search, board view, transitions | `jira-cli` | `issue list`, `search`, (`transition` → P1) |
| Issue CRUD, my-issues, branch-from-issue | `linear-cli` | `issue list --mine`, (`start` → P1) |
| PR list / review state | `gh` | PR state folded into the local store + shown in `health`/`bottleneck` |
| Channel/thread read | Slack MCP | P2 (cross-source) |

**Anti-gaming rule:** table-stakes (this table) are Priority 1 and ship before any novel Rung-5 command. Features competitors have come first; scorecard optimization comes last.

---

## 6. Command Surface (the spec, by rung)

> Conventions for **all** commands: human table by default; **auto-JSON when piped** (no `--json` needed); `--compact` (high-gravity fields only, 60–80% fewer tokens); `--select f1,f2`; `--limit`; `--dry-run`. **Typed exit codes:** `0` ok · `2` usage/attention · `3` not found · `4` auth · `5` API · `7` rate-limited.

### Rung 1–2 — wrap + agent output (auto-generated from spec)

**`issue list [--team --status --prio --mine]`** — wrap the issue surface.
- *AC:* Given a synced store, when I run `issue list --status blocked`, then only blocked issues print; piping yields JSON with no flag; `--compact` returns `id,status,prio,assignee,updated` only.

**`search <query>`** — FTS5 over titles/bodies in the local mirror.
- *AC:* Returns ranked matches in <100ms offline; empty result exits `3`.

### Rung 3 — local data layer (auto-generated, conditional)

**`sync [--project KEY] [--since] [--concurrency N]`** — pull program into local SQLite; incremental via cursor.
- *AC:* First sync creates domain tables (`issues`, `blockers`, `pull_requests`, `assignees`) — **not JSON blobs** — plus FTS5 index; re-sync only fetches changed issues; cursor persisted.

**`sql <query>`** — raw read-only SQL for power users/agents.
- *AC:* Read-only (rejects writes, exits `2`); returns rows as JSON when piped.

### Rung 4 — workflow analytics (the GOAT layer)

**`stale [--days 7]`** — open work untouched > N days, sorted by idle, critical-path flagged.
- *AC:* Excludes done; default threshold 7; output marks `⚑crit`; exits `2` if any stale item is on the critical path.

**`load`** — open points per assignee vs. capacity; flags the single point of failure.
- *AC:* Sums open (non-done) points per assignee; marks anyone over capacity; identifies the assignee who also owns the top bottleneck.

**`orphans`** — open work with no owner, critical ones surfaced first.
- *AC:* Lists unassigned open issues; exits `2` and names them if any are on the critical path.

### Rung 5 — behavioral insight (where nobody else is)

**`bottleneck`** — blockers ranked by **transitive downstream blast radius**.
- *Logic:* For each open issue that blocks ≥1 other, compute the transitive set of open issues reachable through `blockedBy` edges. Rank by `blast` desc, then `direct` desc. Top result = the keystone.
- *AC:* Given the UIB model, `bottleneck` returns the canonical-schema issue first with `blast = 21`; output names the keystone, its blast count, and its PR age; exits `2`. **A stateless API wrapper cannot produce this — it requires the local blocker graph.**

**`health`** — composite launch-health score 0–100 with a transparent penalty breakdown.
- *Penalties (tunable):* stale-ratio×30, blocked-ratio×20, unowned-critical×4 each, stale-on-critical-path×3 each, oldest-open-PR>7d → 6, top-bottleneck-blast≥5 → 8. Score = 100 − Σ penalties. Grades: A 85+, B 70+, C 55+, D 40+, F <40.
- *AC:* Prints score, grade, and itemized penalties with the issues driving each; never a bare number.

**`forecast`** — velocity vs. remaining scope vs. the date, with modeled scope cuts.
- *Logic:* `weeksNeeded = remainingPts / velocity`; `slip = round(weeksNeeded×7) − daysToLaunch`. Also model "cut all P2" and "critical-path-only" scenarios.
- *AC:* Reports remaining pts, velocity, projected slip in days, and the two scope-cut scenarios; transparent arithmetic only (no hidden model); exits `2` if slip > 0.

**`launch-readiness`** — gated GO/NO-GO for the launch review.
- *Gates:* no open P0 on critical path · no blocked critical items · all critical PRs merged · security/compliance reviews cleared · rollout + kill-switch done · forecast fits the date.
- *AC:* Each gate PASS/FAIL with the issues behind a FAIL; verdict GO only if all gates pass; NO-GO exits `2`.

**`status [--week]`** — auto-write the weekly stakeholder rollup.
- *Composition:* progress (done/total + pts) · top risk (keystone from `bottleneck` + PR age) · single point of failure (from `load`) · red flags (orphaned criticals, stale criticals) · forecast slip · 3 dated asks.
- *AC:* Output is paste-ready prose; **every quantitative claim traces to an issue id**; regenerates deterministically from the synced store.

---

## 7. Local Store Schema (high-gravity, not blobs)

- `issues(id PK, key, title, body, team, assignee, status, priority, points, created_at, updated_at, is_critical_path, due_by)`
- `blockers(issue_id, blocks_issue_id)` — the edge table that makes `bottleneck` possible
- `pull_requests(id, issue_id, state, opened_at, age_days)`
- `assignees(name, team)`
- FTS5 virtual table over `issues(title, body)`
- `sync_state(resource, cursor, last_synced_at)`

**Proof-of-behavior gates (must pass to ship):** every URL used exists in the Jira spec (Path Proof); every registered flag is referenced (Flag Proof); every table has a write path in `sync` and a read path in a command (Pipeline Proof); auth header format matches the spec (Auth Proof).

---

## 8. Agent-Native UX Requirements (P0, every command)

- Human table in a TTY; **auto-JSON when piped**; `--compact`, `--select`, `--quiet`, `--yes`, `--no-input`, `--dry-run`.
- **Typed exit codes** (0/2/3/4/5/7) — the contract agents self-correct against.
- **Actionable errors** — name the offending flag/arg + correct usage; agents retry in one shot.
- **Bounded output** — list commands print "Showing N. Narrow with: --limit / --select / filter flags."
- **Secrets only via env / OS keychain**, never in source or output; `auth doctor` reports set/unset/suspicious without printing tokens.

---

## 9. Requirements by Priority

**P0 (cannot ship without):** `sync`, `issue list`, `search`, `stale`, `bottleneck`, `load`, `health`, `forecast`, `launch-readiness`, `status`; local SQLite + FTS5; agent-native flags + exit codes; the four proof-of-behavior gates; read-only safety.

**P1 (fast follow):** `orphans`, `sql`, `transition`/`start` (write actions, guarded by `--dry-run`/`--yes`); `jira-pp-mcp` server; `auth doctor`; configurable `health` weights and team capacity; `--data-source auto|local|live`.

**P2 (designed-for, not built):** cross-source joins (GitHub PR latency, Slack silence-as-signal); `trends`/`forecast --history` once enough synced snapshots exist; persisted artifact/dashboard view; multi-program portfolio rollup.

---

## 10. User Stories

- As a **TPM**, I want `status --week` to write my rollup so that I stop spending two hours assembling it by hand.
- As a **TPM**, I want `bottleneck` to name the keystone blocker so that I unblock the one thing that frees the most work instead of guessing.
- As a **TPM**, I want `launch-readiness` to give a gated GO/NO-GO so that I walk into the launch review with a defensible verdict, not vibes.
- As a **TPM's agent**, I want clean JSON and typed exit codes so that I can chain commands and self-correct without parsing English.
- As an **eng lead**, I want `load` to show who's over capacity and owns a bottleneck so that I can rebalance before someone becomes a single point of failure.
- As a **TPM**, I want `forecast` to model "critical-path-only" so that I can have the descope-or-move-the-date conversation with numbers.
- As a **TPM**, I want everything to run offline against a local mirror so that the read is instant and I'm not rate-limited mid-review.

---

## 11. Success Metrics

**Leading (days–weeks):** status-writing time <2 min (from ~2 hr); ≥80% of weekly statuses generated via `status`; `bottleneck`/`health` run ≥3×/week per active program; command p50 latency <100ms against local store.
**Lagging (weeks–months):** fewer launches that slip without an earlier risk flag (the keystone/orphan was surfaced and logged before the slip); adoption across ≥3 programs; the tool replaces ≥1 manual Jira-export workflow per program.
**Build-quality gate:** two-tier scorecard **Grade A (85+)** — Tier 1 infrastructure (output modes, auth, errors, agent-native flags, README, doctor, local cache, breadth) + Tier 2 domain correctness (path validity, auth protocol, data pipeline calls domain-specific upserts, sync correctness, type fidelity, no dead code).

---

## 12. Build Plan — mapped to the 23-agent team

| Phase | Lead agent(s) | Output |
|---|---|---|
| 0 · NOI + reuse | `system-analyst`, `ideation-strategist` | Confirm the NOI; reuse this spec |
| 1 · Research brief | `system-analyst`, `api-architect` | Jira API/auth shape, archetype = Project-Management, entity mapper picks `issue` as primary |
| 1.5 · Absorb gate | `system-analyst`, `cto-advisor` | Approve the absorb manifest (§5) + any novel-feature suggestions |
| 2 · Scaffold | `api-architect`, `logic-architect` | Core `internal/client` + `internal/store`; Rung 1–3 commands |
| 3 · Build the GOAT | `logic-architect`, `ai-engineer`, `performance-engineer` | Rung 4–5 commands; blocker-graph + forecast logic |
| 3b · Dual interface | `platform-architect` | Emit `jira-pp-mcp` from the same core |
| 4 · Review | `code-maintainability-guardian`, `security-engineer`, `product-counsel` | No spaghetti; secrets only in env/keychain; read-only safety; PII handling for synced bodies |
| 4b · Quality | `test-architect`, `analytics-engineer` | Proof-of-behavior gates + two-tier scorecard ≥A; ≥1 test/package |
| 5 · Ship | `release-manager` | `goreleaser` + Homebrew + CI; `auth doctor`; README with "Sources & Inspiration" |

Run via `/build-pipeline` (generic flavor) with this spec as the input contract.

---

## 13. Open Questions

- **(Data)** What's the canonical source of the **critical-path** flag in your Jira — a label, a field, or derived from a dependency link type? `bottleneck`/`launch-readiness` depend on it. *(blocking)*
- **(Data)** Story points field id vs. issue count — does the program estimate in points? If not, `forecast`/`load` fall back to issue counts. *(blocking)*
- **(Eng)** Are blocker relationships modeled as Jira "is blocked by" links, sub-tasks, or a custom field? Determines the `blockers` edge extraction. *(blocking)*
- **(Eng)** Velocity source — trailing N-sprint average from Jira, or TPM-supplied constant? *(non-blocking; default to supplied)*
- **(Legal/Counsel)** Synced issue bodies may carry PII (esp. supplemental-details on intake requests) — does the local store need encryption-at-rest or field redaction on sync? *(blocking for Security review)*
- **(Stakeholder)** Which audience variant of `status` is canonical — exec-brief vs. eng-detail? Could ship both via a flag. *(non-blocking)*

---

## 14. Timeline & Phasing

- **Phase 1 (the wedge):** `sync` + `bottleneck` + `status`. This alone justifies the tool — keystone detection + auto-status. Demoable end-to-end.
- **Phase 2:** the rest of Rung 4–5 (`stale`, `load`, `orphans`, `health`, `forecast`, `launch-readiness`) + scorecard to Grade A.
- **Phase 3:** `jira-pp-mcp`, write actions (guarded), configurable weights, `auth doctor`.
- **Dependency:** all phases blocked on resolving the three *blocking* data questions in §13 (critical-path source, points field, blocker link type). Resolve those with one Jira admin before scaffolding.

---

*This spec is the input contract for the printing-press build. It is deliberately tight on scope (Phase 1 = sync + bottleneck + status) so the team ships and learns fast. Challenge every P0; if it doesn't serve the launch-risk NOI, cut it.*
