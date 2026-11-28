"""
Exploratory Data Analysis and Domain Analysis Modules.
Contains statistical aggregations and cross-tabulations for departmental compensation,
hiring patterns, experience, and job families.
Developer: Paras Sihag | ABES Engineering College
"""

import pandas as pd
import numpy as np
from src.config import CLEAN_CSV_PATH, SALARY_BANDS

def run_department_salary_analysis(df):
    """Compute detailed department-wise compensation statistics."""
    summary = df.groupby("Department").agg(
        Headcount=("EmployeeID", "count"),
        MeanSalary=("Salary", "mean"),
        MedianSalary=("Salary", "median"),
        StdSalary=("Salary", "std"),
        MinSalary=("Salary", "min"),
        MaxSalary=("Salary", "max"),
        TotalPayroll=("Salary", "sum"),
        MeanExperience=("ExperienceYears", "mean")
    ).round(2).reset_index()

    total_payroll = summary["TotalPayroll"].sum()
    summary["PayrollSharePct"] = (summary["TotalPayroll"] / total_payroll * 100).round(2)
    summary.sort_values(by="MeanSalary", ascending=False, inplace=True)
    summary.reset_index(drop=True, inplace=True)
    return summary

def run_hiring_velocity_analysis(df):
    """Compute monthly and yearly hiring velocity and MoM net changes."""
    df_copy = df.copy()
    df_copy["HireDate"] = pd.to_datetime(df_copy["HireDate"])
    df_copy["HireYear"] = df_copy["HireDate"].dt.year
    df_copy["HireYearMonth"] = df_copy["HireDate"].dt.strftime("%Y-%m")

    monthly = df_copy.groupby("HireYearMonth")["EmployeeID"].count().reset_index()
    monthly.columns = ["YearMonth", "Hires"]
    monthly["PriorHires"] = monthly["Hires"].shift(1).fillna(monthly["Hires"])
    monthly["MoM_NetChange"] = monthly["Hires"] - monthly["PriorHires"]
    monthly["MoM_GrowthPct"] = np.where(
        monthly["PriorHires"] == 0, 0.0,
        ((monthly["Hires"] - monthly["PriorHires"]) / monthly["PriorHires"] * 100).round(2)
    )

    yearly = df_copy.groupby("HireYear")["EmployeeID"].count().reset_index()
    yearly.columns = ["Year", "TotalHires"]
    yearly["HiringSharePct"] = (yearly["TotalHires"] / len(df) * 100).round(2)

    return monthly, yearly

def run_job_title_analysis(df):
    """Compute compensation metrics by job title."""
    job_summary = df.groupby(["Department", "JobTitle"]).agg(
        Count=("EmployeeID", "count"),
        AvgSalary=("Salary", "mean"),
        MinSalary=("Salary", "min"),
        MaxSalary=("Salary", "max")
    ).round(2).reset_index()
    job_summary.sort_values(by="AvgSalary", ascending=False, inplace=True)
    return job_summary

def run_experience_analysis(df):
    """Analyze compensation progression across experience tiers."""
    bins = [0, 3, 6, 10, 15, 50]
    labels = ["0 - 2 Years", "3 - 5 Years", "6 - 9 Years", "10 - 14 Years", "15+ Years"]
    df_copy = df.copy()
    df_copy["ExpTier"] = pd.cut(df_copy["ExperienceYears"], bins=bins, labels=labels, right=False)

    exp_summary = df_copy.groupby("ExpTier", observed=False).agg(
        EmployeeCount=("EmployeeID", "count"),
        AvgSalary=("Salary", "mean"),
        MedianSalary=("Salary", "median"),
        MinSalary=("Salary", "min"),
        MaxSalary=("Salary", "max")
    ).round(2).reset_index()
    return exp_summary
