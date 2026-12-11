from pathlib import Path
import pandas as pd
import streamlit as st
BASE=Path(__file__).resolve().parent
st.set_page_config(page_title='Workforce Analytics',layout='wide'); st.title('Workforce | Attendance & Payroll'); st.caption('Fasal Rahman P • Synthetic employee IDs and fictional payroll policy • AED • 2025')
p=pd.read_csv(BASE/'data/clean/payroll.csv'); deps=st.sidebar.multiselect('Department',sorted(p.department.unique()),default=sorted(p.department.unique())); months=st.sidebar.multiselect('Month',sorted(p.month.unique()),default=sorted(p.month.unique())); p=p[p.department.isin(deps)&p.month.isin(months)]
scheduled=p.scheduled_days.sum(); a,b,c,d=st.columns(4); a.metric('Headcount',p.employee_id.nunique()); b.metric('Attendance rate',f'{p.present_days.sum()/scheduled:.1%}' if scheduled else 'N/A'); c.metric('Absence rate',f'{p.absent_days.sum()/scheduled:.1%}' if scheduled else 'N/A'); d.metric('Gross payroll',f'AED {p.gross_pay.sum():,.0f}')
left,right=st.columns(2)
with left: st.subheader('Monthly gross payroll'); st.line_chart(p.groupby('month').gross_pay.sum())
with right: st.subheader('Payroll by department'); st.bar_chart(p.groupby('department').gross_pay.sum().sort_values(ascending=False))
st.subheader('Attendance mix'); st.bar_chart(p.groupby('department')[['present_days','absent_days','paid_leave_days']].sum()); st.metric('Overtime hours',int(p.overtime_hours.sum())); st.subheader('Employee-month records'); st.dataframe(p,hide_index=True); st.download_button('Download filtered payroll',p.to_csv(index=False),'filtered_payroll.csv')
st.warning('Illustrative payroll only — no real employees, tax, statutory deductions, holidays or legal wage calculations.')
