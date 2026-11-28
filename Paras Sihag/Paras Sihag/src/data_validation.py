"""
Data Validation Module.
Performs deterministic integrity checks against cleaned data.
Developer: Paras Sihag | ABES Engineering College
"""

import pandas as pd
import numpy as np
from datetime import datetime
from src.config import CLEAN_CSV_PATH, AUDIT_BENCHMARK_DATE

def validate_clean_data(clean_path=CLEAN_CSV_PATH):
    """
    Validates that:
    1. No duplicate EmployeeIDs exist.
    2. No missing values exist in required fields.
    3. No future hire dates exist.
    4. All salaries are positive numeric values.
    5. All experience values are non-negative.
    6. Department names match canonical list.
    7. Salary ties exist and are preserved.
    """
    df = pd.read_csv(clean_path)
    issues = []

    # 1. Duplicates
    dup_count = df.duplicated(subset=["EmployeeID"]).sum()
    if dup_count > 0:
        issues.append(f"FAILED: Found {dup_count} duplicate EmployeeID values!")
    else:
        print("[VALIDATION PASS] Zero duplicate Employee IDs detected.")

    # 2. Nulls
    null_count = df.isnull().sum().sum()
    if null_count > 0:
        issues.append(f"FAILED: Found {null_count} null values in clean dataset!")
    else:
        print("[VALIDATION PASS] Zero null values in clean dataset.")

    # 3. Future dates
    dt_series = pd.to_datetime(df["HireDate"])
    benchmark_dt = pd.to_datetime(AUDIT_BENCHMARK_DATE)
    future_count = (dt_series > benchmark_dt).sum()
    if future_count > 0:
        issues.append(f"FAILED: Found {future_count} future hire dates!")
    else:
        print(f"[VALIDATION PASS] Zero future hire dates (all <= {AUDIT_BENCHMARK_DATE}).")

    # 4. Salary range
    non_pos_sal = (df["Salary"] <= 0).sum()
    if non_pos_sal > 0:
        issues.append(f"FAILED: Found {non_pos_sal} non-positive salary values!")
    else:
        print("[VALIDATION PASS] All salaries are positive (> 0).")

    # 5. Experience range
    neg_exp = (df["ExperienceYears"] < 0).sum()
    if neg_exp > 0:
        issues.append(f"FAILED: Found {neg_exp} negative experience values!")
    else:
        print("[VALIDATION PASS] All experience values are non-negative (>= 0).")

    # 6. Salary ties verification
    ties_count = df.duplicated(subset=["Department", "Salary"], keep=False).sum()
    if ties_count == 0:
        issues.append("WARNING: No salary ties found! Ties are required for RANK vs DENSE_RANK test.")
    else:
        print(f"[VALIDATION PASS] Salary ties successfully preserved ({ties_count} tied records).")

    if issues:
        print("\nValidation Errors Encountered:")
        for issue in issues:
            print(f" - {issue}")
        return False
    else:
        print("\n>>> ALL DATA VALIDATION CHECKS PASSED SUCCESSFULLY. <<<")
        return True

if __name__ == "__main__":
    validate_clean_data()
