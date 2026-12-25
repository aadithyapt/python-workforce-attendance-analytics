from pathlib import Path
import csv
from collections import defaultdict
ROOT = Path(__file__).resolve().parent
stats = defaultdict(lambda: {"records": 0, "absent_days": 0, "scheduled_hours": 0.0, "regular_hours": 0.0, "overtime_hours": 0.0})
with (ROOT / "attendance.csv").open(newline="") as f:
    for row in csv.DictReader(f):
        s = stats[row["department"]]
        s["records"] += 1
        s["absent_days"] += int(row["absent"])
        for key in ("scheduled_hours", "regular_hours", "overtime_hours"):
            s[key] += float(row[key])
out = ROOT / "department_report.csv"
fields = ["department","records","absent_days","scheduled_hours","regular_hours","overtime_hours","absence_rate","coverage_rate"]
with out.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    for dept, s in sorted(stats.items()):
        writer.writerow({"department":dept, **s, "absence_rate":round(s["absent_days"]/s["records"],4), "coverage_rate":round(s["regular_hours"]/s["scheduled_hours"],4) if s["scheduled_hours"] else ""})
print(f"Wrote {len(stats)} departments to {out.name}")
