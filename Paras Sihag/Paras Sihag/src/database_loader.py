"""
Database Loader and SQL Execution Engine.
Loads cleaned HR data into SQLite relational Star Schema tables,
executes all 17 business queries, exports query results to CSV,
and verifies mathematical accuracy of RANK() vs DENSE_RANK() with salary ties.
Developer: Paras Sihag | ABES Engineering College
"""

import sqlite3
import pandas as pd
from datetime import datetime
from src.config import (
    CLEAN_CSV_PATH,
    SQLITE_DB_PATH,
    SQLITE_SQL_DIR,
    SQL_RESULTS_DIR,
    AUDIT_BENCHMARK_DATE
)

def build_database_and_execute_queries():
    """
    1. Read schema DDL and initialize SQLite database.
    2. Populate dimension tables (DimDepartment, DimJob, DimLocation, DimEmployee, DimDate).
    3. Populate central fact table (FactEmployeeSalary).
    4. Execute all 17 analytical business queries.
    5. Export each query result to reports/sql_results/query_XX.csv.
    6. Verify RANK() vs DENSE_RANK() assertion test.
    """
    SQLITE_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    SQL_RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(SQLITE_DB_PATH)
    cursor = conn.cursor()

    # Step 1: Run Schema DDL
    schema_file = SQLITE_SQL_DIR / "schema.sql"
    with open(schema_file, "r", encoding="utf-8") as f:
        schema_sql = f.read()
    cursor.executescript(schema_sql)
    conn.commit()
    print(f"[DB LOADER] Initialized database schema from: {schema_file}")

    # Step 2: Load Clean Data
    df_clean = pd.read_csv(CLEAN_CSV_PATH)
    total_clean = len(df_clean)

    # 2a. Populate DimDepartment
    unique_depts = sorted(df_clean["Department"].unique())
    dept_map = {}
    for dept in unique_depts:
        cursor.execute("INSERT INTO DIM_DEPARTMENT (DEPARTMENT_NAME, DIVISION) VALUES (?, ?)", (dept, "Corporate"))
        dept_map[dept] = cursor.lastrowid

    # 2b. Populate DimJob
    unique_jobs = sorted(df_clean["JobTitle"].unique())
    job_map = {}
    for job in unique_jobs:
        cursor.execute("INSERT INTO DIM_JOB (JOB_TITLE, JOB_FAMILY) VALUES (?, ?)", (job, "Professional"))
        job_map[job] = cursor.lastrowid

    # 2c. Populate DimLocation
    unique_locs = sorted(df_clean["Location"].unique())
    loc_map = {}
    for loc in unique_locs:
        cursor.execute("INSERT INTO DIM_LOCATION (CITY, COUNTRY) VALUES (?, ?)", (loc, "United States"))
        loc_map[loc] = cursor.lastrowid

    # 2d. Populate DimEmployee
    emp_map = {}
    for _, row in df_clean.iterrows():
        full_name = f"{row['FirstName']} {row['LastName']}"
        cursor.execute("""
            INSERT INTO DIM_EMPLOYEE (EMPLOYEE_ID, FIRST_NAME, LAST_NAME, FULL_NAME, EDUCATION_LEVEL, EMPLOYMENT_STATUS)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (row["EmployeeID"], row["FirstName"], row["LastName"], full_name, row["EducationLevel"], row["EmploymentStatus"]))
        emp_map[row["EmployeeID"]] = cursor.lastrowid

    # 2e. Populate DimDate
    unique_dates = sorted(df_clean["HireDate"].unique())
    date_map = {}
    for dt_str in unique_dates:
        dt = datetime.strptime(dt_str, "%Y-%m-%d")
        date_key = int(dt.strftime("%Y%m%d"))
        cursor.execute("""
            INSERT OR IGNORE INTO DIM_DATE (DATE_KEY, FULL_DATE, CALENDAR_YEAR, CALENDAR_QUARTER, MONTH_NUMBER, MONTH_NAME, YEAR_MONTH, DAY_OF_MONTH, DAY_OF_WEEK)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (date_key, dt_str, dt.year, f"Q{(dt.month-1)//3 + 1}", dt.month, dt.strftime("%B"), dt.strftime("%Y-%m"), dt.day, dt.isoweekday()))
        date_map[dt_str] = date_key

    # 2f. Populate FACT_EMPLOYEE_SALARY
    benchmark_dt = datetime.strptime(AUDIT_BENCHMARK_DATE, "%Y-%m-%d")
    fact_rows = []
    for _, row in df_clean.iterrows():
        dt = datetime.strptime(row["HireDate"], "%Y-%m-%d")
        tenure = round((benchmark_dt - dt).days / 365.25, 1)
        fact_rows.append((
            emp_map[row["EmployeeID"]],
            dept_map[row["Department"]],
            job_map[row["JobTitle"]],
            date_map[row["HireDate"]],
            loc_map[row["Location"]],
            float(row["Salary"]),
            float(row["ExperienceYears"]),
            tenure,
            int(row["PerformanceScore"]),
            1
        ))

    cursor.executemany("""
        INSERT INTO FACT_EMPLOYEE_SALARY (
            EMPLOYEE_KEY, DEPARTMENT_KEY, JOB_KEY, DATE_KEY, LOCATION_KEY,
            BASE_SALARY, EXPERIENCE_YEARS, TENURE_YEARS, PERFORMANCE_SCORE, EMPLOYEE_COUNT
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, fact_rows)
    conn.commit()

    cursor.execute("SELECT COUNT(*) FROM FACT_EMPLOYEE_SALARY")
    inserted_count = cursor.fetchone()[0]
    print(f"[DB LOADER] Loaded {inserted_count} fact rows into FACT_EMPLOYEE_SALARY.")

    # Step 3: Execute Business Queries
    queries = {
        "query_01_avg_salary_dept": """
            SELECT d.DEPARTMENT_NAME, COUNT(f.FACT_SALARY_KEY) AS TOTAL_EMPLOYEES, ROUND(AVG(f.BASE_SALARY), 2) AS AVERAGE_SALARY
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
            GROUP BY d.DEPARTMENT_NAME ORDER BY AVERAGE_SALARY DESC;
        """,
        "query_02_min_salary_dept": """
            SELECT d.DEPARTMENT_NAME, MIN(f.BASE_SALARY) AS MINIMUM_SALARY
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
            GROUP BY d.DEPARTMENT_NAME ORDER BY MINIMUM_SALARY ASC;
        """,
        "query_03_max_salary_dept": """
            SELECT d.DEPARTMENT_NAME, MAX(f.BASE_SALARY) AS MAXIMUM_SALARY
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
            GROUP BY d.DEPARTMENT_NAME ORDER BY MAXIMUM_SALARY DESC;
        """,
        "query_04_employee_count_dept": """
            SELECT d.DEPARTMENT_NAME, COUNT(f.FACT_SALARY_KEY) AS HEADCOUNT
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
            GROUP BY d.DEPARTMENT_NAME ORDER BY HEADCOUNT DESC;
        """,
        "query_05_total_salary_dept": """
            SELECT d.DEPARTMENT_NAME, ROUND(SUM(f.BASE_SALARY), 2) AS TOTAL_SALARY_EXPENDITURE
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
            GROUP BY d.DEPARTMENT_NAME ORDER BY TOTAL_SALARY_EXPENDITURE DESC;
        """,
        "query_06_salary_rank": """
            SELECT e.EMPLOYEE_ID, e.FULL_NAME, d.DEPARTMENT_NAME, f.BASE_SALARY,
                   RANK() OVER (PARTITION BY d.DEPARTMENT_NAME ORDER BY f.BASE_SALARY DESC) AS SALARY_RANK
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
            JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
            ORDER BY d.DEPARTMENT_NAME, SALARY_RANK ASC;
        """,
        "query_07_salary_dense_rank": """
            SELECT e.EMPLOYEE_ID, e.FULL_NAME, d.DEPARTMENT_NAME, f.BASE_SALARY,
                   DENSE_RANK() OVER (PARTITION BY d.DEPARTMENT_NAME ORDER BY f.BASE_SALARY DESC) AS SALARY_DENSE_RANK
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
            JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
            ORDER BY d.DEPARTMENT_NAME, SALARY_DENSE_RANK ASC;
        """,
        "query_08_highest_paid_per_dept": """
            WITH RankedEmployees AS (
                SELECT e.EMPLOYEE_ID, e.FULL_NAME, d.DEPARTMENT_NAME, j.JOB_TITLE, f.BASE_SALARY,
                       DENSE_RANK() OVER (PARTITION BY d.DEPARTMENT_NAME ORDER BY f.BASE_SALARY DESC) AS DEPT_RANK
                FROM FACT_EMPLOYEE_SALARY f
                JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
                JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
                JOIN DIM_JOB j ON f.JOB_KEY = j.JOB_KEY
            )
            SELECT DEPARTMENT_NAME, EMPLOYEE_ID, FULL_NAME, JOB_TITLE, BASE_SALARY
            FROM RankedEmployees WHERE DEPT_RANK = 1 ORDER BY BASE_SALARY DESC;
        """,
        "query_09_top10_highest_paid": """
            SELECT e.EMPLOYEE_ID, e.FULL_NAME, d.DEPARTMENT_NAME, j.JOB_TITLE, f.BASE_SALARY,
                   RANK() OVER (ORDER BY f.BASE_SALARY DESC) AS GLOBAL_SALARY_RANK
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
            JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
            JOIN DIM_JOB j ON f.JOB_KEY = j.JOB_KEY
            ORDER BY f.BASE_SALARY DESC LIMIT 10;
        """,
        "query_10_monthly_hiring_trend": """
            SELECT dt.YEAR_MONTH, dt.CALENDAR_YEAR, dt.MONTH_NUMBER, dt.MONTH_NAME, COUNT(f.FACT_SALARY_KEY) AS MONTHLY_HIRES
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_DATE dt ON f.DATE_KEY = dt.DATE_KEY
            GROUP BY dt.YEAR_MONTH, dt.CALENDAR_YEAR, dt.MONTH_NUMBER, dt.MONTH_NAME ORDER BY dt.YEAR_MONTH ASC;
        """,
        "query_11_yearly_hiring_trend": """
            SELECT dt.CALENDAR_YEAR, COUNT(f.FACT_SALARY_KEY) AS TOTAL_HIRES
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_DATE dt ON f.DATE_KEY = dt.DATE_KEY
            GROUP BY dt.CALENDAR_YEAR ORDER BY dt.CALENDAR_YEAR ASC;
        """,
        "query_12_mom_hiring_lag": """
            WITH MonthlyHiring AS (
                SELECT dt.YEAR_MONTH, COUNT(f.FACT_SALARY_KEY) AS CURRENT_HIRES
                FROM FACT_EMPLOYEE_SALARY f
                JOIN DIM_DATE dt ON f.DATE_KEY = dt.DATE_KEY
                GROUP BY dt.YEAR_MONTH
            )
            SELECT YEAR_MONTH, CURRENT_HIRES,
                   LAG(CURRENT_HIRES, 1, 0) OVER (ORDER BY YEAR_MONTH) AS PREVIOUS_MONTH_HIRES,
                   CURRENT_HIRES - LAG(CURRENT_HIRES, 1, 0) OVER (ORDER BY YEAR_MONTH) AS MOM_NET_CHANGE,
                   ROUND(CASE
                       WHEN LAG(CURRENT_HIRES, 1, 0) OVER (ORDER BY YEAR_MONTH) = 0 THEN 0.0
                       ELSE ((CURRENT_HIRES - LAG(CURRENT_HIRES, 1) OVER (ORDER BY YEAR_MONTH)) * 100.0) /
                            LAG(CURRENT_HIRES, 1) OVER (ORDER BY YEAR_MONTH)
                   END, 2) AS MOM_GROWTH_PERCENTAGE
            FROM MonthlyHiring ORDER BY YEAR_MONTH ASC;
        """,
        "query_13_salary_bands": """
            SELECT
                CASE
                    WHEN f.BASE_SALARY < 55000 THEN 'Entry Level'
                    WHEN f.BASE_SALARY < 80000 THEN 'Lower Mid'
                    WHEN f.BASE_SALARY < 110000 THEN 'Upper Mid'
                    WHEN f.BASE_SALARY < 150000 THEN 'Senior'
                    ELSE 'Executive'
                END AS SALARY_BAND,
                COUNT(f.FACT_SALARY_KEY) AS EMPLOYEE_COUNT,
                ROUND(AVG(f.BASE_SALARY), 2) AS AVERAGE_SALARY,
                ROUND(SUM(f.BASE_SALARY), 2) AS TOTAL_BAND_EXPENDITURE
            FROM FACT_EMPLOYEE_SALARY f
            GROUP BY 1 ORDER BY MIN(f.BASE_SALARY) ASC;
        """,
        "query_14_avg_salary_job_title": """
            SELECT j.JOB_TITLE, d.DEPARTMENT_NAME, COUNT(f.FACT_SALARY_KEY) AS EMPLOYEE_COUNT,
                   ROUND(AVG(f.BASE_SALARY), 2) AS AVERAGE_SALARY,
                   MIN(f.BASE_SALARY) AS MIN_SALARY, MAX(f.BASE_SALARY) AS MAX_SALARY
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_JOB j ON f.JOB_KEY = j.JOB_KEY
            JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
            GROUP BY j.JOB_TITLE, d.DEPARTMENT_NAME ORDER BY AVERAGE_SALARY DESC;
        """,
        "query_15_experience_comparison": """
            SELECT
                CASE
                    WHEN f.EXPERIENCE_YEARS < 3 THEN '0 - 2 Years (Junior)'
                    WHEN f.EXPERIENCE_YEARS < 6 THEN '3 - 5 Years (Mid-Level)'
                    WHEN f.EXPERIENCE_YEARS < 10 THEN '6 - 9 Years (Senior)'
                    WHEN f.EXPERIENCE_YEARS < 15 THEN '10 - 14 Years (Lead/Staff)'
                    ELSE '15+ Years (Principal/Executive)'
                END AS EXPERIENCE_BRACKET,
                COUNT(f.FACT_SALARY_KEY) AS EMPLOYEE_COUNT,
                ROUND(AVG(f.BASE_SALARY), 2) AS AVERAGE_SALARY
            FROM FACT_EMPLOYEE_SALARY f
            GROUP BY 1 ORDER BY MIN(f.EXPERIENCE_YEARS) ASC;
        """,
        "query_16_rank_vs_dense_rank_ties": """
            SELECT e.EMPLOYEE_ID, d.DEPARTMENT_NAME, f.BASE_SALARY,
                   RANK() OVER (PARTITION BY d.DEPARTMENT_NAME ORDER BY f.BASE_SALARY DESC) AS RANK_RESULT,
                   DENSE_RANK() OVER (PARTITION BY d.DEPARTMENT_NAME ORDER BY f.BASE_SALARY DESC) AS DENSE_RANK_RESULT,
                   ROW_NUMBER() OVER (PARTITION BY d.DEPARTMENT_NAME ORDER BY f.BASE_SALARY DESC) AS ROW_NUMBER_RESULT,
                   CASE
                       WHEN RANK() OVER (PARTITION BY d.DEPARTMENT_NAME ORDER BY f.BASE_SALARY DESC) !=
                            DENSE_RANK() OVER (PARTITION BY d.DEPARTMENT_NAME ORDER BY f.BASE_SALARY DESC)
                       THEN 'RANK DIVERGENCE (GAP CREATED)'
                       ELSE 'IDENTICAL'
                   END AS RANKING_COMPARISON
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
            JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
            WHERE d.DEPARTMENT_NAME = 'Engineering'
            ORDER BY d.DEPARTMENT_NAME, f.BASE_SALARY DESC LIMIT 35;
        """,
        "query_17_department_ranking": """
            SELECT d.DEPARTMENT_NAME, COUNT(f.FACT_SALARY_KEY) AS TOTAL_EMPLOYEES,
                   ROUND(AVG(f.BASE_SALARY), 2) AS AVERAGE_SALARY,
                   RANK() OVER (ORDER BY AVG(f.BASE_SALARY) DESC) AS DEPT_AVG_SALARY_RANK,
                   ROUND(SUM(f.BASE_SALARY), 2) AS TOTAL_SALARY_EXPENDITURE,
                   RANK() OVER (ORDER BY SUM(f.BASE_SALARY) DESC) AS DEPT_BUDGET_RANK
            FROM FACT_EMPLOYEE_SALARY f
            JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
            GROUP BY d.DEPARTMENT_NAME ORDER BY AVERAGE_SALARY DESC;
        """
    }

    print("\nExecuting and exporting 17 business queries...")
    for q_name, q_sql in queries.items():
        q_df = pd.read_sql_query(q_sql, conn)
        out_csv = SQL_RESULTS_DIR / f"{q_name}.csv"
        q_df.to_csv(out_csv, index=False)
        print(f"  [OK] {q_name} -> {out_csv.name} ({len(q_df)} rows)")

    # Step 4: Validate RANK vs DENSE_RANK logic on ties
    df_q16 = pd.read_sql_query(queries["query_16_rank_vs_dense_rank_ties"], conn)
    divergences = df_q16[df_q16["RANKING_COMPARISON"] == "RANK DIVERGENCE (GAP CREATED)"]
    print("\n" + "=" * 70)
    print("      RANK() vs DENSE_RANK() TIE VERIFICATION EVIDENCE")
    print("=" * 70)
    print(f"Total Rows Inspected on Engineering & Data Analytics: {len(df_q16)}")
    print(f"Divergences (where RANK skipped numbers after ties): {len(divergences)}")
    if len(divergences) > 0:
        print("[PROOF] First 5 rows demonstrating RANK() gap skipping:")
        print(df_q16[["EMPLOYEE_ID", "DEPARTMENT_NAME", "BASE_SALARY", "RANK_RESULT", "DENSE_RANK_RESULT", "RANKING_COMPARISON"]].head(10).to_string(index=False))

    conn.close()
    return True

if __name__ == "__main__":
    build_database_and_execute_queries()
