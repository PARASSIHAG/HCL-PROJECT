"""
KPI Calculation Module.
Calculates all primary and secondary HR compensation and hiring metrics,
and saves them to reports/kpis.json.
Developer: Paras Sihag | ABES Engineering College
"""

import json
import pandas as pd
import numpy as np
from src.config import CLEAN_CSV_PATH, KPIS_JSON_PATH

def compute_all_kpis(clean_path=CLEAN_CSV_PATH):
    """
    Computes enterprise and departmental KPIs from cleaned data.
    """
    df = pd.read_csv(clean_path)

    # 1. Macro KPIs
    total_employees = int(len(df))
    total_departments = int(df["Department"].nunique())
    total_salary_expenditure = float(round(df["Salary"].sum(), 2))
    overall_avg_salary = float(round(df["Salary"].mean(), 2))
    overall_median_salary = float(round(df["Salary"].median(), 2))
    min_salary = float(round(df["Salary"].min(), 2))
    max_salary = float(round(df["Salary"].max(), 2))
    salary_std = float(round(df["Salary"].std(), 2))
    avg_experience = float(round(df["ExperienceYears"].mean(), 1))

    # 2. Departmental Summaries
    dept_stats = df.groupby("Department").agg(
        headcount=("EmployeeID", "count"),
        avg_salary=("Salary", lambda s: round(s.mean(), 2)),
        median_salary=("Salary", lambda s: round(s.median(), 2)),
        min_salary=("Salary", "min"),
        max_salary=("Salary", "max"),
        total_expenditure=("Salary", lambda s: round(s.sum(), 2)),
        avg_exp=("ExperienceYears", lambda e: round(e.mean(), 1))
    ).reset_index()

    dept_stats["budget_share_pct"] = round((dept_stats["total_expenditure"] / total_salary_expenditure) * 100, 2)
    dept_stats["headcount_share_pct"] = round((dept_stats["headcount"] / total_employees) * 100, 2)
    dept_stats = dept_stats.sort_values(by="avg_salary", ascending=False).reset_index(drop=True)
    dept_stats["avg_salary_rank"] = range(1, len(dept_stats) + 1)

    highest_paying_dept = dept_stats.iloc[0]["Department"]
    highest_paying_avg = float(dept_stats.iloc[0]["avg_salary"])
    lowest_paying_dept = dept_stats.iloc[-1]["Department"]
    lowest_paying_avg = float(dept_stats.iloc[-1]["avg_salary"])

    largest_dept_by_headcount = dept_stats.sort_values(by="headcount", ascending=False).iloc[0]["Department"]
    largest_dept_headcount = int(dept_stats.sort_values(by="headcount", ascending=False).iloc[0]["headcount"])

    # 3. Temporal Summaries
    df["HireDate"] = pd.to_datetime(df["HireDate"])
    df["HireYear"] = df["HireDate"].dt.year
    df["HireMonth"] = df["HireDate"].dt.month
    df["HireYearMonth"] = df["HireDate"].dt.strftime("%Y-%m")

    yearly_hires = df.groupby("HireYear")["EmployeeID"].count().to_dict()
    busiest_year = int(max(yearly_hires, key=yearly_hires.get))
    busiest_year_count = int(yearly_hires[busiest_year])

    monthly_hires = df.groupby("HireYearMonth")["EmployeeID"].count().to_dict()
    busiest_month = max(monthly_hires, key=monthly_hires.get)
    busiest_month_count = int(monthly_hires[busiest_month])

    # 4. Salary Band Breakdown
    def get_band(s):
        if s < 55000: return "Entry Level"
        if s < 80000: return "Lower Mid"
        if s < 110000: return "Upper Mid"
        if s < 150000: return "Senior"
        return "Executive"

    df["SalaryBand"] = df["Salary"].apply(get_band)
    band_counts = df["SalaryBand"].value_counts().to_dict()

    kpi_payload = {
        "metadata": {
            "project": "Salary and Hiring Trends by Department (Experiment 11)",
            "developer": "Paras Sihag",
            "institution": "ABES Engineering College",
            "dataset_rows": total_employees,
            "generated_date": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")
        },
        "macro_kpis": {
            "total_employees": total_employees,
            "total_departments": total_departments,
            "total_salary_expenditure": total_salary_expenditure,
            "overall_average_salary": overall_avg_salary,
            "overall_median_salary": overall_median_salary,
            "minimum_salary": min_salary,
            "maximum_salary": max_salary,
            "salary_standard_deviation": salary_std,
            "average_experience_years": avg_experience,
            "highest_paying_department": highest_paying_dept,
            "highest_paying_department_avg": highest_paying_avg,
            "lowest_paying_department": lowest_paying_dept,
            "lowest_paying_department_avg": lowest_paying_avg,
            "largest_department_by_headcount": largest_dept_by_headcount,
            "largest_department_headcount": largest_dept_headcount,
            "busiest_hiring_year": busiest_year,
            "busiest_hiring_year_count": busiest_year_count,
            "busiest_hiring_month": busiest_month,
            "busiest_hiring_month_count": busiest_month_count
        },
        "department_summaries": dept_stats.to_dict(orient="records"),
        "salary_bands": band_counts,
        "yearly_hiring": yearly_hires
    }

    KPIS_JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(KPIS_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(kpi_payload, f, indent=4)

    print(f"[KPI ENGINE] Successfully generated KPIs at: {KPIS_JSON_PATH}")
    print(f"  - Total Employees:       {total_employees}")
    print(f"  - Total Salary Budget:   ${total_salary_expenditure:,.2f}")
    print(f"  - Overall Avg Salary:    ${overall_avg_salary:,.2f}")
    print(f"  - Highest Paying Dept:   {highest_paying_dept} (${highest_paying_avg:,.2f})")
    print(f"  - Lowest Paying Dept:    {lowest_paying_dept} (${lowest_paying_avg:,.2f})")

    return kpi_payload

if __name__ == "__main__":
    compute_all_kpis()
