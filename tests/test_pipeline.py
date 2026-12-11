import json, sqlite3
from pathlib import Path
import pandas as pd
BASE=Path(__file__).resolve().parents[1]
def test_quality_reconciliation():
    q=json.loads((BASE/'outputs/quality.json').read_text()); assert q['input_rows']==q['accepted']+q['rejected']+q['duplicates_removed']; assert q['duplicates_removed']==15 and q['rejected']==1
def test_attendance_grain():
    a=pd.read_csv(BASE/'data/clean/attendance.csv'); assert not a.duplicated(['employee_id','date']).any(); assert ((a.present+a.absent+a.paid_leave)==1).all(); assert (a.loc[a.present==0,'overtime_hours']==0).all()
def test_payroll_formula():
    p=pd.read_csv(BASE/'data/clean/payroll.csv'); assert len(p)==720; assert ((p.present_days+p.absent_days+p.paid_leave_days)==p.scheduled_days).all(); assert ((p.monthly_salary-p.absence_deduction+p.overtime_pay-p.gross_pay).abs()<.011).all()
def test_sql_ties_to_python():
    m=json.loads((BASE/'outputs/metrics.json').read_text()); db=sqlite3.connect(BASE/'outputs/analytics.sqlite'); assert abs(db.execute('SELECT SUM(gross_pay) FROM monthly').fetchone()[0]-m['gross_pay'])<.01; assert db.execute('SELECT SUM(headcount) FROM department').fetchone()[0]==60; db.close()
