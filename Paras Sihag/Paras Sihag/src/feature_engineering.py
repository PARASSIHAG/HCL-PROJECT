"""
Feature Engineering Module.
Adds analytical derived attributes:
- Temporal components: HireYear, HireMonth, HireMonthName, HireYearMonth, HireQuarter
- TenureYears: Calculated against benchmark audit date
- SalaryBand: Entry Level, Lower Mid, Upper Mid, Senior, Executive
- Ranking attributes: DeptSalaryRank (RANK), DeptSalaryDenseRank (DENSE_RANK), OverallSalaryRank
Exports processed dataset to data/processed/hr_salary_data_processed.csv.
Developer: Paras Sihag | ABES Engineering College
"""

import pandas as pd
import numpy as np
from datetime import datetime
from src.config import (
    CLEAN_CSV_PATH,
    PROCESSED_DATA_DIR,
    SALARY_BANDS,
    AUDIT_BENCHMARK_DATE
)

def assign_salary_band(salary):
    """Assign salary band based on standardized enterprise thresholds."""
    for band_info in SALARY_BANDS:
        if band_info["min"] <= salary < band_info["max"]:
            return band_info["band"]
    return "Executive"

def engineer_features(clean_path=CLEAN_CSV_PATH):
    """
    Generate derived analytical features on the clean dataset.
    """
    df = pd.read_csv(clean_path)

    # 1. Temporal decomposition
    dt_series = pd.to_datetime(df["HireDate"])
    df["HireYear"] = dt_series.dt.year
    df["HireMonth"] = dt_series.dt.month
    df["HireMonthName"] = dt_series.dt.strftime("%B")
    df["HireQuarter"] = "Q" + dt_series.dt.quarter.astype(str)
    df["HireYearMonth"] = dt_series.dt.strftime("%Y-%m")

    # 2. Tenure calculation
    benchmark_dt = pd.to_datetime(AUDIT_BENCHMARK_DATE)
    df["TenureYears"] = ((benchmark_dt - dt_series).dt.days / 365.25).round(1)

    # 3. Categorical Salary Band
    df["SalaryBand"] = df["Salary"].apply(assign_salary_band)

    # 4. Intra-departmental and Overall Salary Rankings
    # RANK(): method='min' (tied values receive minimum rank, then skips)
    # DENSE_RANK(): method='dense' (tied values receive same rank, does not skip)
    # ROW_NUMBER(): method='first' (unique arbitrary assignment)
    df["DeptSalaryRank"] = df.groupby("Department")["Salary"].rank(ascending=False, method="min").astype(int)
    df["DeptSalaryDenseRank"] = df.groupby("Department")["Salary"].rank(ascending=False, method="dense").astype(int)
    df["DeptSalaryRowNumber"] = df.groupby("Department")["Salary"].rank(ascending=False, method="first").astype(int)
    df["OverallSalaryRank"] = df["Salary"].rank(ascending=False, method="min").astype(int)

    # Sort deterministically
    df = df.sort_values(by=["Department", "Salary", "HireDate"], ascending=[True, False, True]).reset_index(drop=True)

    # Save processed dataset
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
    processed_path = PROCESSED_DATA_DIR / "hr_salary_data_processed.csv"
    df.to_csv(processed_path, index=False)

    print("=" * 70)
    print("          FEATURE ENGINEERING COMPLETE")
    print("=" * 70)
    print(f"Processed records: {len(df)} rows, {len(df.columns)} columns.")
    print(f"Output saved to:   {processed_path}")
    print("\nSalary Band Breakdown:")
    print(df["SalaryBand"].value_counts())

    return df

if __name__ == "__main__":
    engineer_features()
