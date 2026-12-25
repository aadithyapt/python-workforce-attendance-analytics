# Attendance reporting automation

I demonstrate how to automate departmental attendance reporting using Python's standard library. The included data is synthetic. The script groups shift records, calculates absence rate and regular-hours coverage, and exports a management-ready CSV.

![Computed report preview](report_preview.png)

[Source dataset](attendance.csv) | [Python script](report.py) | [Generated report](department_report.csv)

Run `python report.py` from this folder. No external dependencies are needed. Absence rate is absent records divided by scheduled records; coverage is recorded regular hours divided by scheduled hours. Overtime is shown separately.
