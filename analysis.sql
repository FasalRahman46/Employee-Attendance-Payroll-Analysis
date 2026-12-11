-- Gross pay follows a fictional demo policy, not statutory payroll.
DROP VIEW IF EXISTS monthly;
CREATE VIEW monthly AS SELECT month, SUM(scheduled_days) scheduled_days, SUM(present_days) present_days, SUM(absent_days) absent_days, ROUND(100.0*SUM(absent_days)/NULLIF(SUM(scheduled_days),0),2) absence_pct, SUM(overtime_hours) overtime_hours, ROUND(SUM(gross_pay),2) gross_pay FROM payroll GROUP BY month ORDER BY month;
DROP VIEW IF EXISTS department;
CREATE VIEW department AS SELECT department, COUNT(DISTINCT employee_id) headcount, ROUND(SUM(gross_pay),2) gross_pay, ROUND(SUM(overtime_pay),2) overtime_pay, ROUND(SUM(absence_deduction),2) absence_deduction FROM payroll GROUP BY department ORDER BY gross_pay DESC;
DROP VIEW IF EXISTS attendance_by_department;
CREATE VIEW attendance_by_department AS SELECT department, SUM(present) present_days,SUM(absent) absent_days,SUM(paid_leave) paid_leave_days, ROUND(100.0*SUM(absent)/COUNT(*),2) absence_pct,SUM(overtime_hours) overtime_hours FROM attendance GROUP BY department ORDER BY absence_pct DESC;
DROP VIEW IF EXISTS payroll_by_employee;
CREATE VIEW payroll_by_employee AS SELECT employee_id, department, ROUND(SUM(gross_pay),2) annual_gross_pay, SUM(overtime_hours) overtime_hours FROM payroll GROUP BY employee_id,department ORDER BY employee_id;
