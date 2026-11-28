-- ============================================================================
-- SCRIPT 06: ADVANCED SALARY ANALYSIS QUERIES (Q08 - Q16)
-- Project: Salary and Hiring Trends by Department (Experiment 11)
-- Developer: Paras Sihag | ABES Engineering College
-- ============================================================================

-- QUERY 08: Average Salary by Department
-- Business Objective: Benchmark average annual compensation across departments.
SELECT 
    d.DEPARTMENT_NAME,
    COUNT(f.FACT_ID) AS HEADCOUNT,
    ROUND(AVG(f.BASE_SALARY), 2) AS AVERAGE_SALARY,
    ROUND(SUM(f.BASE_SALARY), 2) AS TOTAL_EXPENDITURE
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_ID = d.DEPARTMENT_ID
GROUP BY d.DEPARTMENT_NAME
ORDER BY AVERAGE_SALARY DESC;

-- QUERY 09: Median and Percentile Salary by Department
-- Business Objective: Calculate non-parametric central tendency to eliminate outlier bias.
SELECT DISTINCT
    d.DEPARTMENT_NAME,
    ROUND(MEDIAN(f.BASE_SALARY) OVER (PARTITION BY d.DEPARTMENT_ID), 2) AS MEDIAN_SALARY,
    ROUND(AVG(f.BASE_SALARY) OVER (PARTITION BY d.DEPARTMENT_ID), 2) AS MEAN_SALARY
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_ID = d.DEPARTMENT_ID
ORDER BY MEDIAN_SALARY DESC;

-- QUERY 10: Salary Distribution and Aggregations by Job Title
-- Business Objective: Establish competitive pay grades across corporate job roles.
SELECT 
    j.JOB_TITLE,
    d.DEPARTMENT_NAME,
    COUNT(f.FACT_ID) AS ROLE_HEADCOUNT,
    ROUND(MIN(f.BASE_SALARY), 2) AS MIN_SALARY,
    ROUND(AVG(f.BASE_SALARY), 2) AS AVG_SALARY,
    ROUND(MAX(f.BASE_SALARY), 2) AS MAX_SALARY
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_JOB j ON f.JOB_ID = j.JOB_ID
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_ID = d.DEPARTMENT_ID
GROUP BY j.JOB_TITLE, d.DEPARTMENT_NAME
ORDER BY AVG_SALARY DESC;

-- QUERY 11: Top 10 Highest-Paid Employees Across Enterprise
-- Business Objective: Identify key executive and principal engineering talent.
SELECT * FROM (
    SELECT 
        e.EMPLOYEE_ID,
        e.FULL_NAME,
        d.DEPARTMENT_NAME,
        j.JOB_TITLE,
        f.EXPERIENCE_YEARS,
        ROUND(f.BASE_SALARY, 2) AS BASE_SALARY,
        DENSE_RANK() OVER (ORDER BY f.BASE_SALARY DESC) AS SALARY_RANK
    FROM FACT_EMPLOYEE_SALARY f
    JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
    JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_ID = d.DEPARTMENT_ID
    JOIN DIM_JOB j ON f.JOB_ID = j.JOB_ID
    ORDER BY f.BASE_SALARY DESC
) WHERE ROWNUM <= 10;

-- QUERY 12: Lowest-Paid Employees Across Enterprise (Bottom 10)
-- Business Objective: Audit minimum wage compliance and entry-level salary grades.
SELECT * FROM (
    SELECT 
        e.EMPLOYEE_ID,
        e.FULL_NAME,
        d.DEPARTMENT_NAME,
        j.JOB_TITLE,
        f.EXPERIENCE_YEARS,
        ROUND(f.BASE_SALARY, 2) AS BASE_SALARY
    FROM FACT_EMPLOYEE_SALARY f
    JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
    JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_ID = d.DEPARTMENT_ID
    JOIN DIM_JOB j ON f.JOB_ID = j.JOB_ID
    ORDER BY f.BASE_SALARY ASC
) WHERE ROWNUM <= 10;

-- QUERY 13: Salary Progression Grouped by Professional Experience Brackets
-- Business Objective: Measure career tenure returns and compensation progression.
SELECT 
    CASE 
        WHEN f.EXPERIENCE_YEARS < 2 THEN '0 - 2 Years (Junior)'
        WHEN f.EXPERIENCE_YEARS < 5 THEN '2 - 5 Years (Associate)'
        WHEN f.EXPERIENCE_YEARS < 8 THEN '5 - 8 Years (Mid-Level)'
        ELSE '8+ Years (Senior / Principal)'
    END AS EXPERIENCE_BRACKET,
    COUNT(f.FACT_ID) AS EMPLOYEE_COUNT,
    ROUND(MIN(f.BASE_SALARY), 2) AS MIN_SALARY,
    ROUND(AVG(f.BASE_SALARY), 2) AS AVG_SALARY,
    ROUND(MAX(f.BASE_SALARY), 2) AS MAX_SALARY
FROM FACT_EMPLOYEE_SALARY f
GROUP BY 
    CASE 
        WHEN f.EXPERIENCE_YEARS < 2 THEN '0 - 2 Years (Junior)'
        WHEN f.EXPERIENCE_YEARS < 5 THEN '2 - 5 Years (Associate)'
        WHEN f.EXPERIENCE_YEARS < 8 THEN '5 - 8 Years (Mid-Level)'
        ELSE '8+ Years (Senior / Principal)'
    END
ORDER BY AVG_SALARY ASC;

-- QUERY 14: Department Salary Variance Compared to Enterprise Mean Benchmark
-- Business Objective: Pinpoint departments operating at premium or deficit relative to enterprise average.
WITH ENTERPRISE_BENCHMARK AS (
    SELECT AVG(BASE_SALARY) AS GLOBAL_AVG FROM FACT_EMPLOYEE_SALARY
)
SELECT 
    d.DEPARTMENT_NAME,
    ROUND(AVG(f.BASE_SALARY), 2) AS DEPT_AVG_SALARY,
    ROUND(b.GLOBAL_AVG, 2) AS ENTERPRISE_AVG_SALARY,
    ROUND(AVG(f.BASE_SALARY) - b.GLOBAL_AVG, 2) AS VARIANCE_FROM_GLOBAL_AVG,
    ROUND((AVG(f.BASE_SALARY) - b.GLOBAL_AVG) * 100.0 / b.GLOBAL_AVG, 2) AS VARIANCE_PERCENTAGE
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_ID = d.DEPARTMENT_ID
CROSS JOIN ENTERPRISE_BENCHMARK b
GROUP BY d.DEPARTMENT_NAME, b.GLOBAL_AVG
ORDER BY VARIANCE_FROM_GLOBAL_AVG DESC;

-- QUERY 15: Salary Quartile Distribution (NTILE(4) Analysis)
-- Business Objective: Segment enterprise compensation into four equal quartiles.
SELECT 
    QUARTILE,
    COUNT(*) AS EMPLOYEES_IN_QUARTILE,
    ROUND(MIN(BASE_SALARY), 2) AS QUARTILE_MIN,
    ROUND(AVG(BASE_SALARY), 2) AS QUARTILE_AVG,
    ROUND(MAX(BASE_SALARY), 2) AS QUARTILE_MAX
FROM (
    SELECT 
        BASE_SALARY,
        NTILE(4) OVER (ORDER BY BASE_SALARY ASC) AS QUARTILE
    FROM FACT_EMPLOYEE_SALARY
)
GROUP BY QUARTILE
ORDER BY QUARTILE ASC;

-- QUERY 16: Intra-Departmental Salary Ranking (Using RANK Window Function)
-- Business Objective: Rank compensation within each department partition.
SELECT 
    e.EMPLOYEE_ID,
    d.DEPARTMENT_NAME,
    j.JOB_TITLE,
    ROUND(f.BASE_SALARY, 2) AS BASE_SALARY,
    RANK() OVER (PARTITION BY f.DEPARTMENT_ID ORDER BY f.BASE_SALARY DESC) AS DEPT_SALARY_RANK
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_EMPLOYEE e ON f.EMPLOYEE_KEY = e.EMPLOYEE_KEY
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_ID = d.DEPARTMENT_ID
JOIN DIM_JOB j ON f.JOB_ID = j.JOB_ID
ORDER BY d.DEPARTMENT_NAME, DEPT_SALARY_RANK ASC;
