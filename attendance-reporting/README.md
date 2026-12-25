# Attendance reporting automation

I demonstrate how to automate departmental attendance reporting using Python's standard library. The included data is synthetic. The script groups shift records, calculates absence rate and regular-hours coverage, and exports a management-ready CSV.

![Data-derived interactive dashboard design](report_preview.png)

**[Explore the interactive dashboard](dashboard.html)** — download the HTML file and open it in a browser. Use the filter and Reset button to explore the calculated views offline.

[Source dataset](attendance.csv) | [Python script](report.py) | [Generated report](department_report.csv)

Run `python report.py` from this folder. No external dependencies are needed. Absence rate is absent records divided by scheduled records; coverage is recorded regular hours divided by scheduled hours. Overtime is shown separately.
