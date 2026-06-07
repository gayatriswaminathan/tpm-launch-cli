#!/usr/bin/env python3
"""
import_jira_csv.py - turn a Jira CSV export into tpm-pp-cli's data JSON.

This is the "no live API needed" path. Export your board/filter from Jira
(Issues -> ... -> Export -> Export Excel CSV / Export CSV all fields), then:

    python3 import_jira_csv.py jira-export.csv \
        --name "Unified Intake Backlog" --key UIB \
        --launch-in-days 21 --velocity 14 \
        --out data/uib.json

Then run the CLI exactly as before:

    python3 tpm_pp_cli.py sync
    python3 tpm_pp_cli.py bottleneck

Jira CSV columns vary by site. This maps the common ones and lets you override
with flags. Fields the CLI wants but a basic export lacks (critical_path, PR
state) are derived where possible and otherwise defaulted - override by adding
a label or a column and pointing the matching flag at it.
"""
import argparse, csv, json, sys, datetime, re

def pick(row, *names):
    """First non-empty value among candidate column names (case-insensitive)."""
    lower = {k.lower(): k for k in row.keys()}
    for n in names:
        k = lower.get(n.lower())
        if k and row.get(k, "").strip():
            return row[k].strip()
    return ""

def pick_all(row, name):
    """Jira repeats columns (e.g. several 'Outward issue link (Blocks)'). Collect all."""
    vals = []
    for k, v in row.items():
        if k and k.lower().startswith(name.lower()) and v and v.strip():
            vals.append(v.strip())
    return vals

def days_since(date_str):
    if not date_str:
        return 0
    for fmt in ("%d/%b/%y %I:%M %p", "%Y-%m-%d %H:%M", "%Y-%m-%d", "%d/%b/%y", "%m/%d/%Y %H:%M"):
        try:
            d = datetime.datetime.strptime(date_str, fmt)
            return max(0, (datetime.datetime.now() - d).days)
        except ValueError:
            continue
    return 0

def norm_status(s):
    s = s.lower()
    if s in ("done", "closed", "resolved"): return "done"
    if "review" in s: return "in-review"
    if "block" in s: return "blocked"
    if "progress" in s or "doing" in s: return "in-progress"
    return "backlog"

def main():
    ap = argparse.ArgumentParser(description="Jira CSV -> tpm-pp-cli data JSON")
    ap.add_argument("csv_file")
    ap.add_argument("--name", default="My Program")
    ap.add_argument("--key", default="PROG")
    ap.add_argument("--launch-in-days", type=int, default=21)
    ap.add_argument("--velocity", type=int, default=14, help="pts/week")
    ap.add_argument("--capacity", type=int, default=10, help="pts/person/sprint")
    ap.add_argument("--points-field", default="Custom field (Story Points)",
                    help="column holding story points")
    ap.add_argument("--critical-label", default="critical-path",
                    help="a Jira label that marks an issue on the critical path")
    ap.add_argument("--out", default="data/imported.json")
    a = ap.parse_args()

    issues = []
    with open(a.csv_file, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            key = pick(row, "Issue key", "Key")
            if not key:
                continue
            labels = " ".join(pick_all(row, "Labels")).lower()
            pts_raw = pick(row, a.points_field, "Story Points", "Story point estimate")
            try:
                pts = int(float(pts_raw)) if pts_raw else 1
            except ValueError:
                pts = 1
            # blocker links: Jira labels these "Inward/Outward issue link (Blocks)" etc.
            blocked_by = []
            for col in ("Outward issue link (is blocked by)",
                        "Inward issue link (is blocked by)",
                        "Inward issue link (Blocks)"):
                for v in pick_all(row, col):
                    m = re.search(r"[A-Z][A-Z0-9]+-\d+", v)
                    if m:
                        blocked_by.append(m.group(0))
            issues.append({
                "id": key,
                "title": pick(row, "Summary") or key,
                "team": pick(row, "Component/s", "Components", "Team") or "Unassigned",
                "assignee": pick(row, "Assignee") or None,
                "status": norm_status(pick(row, "Status")),
                "priority": (pick(row, "Priority") or "P2").replace("Highest", "P0")
                              .replace("High", "P0").replace("Medium", "P1").replace("Low", "P2"),
                "points": pts,
                "age_days": days_since(pick(row, "Created")),
                "idle_days": days_since(pick(row, "Updated")),
                "blocked_by": sorted(set(blocked_by)),
                "critical_path": a.critical_label.lower() in labels,
                "pr": {"state": "none", "age_days": 0},
            })

    data = {
        "program": {
            "name": a.name, "key": a.key,
            "launch_in_days": a.launch_in_days,
            "velocity_pts_per_week": a.velocity,
            "capacity_pts_per_person": a.capacity,
            "note": f"Imported from {a.csv_file}",
        },
        "issues": issues,
    }
    with open(a.out, "w") as fh:
        json.dump(data, fh, indent=2)
    crit = sum(1 for i in issues if i["critical_path"])
    print(f"Wrote {len(issues)} issues to {a.out} ({crit} on critical path).")
    if crit == 0:
        print(f"  Tip: no issues had the '{a.critical_label}' label, so launch-readiness/"
              f"bottleneck critical-path checks will be empty. Add the label in Jira or pass --critical-label.")

if __name__ == "__main__":
    main()
