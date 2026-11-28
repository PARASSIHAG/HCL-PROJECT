-- ============================================================================
-- SCRIPT: 04_business_queries.sql
-- PROJECT: Salary and Hiring Trends by Department (Experiment 11)
-- AUTHOR: Paras Sihag | ABES Engineering College
-- RDBMS: Oracle Database 19c / 21c
-- DESCRIPTION: 17 production-grade business analytical queries covering
--              aggregations, window functions (RANK, DENSE_RANK, LAG),
--              ranking analysis, ties verification, and temporal hiring.
-- ============================================================================

-- ----------------------------------------------------------------------------
-- QUERY 1: Average Salary by Department
-- ----------------------------------------------------------------------------
SELECT
    d.DEPARTMENT_NAME,
    COUNT(f.FACT_SALARY_KEY)            AS TOTAL_EMPLOYEES,
    ROUND(AVG(f.BASE_SALARY), 2)        AS AVERAGE_SALARY
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
GROUP BY d.DEPARTMENT_NAME
ORDER BY AVERAGE_SALARY DESC;

-- ----------------------------------------------------------------------------
-- QUERY 2: Lowest Salary by Department
-- ----------------------------------------------------------------------------
SELECT
    d.DEPARTMENT_NAME,
    MIN(f.BASE_SALARY)                  AS MINIMUM_SALARY
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
GROUP BY d.DEPARTMENT_NAME
ORDER BY MINIMUM_SALARY ASC;

-- ----------------------------------------------------------------------------
-- QUERY 3: Highest Salary by Department
-- ----------------------------------------------------------------------------
SELECT
    d.DEPARTMENT_NAME,
    MAX(f.BASE_SALARY)                  AS MAXIMUM_SALARY
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
GROUP BY d.DEPARTMENT_NAME
ORDER BY MAXIMUM_SALARY DESC;

-- ----------------------------------------------------------------------------
-- QUERY 4: Employee Count by Department
-- ----------------------------------------------------------------------------
SELECT
    d.DEPARTMENT_NAME,
    COUNT(f.FACT_SALARY_KEY)            AS HEADCOUNT,
    ROUND(COUNT(f.FACT_SALARY_KEY) * 100.0 / SUM(COUNT(f.FACT_SALARY_KEY)) OVER (), 2) AS HEADCOUNT_PCT
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
GROUP BY d.DEPARTMENT_NAME
ORDER BY HEADCOUNT DESC;

-- ----------------------------------------------------------------------------
-- QUERY 5: Total Salary Expenditure by Department
-- ----------------------------------------------------------------------------
SELECT
    d.DEPARTMENT_NAME,
    SUM(f.BASE_SALARY)                  AS TOTAL_SALARY_EXPENDITURE,
    ROUND(SUM(f.BASE_SALARY) * 100.0 / SUM(SUM(f.BASE_SALARY)) OVER (), 2) AS BUDGET_SHARE_PCT
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
GROUP BY d.DEPARTMENT_NAME
ORDER BY TOTAL_SALARY_EXPENDITURE DESC;

-- ----------------------------------------------------------------------------
-- QUERY 6: Intra-Department Salary Ranking Using RANK()
-- Notice: Tied salaries share the same rank, and subsequent ranks are SKIPPED.
-- ----------------------------------------------------------------------------
SELECT
    e.EMPLOYEE_ID,
    e.FULL_NAME,
    d.DEPARTMENT_NAME,
    f.BASE_SALARY,
    RANK() OVER (
        PARTITION BY d.DEPARTMENT_NAME
        ORDER BY f.BASE_SALARY DESC
    ) AS SALARY_RANK
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
ORDER BY d.DEPARTMENT_NAME, SALARY_RANK ASC;

-- ----------------------------------------------------------------------------
-- QUERY 7: Intra-Department Salary Ranking Using DENSE_RANK()
-- Notice: Tied salaries share the same rank, and subsequent ranks are NOT SKIPPED.
-- ----------------------------------------------------------------------------
SELECT
    e.EMPLOYEE_ID,
    e.FULL_NAME,
    d.DEPARTMENT_NAME,
    f.BASE_SALARY,
    DENSE_RANK() OVER (
        PARTITION BY d.DEPARTMENT_NAME
        ORDER BY f.BASE_SALARY DESC
    ) AS SALARY_DENSE_RANK
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
ORDER BY d.DEPARTMENT_NAME, SALARY_DENSE_RANK ASC;

-- ----------------------------------------------------------------------------
-- QUERY 8: Highest Paid Employee in Every Department
-- ----------------------------------------------------------------------------
WITH RankedEmployees AS (
    SELECT
        e.EMPLOYEE_ID,
        e.FULL_NAME,
        d.DEPARTMENT_NAME,
        j.JOB_TITLE,
        f.BASE_SALARY,
        DENSE_RANK() OVER (
            PARTITION BY d.DEPARTMENT_NAME
            ORDER BY f.BASE_SALARY DESC
        ) AS DEPT_RANK
    FROM FACT_EMPLOYEE_SALARY f
    JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
    JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
    JOIN DIM_JOB j ON f.JOB_KEY = j.JOB_KEY
)
SELECT
    DEPARTMENT_NAME,
    EMPLOYEE_ID,
    FULL_NAME,
    JOB_TITLE,
    BASE_SALARY
FROM RankedEmployees
WHERE DEPT_RANK = 1
ORDER BY BASE_SALARY DESC;

-- ----------------------------------------------------------------------------
-- QUERY 9: Top 10 Highest Paid Employees in the Enterprise
-- ----------------------------------------------------------------------------
SELECT
    e.EMPLOYEE_ID,
    e.FULL_NAME,
    d.DEPARTMENT_NAME,
    j.JOB_TITLE,
    f.BASE_SALARY,
    RANK() OVER (ORDER BY f.BASE_SALARY DESC) AS GLOBAL_SALARY_RANK
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
JOIN DIM_JOB j ON f.JOB_KEY = j.JOB_KEY
ORDER BY f.BASE_SALARY DESC
FETCH FIRST 10 ROWS ONLY;

-- ----------------------------------------------------------------------------
-- QUERY 10: Monthly Hiring Trend
-- ----------------------------------------------------------------------------
SELECT
    dt.YEAR_MONTH,
    dt.CALENDAR_YEAR,
    dt.MONTH_NUMBER,
    dt.MONTH_NAME,
    COUNT(f.FACT_SALARY_KEY) AS MONTHLY_HIRES
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DATE dt ON f.DATE_KEY = dt.DATE_KEY
GROUP BY dt.YEAR_MONTH, dt.CALENDAR_YEAR, dt.MONTH_NUMBER, dt.MONTH_NAME
ORDER BY dt.YEAR_MONTH ASC;

-- ----------------------------------------------------------------------------
-- QUERY 11: Yearly Hiring Trend
-- ----------------------------------------------------------------------------
SELECT
    dt.CALENDAR_YEAR,
    COUNT(f.FACT_SALARY_KEY) AS TOTAL_HIRES,
    ROUND(COUNT(f.FACT_SALARY_KEY) * 100.0 / SUM(COUNT(f.FACT_SALARY_KEY)) OVER (), 2) AS PCT_OF_TOTAL
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DATE dt ON f.DATE_KEY = dt.DATE_KEY
GROUP BY dt.CALENDAR_YEAR
ORDER BY dt.CALENDAR_YEAR ASC;

-- ----------------------------------------------------------------------------
-- QUERY 12: Month-over-Month (MoM) Hiring Changes Using LAG()
-- ----------------------------------------------------------------------------
WITH MonthlyHiring AS (
    SELECT
        dt.YEAR_MONTH,
        COUNT(f.FACT_SALARY_KEY) AS CURRENT_HIRES
    FROM FACT_EMPLOYEE_SALARY f
    JOIN DIM_DATE dt ON f.DATE_KEY = dt.DATE_KEY
    GROUP BY dt.YEAR_MONTH
)
SELECT
    YEAR_MONTH,
    CURRENT_HIRES,
    LAG(CURRENT_HIRES, 1, 0) OVER (ORDER BY YEAR_MONTH) AS PREVIOUS_MONTH_HIRES,
    CURRENT_HIRES - LAG(CURRENT_HIRES, 1, 0) OVER (ORDER BY YEAR_MONTH) AS MOM_NET_CHANGE,
    ROUND(
        CASE
            WHEN LAG(CURRENT_HIRES, 1, 0) OVER (ORDER BY YEAR_MONTH) = 0 THEN 0.0
            ELSE ((CURRENT_HIRES - LAG(CURRENT_HIRES, 1) OVER (ORDER BY YEAR_MONTH)) * 100.0) /
                 LAG(CURRENT_HIRES, 1) OVER (ORDER BY YEAR_MONTH)
        END, 2
    ) AS MOM_GROWTH_PERCENTAGE
FROM MonthlyHiring
ORDER BY YEAR_MONTH ASC;

-- ----------------------------------------------------------------------------
-- QUERY 13: Salary Band Classification Using CASE
-- ----------------------------------------------------------------------------
SELECT
    CASE
        WHEN f.BASE_SALARY < 55000 THEN 'Entry Level'
        WHEN f.BASE_SALARY < 80000 THEN 'Lower Mid'
        WHEN f.BASE_SALARY < 110000 THEN 'Upper Mid'
        WHEN f.BASE_SALARY < 150000 THEN 'Senior'
        ELSE 'Executive'
    END AS SALARY_BAND,
    COUNT(f.FACT_SALARY_KEY)        AS EMPLOYEE_COUNT,
    ROUND(AVG(f.BASE_SALARY), 2)    AS AVERAGE_SALARY,
    SUM(f.BASE_SALARY)              AS TOTAL_BAND_EXPENDITURE,
    ROUND(COUNT(f.FACT_SALARY_KEY) * 100.0 / SUM(COUNT(f.FACT_SALARY_KEY)) OVER (), 2) AS BAND_HEADCOUNT_PCT
FROM FACT_EMPLOYEE_SALARY f
GROUP BY
    CASE
        WHEN f.BASE_SALARY < 55000 THEN 'Entry Level'
        WHEN f.BASE_SALARY < 80000 THEN 'Lower Mid'
        WHEN f.BASE_SALARY < 110000 THEN 'Upper Mid'
        WHEN f.BASE_SALARY < 150000 THEN 'Senior'
        ELSE 'Executive'
    END
ORDER BY MIN(f.BASE_SALARY) ASC;

-- ----------------------------------------------------------------------------
-- QUERY 14: Average Salary by Job Title
-- ----------------------------------------------------------------------------
SELECT
    j.JOB_TITLE,
    d.DEPARTMENT_NAME,
    COUNT(f.FACT_SALARY_KEY)        AS EMPLOYEE_COUNT,
    ROUND(AVG(f.BASE_SALARY), 2)    AS AVERAGE_SALARY,
    MIN(f.BASE_SALARY)              AS MIN_SALARY,
    MAX(f.BASE_SALARY)              AS MAX_SALARY
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_JOB j ON f.JOB_KEY = j.JOB_KEY
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
GROUP BY j.JOB_TITLE, d.DEPARTMENT_NAME
ORDER BY AVERAGE_SALARY DESC;

-- ----------------------------------------------------------------------------
-- QUERY 15: Experience-wise Salary Comparison (Tenure / Experience Tiers)
-- ----------------------------------------------------------------------------
SELECT
    CASE
        WHEN f.EXPERIENCE_YEARS < 3 THEN '0 - 2 Years (Junior)'
        WHEN f.EXPERIENCE_YEARS < 6 THEN '3 - 5 Years (Mid-Level)'
        WHEN f.EXPERIENCE_YEARS < 10 THEN '6 - 9 Years (Senior)'
        WHEN f.EXPERIENCE_YEARS < 15 THEN '10 - 14 Years (Lead/Staff)'
        ELSE '15+ Years (Principal/Executive)'
    END AS EXPERIENCE_BRACKET,
    COUNT(f.FACT_SALARY_KEY)        AS EMPLOYEE_COUNT,
    ROUND(AVG(f.BASE_SALARY), 2)    AS AVERAGE_SALARY,
    ROUND(MEDIAN(f.BASE_SALARY), 2) AS MEDIAN_SALARY
FROM FACT_EMPLOYEE_SALARY f
GROUP BY
    CASE
        WHEN f.EXPERIENCE_YEARS < 3 THEN '0 - 2 Years (Junior)'
        WHEN f.EXPERIENCE_YEARS < 6 THEN '3 - 5 Years (Mid-Level)'
        WHEN f.EXPERIENCE_YEARS < 10 THEN '6 - 9 Years (Senior)'
        WHEN f.EXPERIENCE_YEARS < 15 THEN '10 - 14 Years (Lead/Staff)'
        ELSE '15+ Years (Principal/Executive)'
    END
ORDER BY MIN(f.EXPERIENCE_YEARS) ASC;

-- ----------------------------------------------------------------------------
-- QUERY 16: Verification of RANK() vs DENSE_RANK() with Tied Salaries
-- Explicitly highlights the mathematical difference where ties occur.
-- ----------------------------------------------------------------------------
SELECT
    e.EMPLOYEE_ID,
    d.DEPARTMENT_NAME,
    f.BASE_SALARY,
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
ORDER BY d.DEPARTMENT_NAME, f.BASE_SALARY DESC
FETCH FIRST 35 ROWS ONLY;

-- ----------------------------------------------------------------------------
-- QUERY 17: Department Salary Ranking (Aggregated Departmental Ranks)
-- ----------------------------------------------------------------------------
SELECT
    d.DEPARTMENT_NAME,
    COUNT(f.FACT_SALARY_KEY)            AS TOTAL_EMPLOYEES,
    ROUND(AVG(f.BASE_SALARY), 2)        AS AVERAGE_SALARY,
    RANK() OVER (ORDER BY AVG(f.BASE_SALARY) DESC) AS DEPT_AVG_SALARY_RANK,
    SUM(f.BASE_SALARY)                  AS TOTAL_SALARY_EXPENDITURE,
    RANK() OVER (ORDER BY SUM(f.BASE_SALARY) DESC) AS DEPT_BUDGET_RANK
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
GROUP BY d.DEPARTMENT_NAME
ORDER BY AVERAGE_SALARY DESC;
