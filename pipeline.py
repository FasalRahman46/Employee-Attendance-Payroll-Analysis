from pathlib import Path
import sqlite3, json
import pandas as pd
BASE=Path(__file__).resolve().parent
RAW=BASE/'data'/'raw'; CLEAN=BASE/'data'/'clean'; OUT=BASE/'outputs'
for folder in (RAW,CLEAN,OUT): folder.mkdir(parents=True,exist_ok=True)
def load(name): return pd.read_csv(RAW/f'{name}.csv')
def write(df,name): df.to_csv(CLEAN/f'{name}.csv',index=False)
def export(df,name): df.to_csv(OUT/f'{name}.csv',index=False)
def persist(tables):
    with sqlite3.connect(OUT/'analytics.sqlite') as db:
        for name,df in tables.items(): df.to_sql(name,db,if_exists='replace',index=False)
        db.executescript((BASE/'analysis.sql').read_text())
def audit(raw,clean,rejected,duplicates):
    assert raw==clean+rejected+duplicates
    return dict(input_rows=raw,accepted=clean,rejected=rejected,duplicates_removed=duplicates)

def run():
    employees=load('employees'); raw=load('attendance'); a=raw.copy(); assert employees.employee_id.is_unique and employees.monthly_salary.gt(0).all()
    a['date']=pd.to_datetime(a.date,errors='coerce'); a['status']=a.status.str.strip().str.title(); dup=a.duplicated(['employee_id','date']); a=a.loc[~dup].copy()
    valid=a.employee_id.isin(employees.employee_id)&a.date.notna()&a.date.dt.weekday.lt(5)&a.status.isin(['Present','Absent','Paid Leave'])&a.overtime_hours.between(0,3)&a.late_minutes.between(0,60)&((a.status=='Present')|((a.overtime_hours==0)&(a.late_minutes==0)))
    rejected=a.loc[~valid]; a=a.loc[valid].merge(employees,on='employee_id',validate='many_to_one'); a['month']=a.date.dt.strftime('%Y-%m'); a['date']=a.date.dt.strftime('%Y-%m-%d'); a['present']=(a.status=='Present').astype(int); a['absent']=(a.status=='Absent').astype(int); a['paid_leave']=(a.status=='Paid Leave').astype(int); a['late']=(a.late_minutes>0).astype(int)
    p=a.groupby(['employee_id','department','work_location','month','monthly_salary'],as_index=False).agg(scheduled_days=('date','size'),present_days=('present','sum'),absent_days=('absent','sum'),paid_leave_days=('paid_leave','sum'),overtime_hours=('overtime_hours','sum'),late_days=('late','sum'))
    # Fictional policy: 8 scheduled hours/day; paid leave paid; absence deduction; 1.25x overtime. Not UAE labour law.
    p['absence_deduction']=(p.monthly_salary*p.absent_days/p.scheduled_days).round(2); p['overtime_pay']=(p.monthly_salary/(p.scheduled_days*8)*1.25*p.overtime_hours).round(2); p['gross_pay']=(p.monthly_salary-p.absence_deduction+p.overtime_pay).round(2)
    for name,df in [('attendance',a),('employees',employees),('payroll',p)]: write(df,name)
    export(rejected,'rejected_attendance'); (OUT/'quality.json').write_text(json.dumps(audit(len(raw),len(a),len(rejected),int(dup.sum())),indent=2)); persist({'attendance':a,'employees':employees,'payroll':p})
    with sqlite3.connect(OUT/'analytics.sqlite') as db:
        for name in ['monthly','department','attendance_by_department','payroll_by_employee']: export(pd.read_sql_query(f'SELECT * FROM {name}',db),name)
    metrics=dict(employees=len(employees),scheduled_days=len(a),present_days=int(a.present.sum()),absent_days=int(a.absent.sum()),paid_leave_days=int(a.paid_leave.sum()),attendance_pct=round(a.present.mean()*100,2),absence_pct=round(a.absent.mean()*100,2),overtime_hours=int(a.overtime_hours.sum()),gross_pay=round(float(p.gross_pay.sum()),2),overtime_pay=round(float(p.overtime_pay.sum()),2)); (OUT/'metrics.json').write_text(json.dumps(metrics,indent=2)); print(json.dumps(metrics,indent=2)); return metrics
if __name__=='__main__': run()
