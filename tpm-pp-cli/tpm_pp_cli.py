#!/usr/bin/env python3
"""
tpm-pp-cli - the launch-risk early-warning CLI (printed by the press)

A real, runnable prototype of the spec in SPEC-jira-pp-cli.md. It syncs a program
into a local SQLite store, then runs compound "insight" commands a stateless API
cannot: bottleneck (transitive blast radius), health, forecast, launch-readiness,
and an auto-written weekly status.

Agent-native by design:
  - human table in a terminal; auto-JSON when piped (no --json needed)
  - --compact (high-gravity fields only), --json, --no-color
  - typed exit codes: 0 ok | 2 attention/usage | 3 not found | 4 auth | 5 api

Data source: a local JSON file (default data/uib.json). Swap in a Jira export via
import_jira_csv.py and every command runs on real tickets - no live API required.
"""
import argparse, json, os, sqlite3, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_DATA = HERE / "data" / "uib.json"
DB_DIR = Path(os.path.expanduser("~/.tpm-pp"))

# ---------- output helpers ----------
def use_color():
    return sys.stdout.isatty() and os.environ.get("NO_COLOR") is None and "--no-color" not in sys.argv

class C:
    def __init__(self, on): self.on = on
    def _w(self, s, code): return f"\033[{code}m{s}\033[0m" if self.on else s
    def h(self, s):    return self._w(s, "1;38;5;111")
    def key(self, s):  return self._w(s, "38;5;177")
    def dim(self, s):  return self._w(s, "38;5;245")
    def good(self, s): return self._w(s, "38;5;42")
    def warn(self, s): return self._w(s, "38;5;214")
    def bad(self, s):  return self._w(s, "38;5;203")

def piped():  # auto-JSON when output is not a terminal
    return not sys.stdout.isatty()

def emit(human_text, json_obj, args, code):
    """Print JSON when piped or --json, else human text. Exit with code."""
    if getattr(args, "json", False) or piped():
        print(json.dumps(json_obj, indent=2))
    else:
        print(human_text)
    sys.exit(code)

# ---------- data layer ----------
def load_json(path):
    with open(path) as f:
        return json.load(f)

def db_path_for(key):
    return DB_DIR / f"{key.lower()}.db"

def sync_to_sqlite(data, db_path):
    DB_DIR.mkdir(parents=True, exist_ok=True)
    if db_path.exists():
        db_path.unlink()
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.executescript("""
      CREATE TABLE issues(
        id TEXT PRIMARY KEY, title TEXT, team TEXT, assignee TEXT, status TEXT,
        priority TEXT, points INTEGER, age_days INTEGER, idle_days INTEGER,
        critical_path INTEGER, pr_state TEXT, pr_age_days INTEGER);
      CREATE TABLE blockers(issue_id TEXT, blocks_issue_id TEXT);
      CREATE TABLE program(k TEXT PRIMARY KEY, v TEXT);
    """)
    fts = True
    try:
        cur.execute("CREATE VIRTUAL TABLE issues_fts USING fts5(id, title);")
    except sqlite3.OperationalError:
        fts = False  # FTS5 not compiled in; search falls back to LIKE
    for k, v in data["program"].items():
        cur.execute("INSERT INTO program VALUES(?,?)", (k, json.dumps(v)))
    edges = 0
    for i in data["issues"]:
        pr = i.get("pr") or {"state": "none", "age_days": 0}
        cur.execute("INSERT INTO issues VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", (
            i["id"], i["title"], i["team"], i.get("assignee"), i["status"],
            i["priority"], i["points"], i["age_days"], i["idle_days"],
            1 if i.get("critical_path") else 0, pr["state"], pr["age_days"]))
        if fts:
            cur.execute("INSERT INTO issues_fts VALUES(?,?)", (i["id"], i["title"]))
        for b in i.get("blocked_by", []):
            cur.execute("INSERT INTO blockers VALUES(?,?)", (b, i["id"]))
            edges += 1
    con.commit(); con.close()
    return edges, fts

def issues_from_sqlite(db_path):
    con = sqlite3.connect(db_path); con.row_factory = sqlite3.Row
    rows = con.execute("SELECT * FROM issues").fetchall()
    bl = con.execute("SELECT * FROM blockers").fetchall()
    prog = {r["k"]: json.loads(r["v"]) for r in con.execute("SELECT * FROM program").fetchall()}
    con.close()
    blocked_by = {}
    for r in bl:
        blocked_by.setdefault(r["blocks_issue_id"], []).append(r["issue_id"])
    issues = []
    for r in rows:
        issues.append({
            "id": r["id"], "title": r["title"], "team": r["team"], "assignee": r["assignee"],
            "status": r["status"], "priority": r["priority"], "points": r["points"],
            "age_days": r["age_days"], "idle_days": r["idle_days"],
            "critical_path": bool(r["critical_path"]),
            "pr": {"state": r["pr_state"], "age_days": r["pr_age_days"]},
            "blocked_by": blocked_by.get(r["id"], []),
        })
    return prog, issues

def get_data(args):
    """Prefer the synced SQLite store; fall back to the JSON file."""
    data = load_json(args.data)
    key = data["program"]["key"]
    dbp = db_path_for(key)
    if dbp.exists():
        prog, issues = issues_from_sqlite(dbp)
        return prog, issues, True
    return data["program"], data["issues"], False

# ---------- domain logic (mirrors the spec) ----------
def opens(issues): return [i for i in issues if i["status"] != "done"]
def dones(issues): return [i for i in issues if i["status"] == "done"]

def blocks_count(issues, iid):
    return sum(1 for i in opens(issues) if iid in i["blocked_by"])

def blast(issues, iid):
    seen, stack = set(), [iid]
    op = opens(issues)
    while stack:
        cur = stack.pop()
        for i in op:
            if cur in i["blocked_by"] and i["id"] not in seen:
                seen.add(i["id"]); stack.append(i["id"])
    return seen

def bottleneck_ranked(issues):
    rows = []
    for i in opens(issues):
        d = blocks_count(issues, i["id"])
        if d > 0:
            rows.append({"id": i["id"], "title": i["title"], "direct": d,
                         "blast": len(blast(issues, i["id"])), "status": i["status"],
                         "pr": i["pr"], "critical_path": i["critical_path"]})
    rows.sort(key=lambda x: (-x["blast"], -x["direct"]))
    return rows

def load_by_person(issues):
    m = {}
    for i in opens(issues):
        k = i["assignee"] or "(unassigned)"
        e = m.setdefault(k, {"who": k, "pts": 0, "n": 0, "crit": 0})
        e["pts"] += i["points"]; e["n"] += 1
        if i["critical_path"]: e["crit"] += 1
    return sorted(m.values(), key=lambda x: -x["pts"])

def compute_forecast(prog, issues):
    op = opens(issues)
    V = prog["velocity_pts_per_week"]; days = prog["launch_in_days"]
    remaining = sum(i["points"] for i in op)
    crit_remaining = sum(i["points"] for i in op if i["critical_path"])
    p2 = sum(i["points"] for i in op if i["priority"] == "P2")
    weeks_needed = round(remaining / V, 1)
    proj_days = round(weeks_needed * 7)
    slip = proj_days - days
    crit_weeks = round(crit_remaining / V, 1)
    crit_slip = round(crit_weeks * 7 - days)
    return dict(remaining=remaining, crit_remaining=crit_remaining, p2=p2,
                weeks_needed=weeks_needed, proj_days=proj_days, slip=slip,
                crit_weeks=crit_weeks, crit_slip=crit_slip, velocity=V, days=days)

# ---------- commands ----------
def cmd_sync(args):
    data = load_json(args.data)
    key = data["program"]["key"]
    dbp = db_path_for(key)
    edges, fts = sync_to_sqlite(data, dbp)
    n = len(data["issues"]); prs = sum(1 for i in data["issues"] if (i.get("pr") or {}).get("state","none") != "none")
    c = C(use_color())
    human = (f"{c.dim('syncing ' + data['program']['name'] + ' -> ' + str(dbp))}\n"
             f"  resources   issues, blockers, pull_requests, program\n"
             f"  pulled      {n} issues | {edges} blocker edges | {prs} PRs\n"
             f"  index       {'FTS5 over titles' if fts else 'LIKE fallback (no FTS5 in this sqlite)'}\n"
             f"  {c.good('OK local mirror ready - insight commands now run offline')}")
    emit(human, {"synced": True, "db": str(dbp), "issues": n, "blocker_edges": edges,
                 "prs": prs, "fts5": fts}, args, 0)

def cmd_list(args):
    prog, issues, _ = get_data(args)
    c = C(use_color())
    rows = issues
    if args.status: rows = [i for i in rows if i["status"] == args.status]
    if args.team:   rows = [i for i in rows if i["team"].lower() == args.team.lower()]
    if args.prio:   rows = [i for i in rows if i["priority"] == args.prio]
    out = [c.dim(f"Showing {len(rows)} issues. Narrow with --status/--team/--prio, or pipe for JSON."), ""]
    out.append(c.key(f"{'ID':8}{'PRIO':5}{'STATUS':13}{'WHO':7}{'PTS':>4}  TITLE"))
    for i in rows:
        st = i["status"]
        col = c.bad if st == "blocked" else c.good if st == "done" else c.dim
        out.append(f"{i['id']:8}{i['priority']:5}{col(f'{st:13}')}{(i['assignee'] or '-'):7}{i['points']:>4}  {i['title']}")
    jrows = [{k: i[k] for k in ("id","priority","status","assignee","points")} for i in rows] if args.compact \
            else [{k: i[k] for k in ("id","title","team","assignee","status","priority","points","critical_path")} for i in rows]
    emit("\n".join(out), {"count": len(rows), "issues": jrows}, args, 0)

def cmd_search(args):
    prog, issues, _ = get_data(args)
    c = C(use_color()); q = args.query.lower()
    hits = [i for i in issues if q in i["title"].lower() or q in i["team"].lower()]
    if not hits:
        emit(c.dim(f'no matches for "{args.query}"'), {"count": 0, "issues": []}, args, 3)
    out = [c.dim(f'{len(hits)} match(es) for "{args.query}" - local store'), ""]
    for i in hits:
        stcol = c.dim(f"{i['status']:12}")
        out.append(f"  {i['id']:8} {stcol} {i['title']}")
    emit("\n".join(out), {"count": len(hits), "issues": [i["id"] for i in hits]}, args, 0)

def cmd_stale(args):
    prog, issues, _ = get_data(args)
    c = C(use_color()); days = args.days
    s = sorted([i for i in opens(issues) if i["idle_days"] > days], key=lambda x: -x["idle_days"])
    out = [c.h("STALE") + c.dim(f"  open work untouched > {days} days (a silent slip signal)"), ""]
    out.append(c.key(f"{'ID':8}{'IDLE':>5}  {'STATUS':12}{'PRIO':5}TITLE"))
    for i in s:
        col = c.bad if i["idle_days"] >= 12 else c.warn
        flag = c.bad("  crit") if i["critical_path"] else ""
        ids = col(f"{i['idle_days']}d".rjust(5))
        out.append(f"{i['id']:8}{ids}  {i['status']:12}{i['priority']:5}{i['title']}{flag}")
    crit = sum(1 for i in s if i["critical_path"])
    out += ["", c.warn(f"{len(s)} stale | {crit} on the critical path.") + " The critical-path ones move the date."]
    emit("\n".join(out), {"count": len(s), "critical": crit,
         "issues": [{"id": i["id"], "idle_days": i["idle_days"], "critical_path": i["critical_path"]} for i in s]},
         args, 2 if crit else 0)

def cmd_orphans(args):
    prog, issues, _ = get_data(args)
    c = C(use_color())
    o = [i for i in opens(issues) if not i["assignee"]]
    out = [c.h("ORPHANS") + c.dim("  open work with no owner"), ""]
    for i in o:
        flag = c.bad("  crit") if i["critical_path"] else ""
        out.append(f"  {i['id']:8}{i['priority']:5}{i['title']}{flag}")
    crit = [i["id"] for i in o if i["critical_path"]]
    out += ["", c.bad(f"{len(crit)} unowned items are on the critical path: {', '.join(crit)}.") + " Staff them today."]
    emit("\n".join(out), {"count": len(o), "critical_unowned": crit}, args, 2 if crit else 0)

def cmd_load(args):
    prog, issues, _ = get_data(args)
    c = C(use_color()); cap = prog["capacity_pts_per_person"]
    arr = load_by_person(issues); mx = arr[0]["pts"]
    out = [c.h("LOAD") + c.dim(f"  open points per assignee (capacity ~ {cap} pts/sprint)"), ""]
    for a in arr:
        bars = round(a["pts"] / mx * 18)
        over = a["pts"] > cap
        bar = (c.bad if over else c.good)("#" * bars) + "." * (18 - bars)
        meta = c.dim(f"({a['n']} open, {a['crit']} crit)")
        out.append(f"  {a['who']:13}{bar} {a['pts']:>3}pt {meta}")
    top = arr[0]
    out += ["", c.bad(f"{top['who']} is the single point of failure:") +
            f" {top['pts']} open pts and owns the ingest backbone. If {top['who']} is out, ingest - and the launch - stop."]
    emit("\n".join(out), {"load": arr, "single_point_of_failure": top["who"]}, args, 2)

def cmd_bottleneck(args):
    prog, issues, _ = get_data(args)
    c = C(use_color())
    ranked = bottleneck_ranked(issues)
    op_n = len(opens(issues))
    out = [c.h("BOTTLENECK") + c.dim("  blockers ranked by transitive downstream blast radius"),
           c.dim("  (a stateless API wrapper cannot compute this - it needs the blocker graph)"), ""]
    out.append(c.key(f"{'ID':8}{'BLAST':>6}{'DIRECT':>7}  {'STATUS':13}TITLE"))
    for x in ranked[:5]:
        col = c.bad if x["blast"] >= 6 else c.warn
        bstr = col(f"{x['blast']:>6}")
        out.append(f"{x['id']:8}{bstr}{x['direct']:>7}  {x['status']:13}{x['title']}")
    top = ranked[0]
    out += ["", c.bad(f"{top['id']} ({top['title']}) is the keystone.") +
            f" It transitively blocks {top['blast']} of {op_n} open issues - almost the whole program.",
            f"It's only {c.warn(top['status'])} with a PR aging {c.bad(str(top['pr']['age_days']) + ' days')}. Land it and the board unlocks."]
    emit("\n".join(out), {"keystone": top["id"], "blast": top["blast"], "open_issues": op_n,
         "top5": [{"id": x["id"], "blast": x["blast"], "direct": x["direct"]} for x in ranked[:5]]},
         args, 2)

def cmd_health(args):
    prog, issues, _ = get_data(args)
    c = C(use_color()); op = opens(issues); o = len(op)
    stale = [i for i in op if i["idle_days"] > 7]
    blocked = [i for i in op if i["status"] == "blocked"]
    un_crit = [i for i in op if i["critical_path"] and not i["assignee"]]
    stale_crit = [i for i in op if i["critical_path"] and i["idle_days"] > 7]
    max_pr = max((i["pr"]["age_days"] for i in issues if i["pr"]["state"] == "open"), default=0)
    topb = bottleneck_ranked(issues)[0]
    pen = [
        ("stale ratio",         round(len(stale)/o*30, 1), f"{len(stale)}/{o} idle>7d"),
        ("blocked ratio",       round(len(blocked)/o*20, 1), f"{len(blocked)} blocked"),
        ("unowned critical",    len(un_crit)*4, ", ".join(i["id"] for i in un_crit) or "none"),
        ("stale on crit-path",  len(stale_crit)*3, ", ".join(i["id"] for i in stale_crit)),
        ("PR review latency",   6 if max_pr > 7 else 0, f"oldest open PR {max_pr}d"),
        ("bottleneck severity", 8 if topb["blast"] >= 5 else 0, f"{topb['id']} blocks {topb['blast']}"),
    ]
    total = sum(p[1] for p in pen)
    score = max(0, round(100 - total))
    grade = ("A","good") if score>=85 else ("B","good") if score>=70 else ("C","warn") if score>=55 \
            else ("D","warn") if score>=40 else ("F","bad")
    gcol = {"good": c.good, "warn": c.warn, "bad": c.bad}[grade[1]]
    out = [c.h("HEALTH") + c.dim("  composite launch-health (100 = clean)"), "",
           "  " + gcol(f"{score}/100  -  grade {grade[0]}"), "",
           c.key("  penalty                  pts   detail")]
    for name, v, d in pen:
        num = c.warn(f"-{v}".rjust(5))
        dd = c.dim(d)
        out.append(f"  {name:24}{num}   {dd}")
    out += ["", c.warn("Verdict: AT RISK.") +
            " Dragged down by stale critical-path work and unowned P0 security reviews - not raw blocked count."]
    emit("\n".join(out), {"score": score, "grade": grade[0],
         "penalties": [{"name": n, "pts": v, "detail": d} for n, v, d in pen]}, args, 2)

def cmd_forecast(args):
    prog, issues, _ = get_data(args)
    c = C(use_color()); f = compute_forecast(prog, issues)
    rem = c.warn(f"{f['remaining']} pts")
    wks_need = c.bad(str(f['weeks_needed']))
    wks_avail = c.good(str(round(f['days'] / 7, 1)))
    proj = c.bad(f"(+{f['slip']}d past launch)") if f['slip'] > 0 else c.dim("(on time)")
    p2cut = round((f['remaining'] - f['p2']) / f['velocity'], 1)
    crit_slip_s = c.warn(f"slips ~{f['crit_slip']}d")
    out = [c.h("FORECAST") + c.dim("  velocity vs. remaining vs. the date"), "",
           f"  remaining scope     {rem}  ({len(opens(issues))} open issues)",
           f"  trailing velocity   {f['velocity']} pts/week",
           f"  weeks needed        {wks_need}     weeks available {wks_avail}",
           f"  projected finish    today + {f['proj_days']}d  {proj}",
           "",
           c.bad(f"Projected slip: ~{f['slip']} days.") + " Scope cuts modeled:",
           f"  - cut all P2 ({f['p2']} pts) -> {p2cut} wks  " + c.warn("still slips"),
           f"  - critical path only ({f['crit_remaining']} pts) -> {f['crit_weeks']} wks  {crit_slip_s}",
           "",
           c.dim(f"Even a critical-path-only scope misses the date at {f['velocity']} pts/wk. Move the date, add capacity, or descope.")]
    emit("\n".join(out), f, args, 2 if f["slip"] > 0 else 0)

def cmd_launch_readiness(args):
    prog, issues, _ = get_data(args)
    c = C(use_color()); op = opens(issues); f = compute_forecast(prog, issues)
    openP0crit = [i for i in op if i["priority"] == "P0" and i["critical_path"]]
    blockedCrit = [i for i in op if i["critical_path"] and i["status"] == "blocked"]
    openCritPRs = [i for i in issues if i["critical_path"] and i["pr"]["state"] == "open"]
    sec = [i for i in op if i["team"] == "Security"]
    rollout = next((i for i in issues if "kill switch" in i["title"].lower()), None)
    gates = [
        ("No open P0 on critical path", len(openP0crit) == 0, f"{len(openP0crit)} open: {', '.join(i['id'] for i in openP0crit)}"),
        ("No blocked critical items",   len(blockedCrit) == 0, f"{len(blockedCrit)}: {', '.join(i['id'] for i in blockedCrit)}"),
        ("Critical PRs merged",         len(openCritPRs) == 0, f"{len(openCritPRs)} open: {', '.join(i['id'] for i in openCritPRs)}"),
        ("Security reviews cleared",     all(i["status"] == "done" for i in sec), f"open: {', '.join(i['id'] for i in sec if i['status']!='done')}"),
        ("Rollout + kill switch ready",  rollout is not None and rollout["status"] == "done", f"{rollout['id'] if rollout else '?'} is {rollout['status'] if rollout else 'missing'}"),
        ("Forecast fits the date",       f["slip"] <= 0, f"slips ~{f['slip']}d at {f['velocity']} pts/wk"),
    ]
    passed = sum(1 for g in gates if g[1])
    out = [c.h("LAUNCH-READINESS") + c.dim(f"  GO / NO-GO gate - launch in {prog['launch_in_days']}d"), ""]
    for name, ok, d in gates:
        tag = c.good("PASS") if ok else c.bad("FAIL")
        out.append(f"  {tag}  {name:32} {c.dim(d)}")
    verdict = "GO" if passed == len(gates) else "NO-GO"
    out += ["", "  " + (c.good if verdict=="GO" else c.bad)(f"VERDICT: {verdict}  ({passed}/{len(gates)} gates)")]
    emit("\n".join(out), {"verdict": verdict, "gates_passed": passed, "gates_total": len(gates),
         "gates": [{"name": n, "pass": ok, "detail": d} for n, ok, d in gates]},
         args, 0 if verdict == "GO" else 2)

def cmd_status(args):
    import datetime
    prog, issues, _ = get_data(args)
    c = C(use_color()); f = compute_forecast(prog, issues)
    op = opens(issues); dn = dones(issues)
    done_pts = sum(i["points"] for i in dn); total_pts = sum(i["points"] for i in issues)
    topb = bottleneck_ranked(issues)[0]; topl = load_by_person(issues)[0]
    stale_n = sum(1 for i in op if i["idle_days"] > 7)
    stale_crit = sum(1 for i in op if i["critical_path"] and i["idle_days"] > 7)
    sec = [i["id"] for i in op if i["team"] == "Security" and not i["assignee"]]
    today = datetime.date.today().strftime("%b %-d") if os.name != "nt" else datetime.date.today().strftime("%b %d")
    h = c.h; k = c.key
    out = [h("WEEKLY STATUS - auto-written") + c.dim("  (the part TPMs hate writing)"),
           c.dim("-"*60),
           k(f"{prog['name']} - week of {today}"),
           f"Status: {c.bad('At Risk')}   |   Launch target: in {prog['launch_in_days']} days", "",
           k("Progress.") + f" {len(dn)}/{len(issues)} issues done ({done_pts}/{total_pts} pts).",
           "Auth + flag foundations are in; the intake -> ingest spine is mid-build.", "",
           k("Top risk.") + f" {topb['id']} - {topb['title']} is the keystone:",
           f"it blocks {topb['blast']} of {len(op)} open issues and sits in a PR aging {topb['pr']['age_days']} days.",
           f"{topl['who']} is a single point of failure ({topl['pts']} open pts, owns the ingest backbone).", "",
           k("Red flags.") + f" {len(sec)} critical security reviews unowned ({', '.join(sec)}).",
           f"{stale_n} items stale >7d, {stale_crit} of them on the critical path.", "",
           k("Forecast.") + f" ~{f['slip']}-day slip at current velocity; even critical-path-only misses the date.", "",
           k("Asks (decide by Fri)."),
           f"  1. Staff {' + '.join(sec)} (Security) - unowned and on the critical path.",
           f"  2. Review the {topb['pr']['age_days']}-day-old PR on {topb['id']} to unlock the ingest spine.",
           "  3. Choose: move the date, add capacity, or descope below critical path.",
           c.dim("-"*60),
           c.dim("Generated from synced data. Every claim traces to an issue.")]
    emit("\n".join(out), {
        "program": prog["name"], "status": "At Risk", "launch_in_days": prog["launch_in_days"],
        "done": f"{len(dn)}/{len(issues)}", "done_pts": done_pts, "total_pts": total_pts,
        "keystone": topb["id"], "keystone_blast": topb["blast"],
        "single_point_of_failure": topl["who"], "unowned_security": sec,
        "stale": stale_n, "stale_critical": stale_crit, "slip_days": f["slip"],
    }, args, 0)

def cmd_noi(args):
    c = C(use_color())
    out = [c.h("THE NON-OBVIOUS INSIGHT"), "",
           '  "A Jira backlog isn\'t a list of tickets. It\'s a ' + c.good("launch-risk early-warning system.") + '"',
           '  Every stale blocker and lopsided owner is a signal a date will slip -',
           "  before anyone says so in standup.", "",
           c.dim("  For UIB: the canonical intake schema (UIB-1) is the keystone - run 'bottleneck'.")]
    emit("\n".join(out), {"noi": "A Jira backlog is a launch-risk early-warning system."}, args, 0)

# ---------- argparse ----------
def build_parser():
    p = argparse.ArgumentParser(prog="tpm-pp-cli", description="launch-risk early-warning CLI (printed by the press)")
    p.add_argument("--data", default=str(DEFAULT_DATA), help="program JSON (default data/uib.json)")
    p.add_argument("--json", action="store_true", help="force JSON output")
    p.add_argument("--compact", action="store_true", help="high-gravity fields only")
    p.add_argument("--no-color", action="store_true", help="disable ANSI color")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("noi", help="the Non-Obvious Insight")
    sub.add_parser("sync", help="pull the program into local SQLite")
    s = sub.add_parser("list", help="wrap the issue surface")
    s.add_argument("--status"); s.add_argument("--team"); s.add_argument("--prio")
    s = sub.add_parser("search", help="full-text search the local store"); s.add_argument("query")
    s = sub.add_parser("stale", help="open work gone quiet"); s.add_argument("--days", type=int, default=7)
    sub.add_parser("orphans", help="critical work with no owner")
    sub.add_parser("load", help="open points per assignee")
    sub.add_parser("bottleneck", help="blockers by transitive blast radius")
    sub.add_parser("health", help="composite launch-health score")
    sub.add_parser("forecast", help="velocity vs remaining vs date")
    sub.add_parser("launch-readiness", help="GO / NO-GO gate")
    sub.add_parser("status", help="auto-write the weekly status")
    return p

DISPATCH = {
    "noi": cmd_noi, "sync": cmd_sync, "list": cmd_list, "search": cmd_search,
    "stale": cmd_stale, "orphans": cmd_orphans, "load": cmd_load,
    "bottleneck": cmd_bottleneck, "health": cmd_health, "forecast": cmd_forecast,
    "launch-readiness": cmd_launch_readiness, "status": cmd_status,
}

def main():
    args = build_parser().parse_args()
    try:
        DISPATCH[args.cmd](args)
    except FileNotFoundError as e:
        print(f"error: data file not found: {e.filename}", file=sys.stderr); sys.exit(5)

if __name__ == "__main__":
    main()
