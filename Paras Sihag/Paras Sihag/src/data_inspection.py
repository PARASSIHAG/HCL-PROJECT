"""
Data Inspection Module.
Performs preliminary profiling, schema validation, null analysis, and anomaly identification.
Developer: Paras Sihag | ABES Engineering College
"""

import pandas as pd
import numpy as np
from datetime import datetime
from src.config import RAW_CSV_PATH, AUDIT_BENCHMARK_DATE

def inspect_raw_data(file_path=RAW_CSV_PATH):
    """
    Inspect dimensions, column types, null percentages, duplicates, salary ties,
    future dates, and boundary issues in the raw dataset.
    """
    df = pd.read_csv(file_path)
    print("=" * 70)
    print("       RAW DATASET INSPECTION & PROFILING REPORT")
    print("=" * 70)
    print(f"Total Rows:    {len(df)}")
    print(f"Total Columns: {len(df.columns)}")
    print("\nColumn Data Types:")
    print(df.dtypes)

    print("\nMissing Values Audit:")
    null_counts = df.isnull().sum()
    null_pct = (null_counts / len(df)) * 100
    null_summary = pd.DataFrame({"MissingCount": null_counts, "Percentage": null_pct})
    print(null_summary[null_summary["MissingCount"] > 0])

    # Check duplicate IDs
    dup_ids = df[df.duplicated(subset=["EmployeeID"], keep=False)]
    print(f"\nDuplicate Employee ID Count: {len(dup_ids)} rows ({df['EmployeeID'].nunique()} unique IDs)")

    # Check future hire dates
    df_temp_dates = pd.to_datetime(df["HireDate"], errors="coerce")
    benchmark_dt = pd.to_datetime(AUDIT_BENCHMARK_DATE)
    future_dates = df[df_temp_dates > benchmark_dt]
    print(f"Future Hire Dates (> {AUDIT_BENCHMARK_DATE}): {len(future_dates)} records")

    # Check salary boundary anomalies
    invalid_salary = df[(df["Salary"].isnull()) | (df["Salary"] <= 0)]
    print(f"Invalid Salary Records (<= 0 or Null): {len(invalid_salary)} records")

    # Check negative experience
    neg_exp = df[df["ExperienceYears"] < 0]
    print(f"Negative Experience Records: {len(neg_exp)} records")

    # Check salary ties per department
    salary_ties = df[df.duplicated(subset=["Department", "Salary"], keep=False)]
    print(f"Salary Ties within Departments: {len(salary_ties)} rows involved in ties")

    return {
        "total_rows": len(df),
        "total_cols": len(df.columns),
        "duplicate_ids": len(dup_ids),
        "future_dates": len(future_dates),
        "invalid_salaries": len(invalid_salary),
        "salary_ties": len(salary_ties)
    }

if __name__ == "__main__":
    inspect_raw_data()
