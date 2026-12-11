# Power BI build guide
Import `data/clean/payroll.csv` as Payroll, `data/clean/attendance.csv` as Attendance and `data/clean/employees.csv` as Employees. Use Employees[employee_id] as the one side of one-to-many relationships to the facts. Add a month dimension (unique YYYY-MM values) to filter both facts. Keep facts separate to avoid duplicating payroll. Treat money as Fixed decimal, dates as Date, and rates as percentages.

## DAX measures (Payroll grain)
```dax
Headcount = DISTINCTCOUNT(Payroll[employee_id])
Scheduled Days = SUM(Payroll[scheduled_days])
Present Days = SUM(Payroll[present_days])
Absent Days = SUM(Payroll[absent_days])
Attendance Rate = DIVIDE([Present Days], [Scheduled Days])
Absence Rate = DIVIDE([Absent Days], [Scheduled Days])
Overtime Hours = SUM(Payroll[overtime_hours])
Gross Payroll = SUM(Payroll[gross_pay])
Overtime Pay = SUM(Payroll[overtime_pay])
```

Cards: headcount, attendance rate, absence rate, gross payroll. Charts: monthly gross payroll, department payroll, attendance mix and overtime; filters for month and department. Employee-month drill-down table. Reconcile unfiltered values to `outputs/metrics.json`. Do not average department percentages; divide aggregated counts. Save the report as PBIX in Power BI Desktop. A native PBIX is not supplied.
