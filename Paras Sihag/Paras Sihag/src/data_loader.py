"""
Raw Dataset Generator and Ingestion Module.
Generates 1,025 baseline HR records and injects documented test anomalies
(duplicate IDs, salary ties, future hire dates, missing values, boundary violations).
Developer: Paras Sihag | ABES Engineering College
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random
from src.config import (
    RAW_CSV_PATH,
    SAMPLE_CSV_PATH,
    RANDOM_SEED,
    AUDIT_BENCHMARK_DATE,
    DEPARTMENTS
)

def generate_raw_hr_dataset(record_count=1020, seed=RANDOM_SEED):
    """
    Generate an authentic enterprise HR dataset with realistic departmental distributions
    and intentional data quality edge cases for pipeline testing.
    """
    np.random.seed(seed)
    random.seed(seed)

    first_names = [
        "Aarav", "Aditi", "Rahul", "Priya", "Sneha", "Vikram", "Ananya", "Rohan",
        "Pooja", "Amit", "Neha", "Kunal", "Rhea", "Arjun", "Kavita", "Siddharth",
        "James", "Emily", "Michael", "Sarah", "David", "Jessica", "Daniel", "Emma",
        "Robert", "Olivia", "William", "Sophia", "Alexander", "Isabella", "Ethan", "Mia"
    ]
    last_names = [
        "Sharma", "Verma", "Sihag", "Patel", "Gupta", "Singh", "Reddy", "Mehta",
        "Nair", "Chopra", "Joshi", "Bhatia", "Kumar", "Iyer", "Rao", "Mishra",
        "Smith", "Johnson", "Williams", "Brown", "Jones", "Miller", "Davis", "Wilson",
        "Anderson", "Taylor", "Thomas", "Moore", "Jackson", "Martin", "Lee", "Clark"
    ]

    dept_roles = {
        "Engineering": [
            ("Software Engineer I", 70000, 15000, (1, 4)),
            ("Software Engineer II", 95000, 18000, (3, 7)),
            ("Senior Software Engineer", 128000, 20000, (6, 12)),
            ("DevOps Engineer", 105000, 16000, (4, 9)),
            ("Engineering Manager", 165000, 25000, (8, 16)),
            ("VP of Engineering", 210000, 30000, (12, 22))
        ],
        "Data Analytics": [
            ("Junior Data Analyst", 58000, 8000, (0, 3)),
            ("Data Analyst", 78000, 12000, (2, 6)),
            ("Senior Data Analyst", 105000, 16000, (5, 10)),
            ("Data Scientist", 125000, 20000, (4, 9)),
            ("Lead Data Engineer", 138000, 22000, (6, 12)),
            ("Head of Analytics", 175000, 28000, (10, 18))
        ],
        "Sales": [
            ("Sales Representative", 52000, 10000, (0, 4)),
            ("Account Executive", 75000, 14000, (2, 6)),
            ("Senior Account Executive", 102000, 18000, (5, 10)),
            ("Sales Manager", 130000, 22000, (6, 14)),
            ("VP of Global Sales", 195000, 30000, (12, 20))
        ],
        "Marketing": [
            ("Marketing Coordinator", 48000, 7000, (0, 3)),
            ("Digital Marketing Specialist", 68000, 11000, (2, 5)),
            ("Brand Manager", 92000, 15000, (4, 8)),
            ("Director of Marketing", 145000, 24000, (8, 16))
        ],
        "Finance": [
            ("Financial Analyst", 65000, 10000, (1, 4)),
            ("Senior Financial Analyst", 94000, 15000, (4, 8)),
            ("Finance Manager", 125000, 20000, (6, 12)),
            ("Controller", 155000, 25000, (9, 17)),
            ("Chief Financial Officer", 225000, 35000, (14, 25))
        ],
        "Human Resources": [
            ("HR Assistant", 44000, 6000, (0, 3)),
            ("HR Specialist", 62000, 9000, (2, 5)),
            ("HR Business Partner", 88000, 14000, (4, 9)),
            ("Talent Acquisition Manager", 112000, 18000, (6, 12)),
            ("Chief People Officer", 185000, 28000, (12, 22))
        ],
        "Operations": [
            ("Operations Associate", 46000, 7000, (0, 3)),
            ("Operations Specialist", 64000, 10000, (2, 6)),
            ("Operations Manager", 98000, 16000, (5, 11)),
            ("Director of Operations", 150000, 24000, (8, 16))
        ],
        "Healthcare Support": [
            ("Occupational Health Nurse", 68000, 10000, (2, 6)),
            ("Ergonomic Specialist", 72000, 11000, (3, 7)),
            ("Wellness Program Manager", 94000, 14000, (5, 10))
        ],
        "Legal": [
            ("Paralegal", 54000, 8000, (1, 4)),
            ("Corporate Counsel", 135000, 22000, (4, 10)),
            ("Senior Legal Counsel", 170000, 26000, (8, 16)),
            ("General Counsel", 220000, 32000, (12, 24))
        ]
    }

    locations = ["New York", "San Francisco", "Chicago", "Austin", "Boston", "Seattle", "Atlanta", "Dallas"]
    education_choices = ["High School", "Bachelor's", "Master's", "PhD"]
    education_weights = [0.08, 0.58, 0.28, 0.06]

    start_date = datetime(2018, 1, 1)
    end_date = datetime(2025, 12, 31)
    total_days = (end_date - start_date).days

    records = []
    emp_counter = 1001

    dept_keys = list(dept_roles.keys())
    # Distribution weighting for realistic enterprise proportions
    dept_weights = [0.26, 0.16, 0.18, 0.10, 0.09, 0.08, 0.07, 0.03, 0.03]

    for i in range(record_count):
        emp_id = f"EMP-{emp_counter:05d}"
        emp_counter += 1

        fn = random.choice(first_names)
        ln = random.choice(last_names)
        dept = np.random.choice(dept_keys, p=dept_weights)
        role_info = random.choice(dept_roles[dept])
        job_title = role_info[0]
        base_salary_mean = role_info[1]
        base_salary_std = role_info[2]
        exp_range = role_info[3]

        exp = round(random.uniform(exp_range[0], exp_range[1]), 1)
        # Salary influenced by role and experience
        salary = np.random.normal(base_salary_mean + (exp * 1800), base_salary_std)
        salary = round(max(32000, min(240000, salary)), 2)

        random_day = random.randint(0, total_days)
        hire_dt = start_date + timedelta(days=random_day)
        hire_date_str = hire_dt.strftime("%Y-%m-%d")

        education = np.random.choice(education_choices, p=education_weights)
        loc = random.choice(locations)
        perf = np.random.choice([1, 2, 3, 4, 5], p=[0.05, 0.15, 0.50, 0.22, 0.08])
        status = np.random.choice(["Active", "On Leave", "Terminated"], p=[0.92, 0.04, 0.04])

        records.append({
            "EmployeeID": emp_id,
            "FirstName": fn,
            "LastName": ln,
            "Department": dept,
            "JobTitle": job_title,
            "HireDate": hire_date_str,
            "Salary": salary,
            "ExperienceYears": exp,
            "EducationLevel": education,
            "Location": loc,
            "PerformanceScore": perf,
            "EmploymentStatus": status
        })

    df = pd.DataFrame(records)

    # --- INJECT DELIBERATE TEST CASES AS SPECIFIED IN P4 REQUIREMENTS ---

    # 1. Salary Ties: Crucial to test RANK vs DENSE_RANK
    # Force exact identical salary ties in Engineering and Data Analytics
    eng_indices = df[df["Department"] == "Engineering"].index[:4]
    if len(eng_indices) >= 4:
        df.loc[eng_indices[0], "Salary"] = 128500.00
        df.loc[eng_indices[1], "Salary"] = 128500.00  # Tied in Engineering
        df.loc[eng_indices[2], "Salary"] = 95200.00
        df.loc[eng_indices[3], "Salary"] = 95200.00   # Another tie

    da_indices = df[df["Department"] == "Data Analytics"].index[:3]
    if len(da_indices) >= 3:
        df.loc[da_indices[0], "Salary"] = 105000.00
        df.loc[da_indices[1], "Salary"] = 105000.00  # Tied in Data Analytics
        df.loc[da_indices[2], "Salary"] = 78500.00

    # 2. Duplicate Employee IDs (5 records: duplicate of existing IDs)
    dup1 = df.iloc[10].copy()
    dup2 = df.iloc[25].copy()
    dup3 = df.iloc[40].copy()
    dup3["Salary"] = 999999.00  # Conflicting duplicate salary
    dup4 = df.iloc[55].copy()
    dup5 = df.iloc[10].copy()   # Triplicate

    # 3. Future Hire Dates (3 records with hire dates in 2026/2027)
    fut1 = df.iloc[70].copy()
    fut1["EmployeeID"] = f"EMP-{emp_counter:05d}"
    emp_counter += 1
    fut1["HireDate"] = "2026-08-15"

    fut2 = df.iloc[71].copy()
    fut2["EmployeeID"] = f"EMP-{emp_counter:05d}"
    emp_counter += 1
    fut2["HireDate"] = "2027-03-01"

    fut3 = df.iloc[72].copy()
    fut3["EmployeeID"] = f"EMP-{emp_counter:05d}"
    emp_counter += 1
    fut3["HireDate"] = "2028-01-10"

    # 4. Missing Salary (3 records with NaN salary)
    nan_sal1 = df.iloc[80].copy()
    nan_sal1["EmployeeID"] = f"EMP-{emp_counter:05d}"
    emp_counter += 1
    nan_sal1["Salary"] = np.nan

    nan_sal2 = df.iloc[81].copy()
    nan_sal2["EmployeeID"] = f"EMP-{emp_counter:05d}"
    emp_counter += 1
    nan_sal2["Salary"] = None

    # 5. Missing Department (2 records with missing department)
    nan_dept1 = df.iloc[90].copy()
    nan_dept1["EmployeeID"] = f"EMP-{emp_counter:05d}"
    emp_counter += 1
    nan_dept1["Department"] = np.nan

    # 6. Invalid Salary (Negative or zero salary)
    neg_sal = df.iloc[95].copy()
    neg_sal["EmployeeID"] = f"EMP-{emp_counter:05d}"
    emp_counter += 1
    neg_sal["Salary"] = -45000.00

    zero_sal = df.iloc[96].copy()
    zero_sal["EmployeeID"] = f"EMP-{emp_counter:05d}"
    emp_counter += 1
    zero_sal["Salary"] = 0.00

    # 7. Negative Experience
    neg_exp = df.iloc[100].copy()
    neg_exp["EmployeeID"] = f"EMP-{emp_counter:05d}"
    emp_counter += 1
    neg_exp["ExperienceYears"] = -3.5

    # 8. Inconsistent Department Casing / Whitespace
    df.loc[105, "Department"] = " sales "
    df.loc[106, "Department"] = "SALES"
    df.loc[107, "Department"] = "engineering"
    df.loc[108, "Department"] = "  Data Analytics  "
    df.loc[109, "Department"] = "FINANCE"

    # Append test edge cases
    test_rows = [dup1, dup2, dup3, dup4, dup5, fut1, fut2, fut3, nan_sal1, nan_sal2, nan_dept1, neg_sal, zero_sal, neg_exp]
    df_raw = pd.concat([df, pd.DataFrame(test_rows)], ignore_index=True)

    # Save raw dataset
    RAW_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    df_raw.to_csv(RAW_CSV_PATH, index=False)

    # Save a clean sample dataset of 25 rows
    SAMPLE_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.head(25).to_csv(SAMPLE_CSV_PATH, index=False)

    print(f"[DATA LOADER] Raw dataset successfully generated at: {RAW_CSV_PATH}")
    print(f"[DATA LOADER] Total raw records: {len(df_raw)} rows, {len(df_raw.columns)} columns.")
    print(f"[DATA LOADER] Sample dataset generated at: {SAMPLE_CSV_PATH}")
    return df_raw

if __name__ == "__main__":
    generate_raw_hr_dataset()
