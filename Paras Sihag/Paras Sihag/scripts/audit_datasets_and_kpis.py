import pandas as pd
import numpy as np
import json
import sqlite3
from pathlib import Path

raw_path = Path("data/raw/hr_salary_data_raw.csv")
clean_path = Path("data/clean/hr_salary_data_clean.csv")
proc_path = Path("data/processed/hr_salary_data_processed.csv")
db_path = Path("sql/sqlite_fallback/hr_analytics.db")

raw_df = pd.read_csv(raw_path)
clean_df = pd.read_csv(clean_path)
proc_df = pd.read_csv(proc_path)

print("="*60)
print("DATASET AUDIT SUMMARY")
print("="*60)
print(f"Raw shape: {raw_df.shape}")
print(f"Clean shape: {clean_df.shape}")
print(f"Processed shape: {proc_df.shape}")
print(f"Rows dropped: {len(raw_df) - len(clean_df)}")

# Check duplicates and nulls
print(f"Raw null count: {raw_df.isnull().sum().sum()}")
print(f"Clean null count: {clean_df.isnull().sum().sum()}")
print(f"Raw duplicate EmployeeID: {raw_df['EmployeeID'].duplicated().sum()}")
print(f"Clean duplicate EmployeeID: {clean_df['EmployeeID'].duplicated().sum()}")

# KPI calculations
total_emp = len(clean_df)
total_exp = clean_df["Salary"].sum()
avg_sal = clean_df["Salary"].mean()
med_sal = clean_df["Salary"].median()
min_sal = clean_df["Salary"].min()
max_sal = clean_df["Salary"].max()
depts = clean_df["Department"].nunique()

print("\n"+"="*60)
print("CORE KPI VERIFICATION")
print("="*60)
print(f"Total Employees: {total_emp}")
print(f"Total Departments: {depts}")
print(f"Total Salary Expenditure: ${total_exp:,.2f}")
print(f"Average Salary: ${avg_sal:,.2f}")
print(f"Median Salary: ${med_sal:,.2f}")
print(f"Minimum Salary: ${min_sal:,.2f}")
print(f"Maximum Salary: ${max_sal:,.2f}")

# Department Breakdown
print("\n"+"="*60)
print("DEPARTMENT BREAKDOWN")
print("="*60)
dept_summary = clean_df.groupby("Department").agg(
    Headcount=("EmployeeID", "count"),
    AvgSalary=("Salary", "mean"),
    TotalPayroll=("Salary", "sum")
).reset_index().sort_values("AvgSalary", ascending=False)
for _, r in dept_summary.iterrows():
    print(f"{r['Department']:<20} | Count: {r['Headcount']:<4} | Avg: ${r['AvgSalary']:>10,.2f} | Total: ${r['TotalPayroll']:>14,.2f}")

# SQLite check
print("\n"+"="*60)
print("SQLITE RECONCILIATION")
print("="*60)
if db_path.exists():
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*), SUM(BASE_SALARY), AVG(BASE_SALARY) FROM FACT_EMPLOYEE_SALARY")
    sql_cnt, sql_sum, sql_avg = cur.fetchone()
    conn.close()
    print(f"SQLite Count: {sql_cnt} (Matches Pandas: {sql_cnt == total_emp})")
    print(f"SQLite Sum: ${sql_sum:,.2f} (Diff: ${abs(sql_sum - total_exp):.4f})")
    print(f"SQLite Avg: ${sql_avg:,.2f} (Diff: ${abs(sql_avg - avg_sal):.4f})")
else:
    print("SQLite DB not found.")
