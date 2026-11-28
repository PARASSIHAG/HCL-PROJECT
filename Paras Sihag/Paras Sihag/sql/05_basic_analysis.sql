-- ============================================================================
-- SCRIPT 05: BASIC BUSINESS ANALYSIS QUERIES (Q01 - Q07)
-- Project: Salary and Hiring Trends by Department (Experiment 11)
-- Developer: Paras Sihag | ABES Engineering College
-- ============================================================================

-- QUERY 01: Total Number of Employees
-- Business Objective: Determine enterprise active workforce baseline.
SELECT 
    COUNT(*) AS TOTAL_EMPLOYEES
FROM FACT_EMPLOYEE_SALARY;

-- QUERY 02: Total Hiring Records
-- Business Objective: Count distinct historical employee talent acquisitions.
SELECT 
    COUNT(DISTINCT EMPLOYEE_KEY) AS TOTAL_HIRED_EMPLOYEES
FROM FACT_EMPLOYEE_SALARY;

-- QUERY 03: Overall Enterprise Average Salary
-- Business Objective: Establish enterprise-wide compensation benchmark.
SELECT 
    ROUND(AVG(BASE_SALARY), 2) AS OVERALL_AVG_SALARY
FROM FACT_EMPLOYEE_SALARY;

-- QUERY 04: Minimum and Maximum Salary
-- Business Objective: Identify absolute boundaries of corporate compensation range.
SELECT 
    ROUND(MIN(BASE_SALARY), 2) AS MINIMUM_SALARY,
    ROUND(MAX(BASE_SALARY), 2) AS MAXIMUM_SALARY,
    ROUND(MAX(BASE_SALARY) - MIN(BASE_SALARY), 2) AS SALARY_SPREAD
FROM FACT_EMPLOYEE_SALARY;

-- QUERY 05: Total Corporate Salary Expenditure
-- Business Objective: Calculate cumulative annual base compensation liabilities.
SELECT 
    ROUND(SUM(BASE_SALARY), 2) AS TOTAL_SALARY_EXPENDITURE
FROM FACT_EMPLOYEE_SALARY;

-- QUERY 06: Total Number of Operating Departments
-- Business Objective: Count active distinct business units in the corporate structure.
SELECT 
    COUNT(DISTINCT d.DEPARTMENT_NAME) AS TOTAL_DEPARTMENTS
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_ID = d.DEPARTMENT_ID;

-- QUERY 07: Department-wise Employee Distribution and Headcount Share
-- Business Objective: Evaluate organizational headcount allocation across departments.
SELECT 
    d.DEPARTMENT_NAME,
    COUNT(f.FACT_ID) AS EMPLOYEE_COUNT,
    ROUND(COUNT(f.FACT_ID) * 100.0 / SUM(COUNT(f.FACT_ID)) OVER (), 2) AS HEADCOUNT_PERCENTAGE
FROM FACT_EMPLOYEE_SALARY f
JOIN DIM_DEPARTMENT d ON f.DEPARTMENT_ID = d.DEPARTMENT_ID
GROUP BY d.DEPARTMENT_NAME
ORDER BY EMPLOYEE_COUNT DESC;
