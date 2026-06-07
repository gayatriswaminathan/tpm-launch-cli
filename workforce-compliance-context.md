# Pivot direction — Workforce Compliance Infrastructure (saved June 2026)

New exploration, distinct from the Telugu Voice project. Source: an investor-style "Training Market Analysis" the founder is reacting to.

## The core thesis (from the analysis)
Position the company as **Workforce Compliance Infrastructure**, NOT "Certificate Management Software." The category framing determines the size of the prize:

- **Certificate Management** = a nice software business.
- **Compliance Management** = a PE-scale business.
- **Workforce Passport + Industry Verification Network** = the only path to a true venture-scale category leader.

## Proof points an investor would want before funding
1. 3 pilot customers.
2. 10,000+ workers managed.
3. Evidence that customers replace spreadsheets.
4. Evidence that customers pay >$25k annually (ACV).
5. A clear roadmap toward a **worker passport network**.

## The recommended 30-day validation
Interview ~20 training managers, HSE managers, and operations managers across **Oil & Gas, Marine, and Renewables**. Identify the single most painful compliance workflow they still run in **Excel**. That workflow — not certificate storage itself — is most likely where the strongest business opportunity is.

## Why this matters / framing
- The wedge is a specific, painful, spreadsheet-bound compliance workflow in safety-critical industries — then ladder up to a system of record, then to a cross-company "worker passport" verification network with network effects.
- Open tension to resolve: this is described as a venture/PE-scale B2B play, which is very different from a solo-builder "first monetized product." Need to find the narrow entry a small team can start that still ladders to the big vision.

## Agent team verdict (9 agents, 3 panels)

**The wedge: "Mobilization clearance."** Before a worker boards a rig/vessel/turbine, prove in one gate they're cleared (certs + medical + site inductions). Replace the Excel tracker. Sell to mid-tier contractors, where incumbents are absent. Most painful, most budgeted, and it naturally ladders to the passport (a mobilization check *is* a passport check).

**The product is the gap report — "who can't work tomorrow" — not certificate storage.**

Three framings considered: (A) expiry alerting [easy, copyable]; (B) mobilization gate [recommended]; (C) verification network [too early — cold-start trap].

**Validation (sharpened 30-day plan):** interview the person who gets the 6am call when a worker is turned away at the gate — mobilization/crewing coordinators, contractor compliance leads, OIMs/training coordinators (mix 1 operator + 2 contractors per vertical). The ONE signal that proves the wedge: they've had a revenue or safety event from a compliance miss AND someone's name is on a tracker they're terrified of being wrong. Likely-still-in-Excel pain: contractor/vendor worker verification, crew rotation/mobilization clearance, multi-site "who can work where" matrix, audit evidence packs, medical/induction expiries.

**Domain:** certs that matter — OPITO BOSIET/HUET/MIST + OGUK medical (oil & gas), STCW + ENG1 (marine), GWO BST (wind). Excel pain lives at the BOUNDARIES between systems — multi-employer contractor workforces, mobilization, audit prep. Incumbents (Cority, Enablon, Intelex, Damstra/Avetta, Alcumus) win enterprise but are heavy, employer-centric, and price out the mid-tier.

**Architecture (get this right day one):** a multi-tenant compliance ledger — Worker, Certificate (as a provenanced *claim*: issuer, dates, verification method, evidence hash), Requirement, Assignment — plus a rules engine computing "compliant for site/role X." Two choices that make the passport possible later instead of a rewrite: (1) a stable, company-independent worker identity; (2) certificates as provenanced claims, not strings. Defer the network, NOT the data model.

**Legal & security:** you become the system of record for a *safety clearance decision* — frame as "system of record, not certifier," keep an immutable audit log, distinguish verified vs self-uploaded certs, segregate medical data, get E&O insurance. Top real threat = insider/coercion clearance fraud (back-dating, marking someone compliant under schedule pressure), not hackers. Provenance/verification is a security feature.

**The biggest under-weighted issue — liability inversion:** the day you say "cleared to board," you implicitly underwrite a safety decision; if an uncleared worker is hurt, you get subpoenaed. That's why incumbents stay "data, not decision." It's both the deepest moat (only you can prove who cleared whom and why) and the gravest risk. Decide deliberately: record or decision — and insure/architect accordingly.

**Pilot metrics (60-day):** near-miss expiries caught, mobilizations cleared on time / failed-mobilization rate, audit-prep time saved, % workers verified. Activation = first real mobilization cleared through the tool instead of the spreadsheet. Expansion = they add a second site or invite a contractor's workers.

**Ambition:** sell PE-scale (sticky compliance system of record, cash-flowy) now; architect for venture-scale (the passport network) later. The network is earned by owning worker-consented data in a niche (e.g. North Sea marine contractors), not by building federation early. Cautionary precedents: health passports / identity networks that died waiting for two-sided adoption; good precedent: Checkr/Truework background-check rails.

## Reference links (captured)
- **maersktraining.com** — Maersk Training (A.P. Møller–Maersk group). Global safety/skills training provider for Oil & Gas, Maritime, Renewables, Terminals & Logistics. 48 yrs, 22 centres, 800+ staff, ~24k courses delivered 2023–25. Accreditations: OPITO, IMO, GWO, IADC, IWCF, Nautical Institute, DNV, flag states. Relevance: a training *provider* in the exact target industries — potential channel partner / data source / reference buyer.
- **WINDA — winda.globalwindsafety.org** — GWO's global database for verifying the training status of GWO-certified individuals (wind). Roles: Course Participant (worker), Organisation (employer), Training Provider, Certification Body, Auditor. **This is the "worker passport / verification network" already operating — for the wind industry.** Critical reference (model + incumbent).
- **OPITO — opito.com** — the oil & gas skills-standards body: sets safety-training standards (BOSIET/HUET/MIST etc.), runs an approved training-centre network, and a competence/certificate registry. The O&G equivalent of GWO/WINDA. (Site fetch timed out; description from knowledge — verify the exact registry features.)
- **3t Global — 3tglobal.com** — combined player: training (OPITO/GWO/STCW/IRATA/CompEx), simulators (3t Drilling Systems), AND digital software — "3tx" platform, competence programmes, training-management services. Clients incl. BP, Chevron, Shell, Baker Hughes, TotalEnergies, Transocean. **Most direct competitor/comparator** for a training-+-competence-software play; worth a deep look at 3tx.
- **kilotech.com** — "Kilotech — Industrial & Commercial Scales" (weighing scales). Appears off-topic / likely a wrong link — confirm with founder.

Pattern: these map the **training + credential-registry + competence-software ecosystem** in safety-critical energy. Registries already exist per-industry (WINDA for wind, OPITO for O&G) — so the "passport" is partly solved *within* silos; the white space is likely *cross-industry / cross-employer* portability and the mid-tier still in Excel.
- *(more links incoming — capturing as provided.)*

## The binding constraint / open question
The entire plan hinges on reaching ~20 HSE/crewing/ops managers in Oil & Gas / Marine / Renewables for interviews. Does the founder have access to these buyers? That access (or lack of it) is the real first gate — more than any product question.
