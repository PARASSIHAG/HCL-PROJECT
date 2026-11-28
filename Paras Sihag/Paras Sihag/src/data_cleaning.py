"""
Data Cleaning Module.
Implements systematic data hygiene, quarantine logging, standardization,
and data quality audit tracking.
Developer: Paras Sihag | ABES Engineering College
"""

import pandas as pd
import numpy as np
from datetime import datetime
from src.config import (
    RAW_CSV_PATH,
    CLEAN_CSV_PATH,
    REJECTED_RECORDS_PATH,
    DATA_QUALITY_LOG_PATH,
    AUDIT_BENCHMARK_DATE,
    DEPARTMENTS
)

def clean_hr_dataset(raw_path=RAW_CSV_PATH, clean_path=CLEAN_CSV_PATH):
    """
    Executes production-grade cleaning pipeline:
    1. Detects & quarantines duplicate Employee IDs.
    2. Detects & quarantines future hire dates (> AUDIT_BENCHMARK_DATE).
    3. Detects & quarantines null or non-positive salaries.
    4. Detects & quarantines null departments.
    5. Detects & quarantines negative experience records.
    6. Standardizes department names and job titles.
    7. Safeguards legitimate salary ties.
    8. Records all issues and rules in data_quality_log.csv.
    9. Exports quarantined records to rejected_records.csv.
    10. Saves verified clean data to hr_salary_data_clean.csv.
    """
    df_raw = pd.read_csv(raw_path)
    total_raw = len(df_raw)

    rejected_list = []
    quality_logs = []

    def log_issue(issue, rule_applied, rows_affected):
        quality_logs.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "issue": issue,
            "rule_applied": rule_applied,
            "rows_affected": int(rows_affected)
        })

    # --- STEP 1: Identify Duplicate Employee IDs ---
    # First occurrence is retained if valid; subsequent duplicates quarantined
    dup_mask = df_raw.duplicated(subset=["EmployeeID"], keep="first")
    dup_records = df_raw[dup_mask].copy()
    if len(dup_records) > 0:
        dup_records["RejectionReason"] = "Duplicate Employee ID"
        rejected_list.append(dup_records)
        log_issue("Duplicate Employee ID", "Keep first occurrence; quarantine subsequent duplicates", len(dup_records))

    df_working = df_raw[~dup_mask].copy()

    # --- STEP 2: Null / Invalid Department ---
    null_dept_mask = df_working["Department"].isnull() | (df_working["Department"].astype(str).str.strip() == "")
    null_depts = df_working[null_dept_mask].copy()
    if len(null_depts) > 0:
        null_depts["RejectionReason"] = "Missing Department Name"
        rejected_list.append(null_depts)
        log_issue("Missing Department", "Quarantine records with null or blank department", len(null_depts))

    df_working = df_working[~null_dept_mask].copy()

    # --- STEP 3: Department Standardization ---
    # Fix casing, whitespace, and map to canonical names
    dept_mapping = {d.lower().strip(): d for d in DEPARTMENTS}
    # Add common aliases if present
    dept_mapping["it"] = "Engineering"
    dept_mapping["information technology"] = "Engineering"

    clean_dept_series = df_working["Department"].astype(str).str.strip().str.lower().map(dept_mapping)
    unmapped = clean_dept_series.isnull()
    if unmapped.sum() > 0:
        unmapped_records = df_working[unmapped].copy()
        unmapped_records["RejectionReason"] = "Unrecognized Department Taxonomy"
        rejected_list.append(unmapped_records)
        log_issue("Unrecognized Department", "Quarantine records with invalid department taxonomy", unmapped.sum())
        df_working = df_working[~unmapped].copy()
        clean_dept_series = clean_dept_series[~unmapped]

    original_depts = df_working["Department"].copy()
    df_working["Department"] = clean_dept_series.values
    dept_diffs = (original_depts != df_working["Department"]).sum()
    if dept_diffs > 0:
        log_issue("Inconsistent Department Casing/Whitespace", "Trim whitespace and normalize to canonical title casing", dept_diffs)

    # --- STEP 4: Standardize Job Titles ---
    original_titles = df_working["JobTitle"].copy()
    df_working["JobTitle"] = df_working["JobTitle"].astype(str).str.strip()
    title_diffs = (original_titles != df_working["JobTitle"]).sum()
    if title_diffs > 0:
        log_issue("Job Title Whitespace", "Trim leading and trailing whitespace", title_diffs)

    # --- STEP 5: Null / Non-positive Salary ---
    salary_numeric = pd.to_numeric(df_working["Salary"], errors="coerce")
    invalid_salary_mask = salary_numeric.isnull() | (salary_numeric <= 0)
    invalid_salaries = df_working[invalid_salary_mask].copy()
    if len(invalid_salaries) > 0:
        invalid_salaries["RejectionReason"] = "Invalid Salary (Null, zero, or negative value)"
        rejected_list.append(invalid_salaries)
        log_issue("Invalid Salary", "Quarantine non-positive or null salary records", len(invalid_salaries))

    df_working = df_working[~invalid_salary_mask].copy()
    df_working["Salary"] = df_working["Salary"].astype(float).round(2)

    # --- STEP 6: Negative Experience Years ---
    exp_numeric = pd.to_numeric(df_working["ExperienceYears"], errors="coerce")
    invalid_exp_mask = exp_numeric.isnull() | (exp_numeric < 0)
    invalid_exps = df_working[invalid_exp_mask].copy()
    if len(invalid_exps) > 0:
        invalid_exps["RejectionReason"] = "Negative or Invalid Experience Years"
        rejected_list.append(invalid_exps)
        log_issue("Negative Experience Years", "Quarantine records with negative experience values", len(invalid_exps))

    df_working = df_working[~invalid_exp_mask].copy()
    df_working["ExperienceYears"] = df_working["ExperienceYears"].astype(float).round(1)

    # --- STEP 7: Parse Hire Dates & Quarantine Future Dates ---
    parsed_dates = pd.to_datetime(df_working["HireDate"], errors="coerce")
    benchmark_dt = pd.to_datetime(AUDIT_BENCHMARK_DATE)

    invalid_date_mask = parsed_dates.isnull()
    if invalid_date_mask.sum() > 0:
        invalid_date_recs = df_working[invalid_date_mask].copy()
        invalid_date_recs["RejectionReason"] = "Unparseable Hire Date"
        rejected_list.append(invalid_date_recs)
        log_issue("Invalid Hire Date", "Quarantine unparseable date formats", invalid_date_mask.sum())
        df_working = df_working[~invalid_date_mask].copy()
        parsed_dates = parsed_dates[~invalid_date_mask]

    future_mask = parsed_dates > benchmark_dt
    if future_mask.sum() > 0:
        future_recs = df_working[future_mask].copy()
        future_recs["RejectionReason"] = f"Future Hire Date exceeding {AUDIT_BENCHMARK_DATE}"
        rejected_list.append(future_recs)
        log_issue("Future Hire Date", f"Quarantine prospective hire dates exceeding audit date {AUDIT_BENCHMARK_DATE}", future_mask.sum())
        df_working = df_working[~future_mask].copy()
        parsed_dates = parsed_dates[~future_mask]

    df_working["HireDate"] = parsed_dates.dt.strftime("%Y-%m-%d")

    # --- STEP 8: Verify Salary Ties are Preserved ---
    ties_count = df_working.duplicated(subset=["Department", "Salary"], keep=False).sum()
    log_issue("Salary Ties Verification", f"Preserved {ties_count} records with salary ties for RANK() and DENSE_RANK() evaluation", ties_count)

    # --- STEP 9: Save Outputs ---
    # Quarantined / Rejected records
    if len(rejected_list) > 0:
        df_rejected = pd.concat(rejected_list, ignore_index=True)
    else:
        df_rejected = pd.DataFrame(columns=list(df_raw.columns) + ["RejectionReason"])

    REJECTED_RECORDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    df_rejected.to_csv(REJECTED_RECORDS_PATH, index=False)

    # Data Quality Log
    df_log = pd.DataFrame(quality_logs)
    DATA_QUALITY_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    df_log.to_csv(DATA_QUALITY_LOG_PATH, index=False)

    # Cleaned dataset
    clean_path = pd.Series([clean_path]).iloc[0]
    CLEAN_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    df_working = df_working.sort_values(by=["Department", "Salary"], ascending=[True, False]).reset_index(drop=True)
    df_working.to_csv(clean_path, index=False)

    print("=" * 70)
    print("           DATA CLEANING PIPELINE COMPLETE")
    print("=" * 70)
    print(f"Total Raw Records Ingested:    {total_raw}")
    print(f"Total Quarantined / Rejected:  {len(df_rejected)}")
    print(f"Total Clean Records Saved:     {len(df_working)}")
    print(f"Clean CSV Destination:         {clean_path}")
    print(f"Rejected Records File:         {REJECTED_RECORDS_PATH}")
    print(f"Data Quality Audit Log:        {DATA_QUALITY_LOG_PATH}")

    return df_working, df_rejected, df_log

if __name__ == "__main__":
    clean_hr_dataset()
