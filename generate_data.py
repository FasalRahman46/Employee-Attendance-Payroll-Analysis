from pathlib import Path
import numpy as np
import pandas as pd
BASE=Path(__file__).resolve().parent; RAW=BASE/'data/raw'
def generate():
    RAW.mkdir(parents=True,exist_ok=True); rng=np.random.default_rng(47)
    depts=['Finance','Operations','IT','Sales','HR']; employees=pd.DataFrame([dict(employee_id=f'E{i+1:03}',department=depts[i%5],monthly_salary=int(rng.integers(40,121))*100,work_location=['Dubai','Sharjah'][i%2]) for i in range(60)])
    dates=pd.bdate_range('2025-01-01','2025-12-31'); rows=[]
    for e in employees.itertuples():
        for d in dates:
            status=rng.choice(['Present','Absent','Paid Leave'],p=[.91,.04,.05]); overtime=int(rng.choice([0,0,0,1,2,3])) if status=='Present' else 0; late=int(rng.choice([0,0,0,5,10,20,30])) if status=='Present' else 0
            rows.append(dict(employee_id=e.employee_id,date=d.date().isoformat(),status=status,overtime_hours=overtime,late_minutes=late))
    attendance=pd.DataFrame(rows); bad=attendance.iloc[0].copy(); bad['employee_id']='UNKNOWN'; attendance=pd.concat([attendance,attendance.iloc[:15],pd.DataFrame([bad])],ignore_index=True); attendance.loc[3,'status']=' present '
    employees.to_csv(RAW/'employees.csv',index=False); attendance.to_csv(RAW/'attendance.csv',index=False)
if __name__=='__main__': generate()
