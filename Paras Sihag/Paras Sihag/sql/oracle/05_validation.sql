-- ============================================================================
-- SCRIPT: 05_validation.sql
-- PROJECT: Salary and Hiring Trends by Department (Experiment 11)
-- AUTHOR: Paras Sihag | ABES Engineering College
-- RDBMS: Oracle Database 19c / 21c
-- DESCRIPTION: Integrity validation assertions to confirm zero anomalies.
-- ============================================================================

-- 1. Verify Zero Duplicate Employee IDs in Dimension
SELECT EMPLOYEE_ID, COUNT(*) AS OCCURRENCES
FROM DIM_EMPLOYEE
GROUP BY EMPLOYEE_ID
HAVING COUNT(*) > 1;

-- 2. Verify Zero Future Hire Dates in Calendar Dimension
SELECT COUNT(*) AS FUTURE_HIRE_COUNT
FROM DIM_DATE
WHERE FULL_DATE > TO_DATE('2025-12-31', 'YYYY-MM-DD');

-- 3. Verify Salary Ties Exist to Validate RANK vs DENSE_RANK
SELECT d.DEPARTMENT_NAME, f.BASE_SALARY, COUNT(*) AS TIED_EMPLOYEE_COUNT
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
GROUP BY d.DEPARTMENT_NAME, f.BASE_SALARY
HAVING COUNT(*) > 1
ORDER BY TIED_EMPLOYEE_COUNT DESC;

-- 4. Verify Fact Table Foreign Key Integrity (Orphan Records Check)
SELECT COUNT(*) AS ORPHAN_FACT_RECORDS
FROM FACT_EMPLOYEE_SALARY f
LEFT JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
LEFT JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_KEY = d.DEPARTMENT_KEY
LEFT JOIN DIM_JOB j ON f.JOB_KEY = j.JOB_KEY
LEFT JOIN DIM_DATE dt ON f.DATE_KEY = dt.DATE_KEY
LEFT JOIN DIM_LOCATION l ON f.LOCATION_KEY = l.LOCATION_KEY
WHERE e.EMPLOYEE_KEY IS NULL
   OR d.DEPARTMENT_KEY IS NULL
   OR j.JOB_KEY IS NULL
   OR dt.DATE_KEY IS NULL
   OR l.LOCATION_KEY IS NULL;

-- 5. Reconcile Total Headcount and Expenditure
SELECT
    COUNT(*)               AS TOTAL_FACT_ROWS,
    SUM(BASE_SALARY)       AS TOTAL_EXPENDITURE,
    ROUND(AVG(BASE_SALARY), 2) AS OVERALL_AVG_SALARY
FROM FACT_EMPLOYEE_SALARY;
