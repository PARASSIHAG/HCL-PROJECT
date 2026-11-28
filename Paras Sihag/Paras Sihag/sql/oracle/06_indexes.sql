-- ============================================================================
-- SCRIPT: 06_indexes.sql
-- PROJECT: Salary and Hiring Trends by Department (Experiment 11)
-- AUTHOR: Paras Sihag | ABES Engineering College
-- RDBMS: Oracle Database 19c / 21c
-- DESCRIPTION: B-tree and composite performance indexes on foreign keys
--              and analytical ranking columns.
-- ============================================================================

-- Indexes on Fact Table Foreign Keys
CREATE INDEX IDX_FACT_DEPT ON FACT_EMPLOYEE_SALARY (DEPARTMENT_KEY);
CREATE INDEX IDX_FACT_EMP ON FACT_EMPLOYEE_SALARY (EMPLOYEE_KEY);
CREATE INDEX IDX_FACT_JOB ON FACT_EMPLOYEE_SALARY (JOB_KEY);
CREATE INDEX IDX_FACT_DATE ON FACT_EMPLOYEE_SALARY (DATE_KEY);
CREATE INDEX IDX_FACT_LOC ON FACT_EMPLOYEE_SALARY (LOCATION_KEY);

-- Composite Index for Fast Department Salary Rankings (Window partitioning)
CREATE INDEX IDX_FACT_DEPT_SALARY ON FACT_EMPLOYEE_SALARY (DEPARTMENT_KEY, BASE_SALARY DESC);

-- Composite Index for Fast Temporal Trend Aggregation
CREATE INDEX IDX_FACT_DATE_SALARY ON FACT_EMPLOYEE_SALARY (DATE_KEY, BASE_SALARY);

-- Index on Dimension Natural Keys
CREATE INDEX IDX_DIM_EMP_ID ON DIM_EMPLOYEE (EMPLOYEE_ID);
CREATE INDEX IDX_DIM_DATE_YEARMONTH ON DIM_DATE (YEAR_MONTH);
CREATE INDEX IDX_DIM_DEPT_NAME ON DIM_DEPARTMENT (DEPARTMENT_NAME);
