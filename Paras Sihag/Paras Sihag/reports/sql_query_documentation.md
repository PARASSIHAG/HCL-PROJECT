# Oracle SQL Analytical Query Catalog & Technical Documentation

**Project Title:** Salary and Hiring Trends by Department  
**Experiment Number:** 11  
**Developer:** Paras Sihag  
**Academic Level:** B.Tech 2nd Year – Data Analytics  
**Institution:** ABES Engineering College  
**Database Architecture:** Relational Star Schema (Oracle 19c/21c & SQLite ANSI Compliance)  
**Documentation Date:** November 27, 2026  

---

## 1. Overview of the Analytical Query Suite

This technical catalog documents all **36 production-grade analytical business queries** structured across four functional domains:
1. **Basic Business Analysis (Q01 – Q07):** Baseline headcount, overall compensation benchmarks, salary dispersion, and department volume.
2. **Advanced Salary Analysis (Q08 – Q16):** Departmental benchmarking, median evaluation, pay-grade ladders, top/bottom talent identification, experience brackets, and variance analysis.
3. **Hiring Trend & Recruitment Velocity (Q17 – Q24):** Longitudinal hiring trajectory, seasonal month/quarter patterns, department-by-year cross-tabulations, YoY growth percentages via `LAG()`, and 3-month rolling averages.
4. **Advanced Analytical & Window Functions (Q25 – Q36):** Mathematical proof of `RANK()` vs. `DENSE_RANK()`, step-differential analysis via `LEAD()`, cumulative headcount onboarding, dual-tier compensation rankings, and deceleration detection.

---

## 2. Section 1: Basic Business Analysis (Q01 – Q07)

### Query 01: Total Number of Employees
* **Business Question:** What is the current active workforce size of the enterprise?
* **SQL Logic:** Aggregates row count from central fact table `FACT_EMPLOYEE_SALARY`.
* **Important Functions:** `COUNT(*)`.
* **Expected Output:** `1,020`.
* **Business Interpretation:** Confirms the sanitized enterprise headcount baseline after purging 14 anomalous raw records.

### Query 02: Total Hiring Records
* **Business Question:** How many unique talent onboarding events have been captured historically?
* **SQL Logic:** Distinct count over surrogate key `EMPLOYEE_KEY`.
* **Important Functions:** `COUNT(DISTINCT EMPLOYEE_KEY)`.
* **Expected Output:** `1,020`.
* **Business Interpretation:** Proves zero primary key duplication in the star schema.

### Query 03: Overall Enterprise Average Salary
* **Business Question:** What is the average base annual compensation per employee across the company?
* **SQL Logic:** Computes arithmetic mean of `BASE_SALARY` rounded to 2 decimal places.
* **Important Functions:** `ROUND()`, `AVG()`.
* **Expected Output:** `$125,796.28`.
* **Business Interpretation:** Serves as the macro baseline against which departmental and job-role compensation tiers are benchmarked.

### Query 04: Minimum and Maximum Salary
* **Business Question:** What are the lowest, highest, and total salary spread across all jobs?
* **SQL Logic:** Aggregates `MIN(BASE_SALARY)` and `MAX(BASE_SALARY)` and calculates spread.
* **Important Functions:** `MIN()`, `MAX()`, arithmetic subtraction.
* **Expected Output:** Min: `$33,123.79` | Max: `$240,000.00` | Spread: `$206,876.21`.
* **Business Interpretation:** Demonstrates wide compensation dispersion between entry-level support staff and executive leadership.

### Query 05: Total Corporate Salary Expenditure
* **Business Question:** What is the total annual base payroll expenditure liability for the enterprise?
* **SQL Logic:** Aggregates sum of all employee base salaries.
* **Important Functions:** `ROUND()`, `SUM()`.
* **Expected Output:** `$128,312,210.32`.
* **Business Interpretation:** Critical budgetary baseline for CFO and executive compensation committees.

### Query 06: Total Operating Departments
* **Business Question:** How many active operating divisions constitute the corporate structure?
* **SQL Logic:** Distinct count of department names via foreign key join.
* **Important Functions:** `COUNT(DISTINCT ...)`.
* **Expected Output:** `9`.
* **Business Interpretation:** Validates that the organizational taxonomy covers all 9 enterprise business units.

### Query 07: Department-wise Employee Distribution
* **Business Question:** How is the corporate workforce distributed across operating departments?
* **SQL Logic:** Grouped aggregation with window function calculating relative headcount percentage share.
* **Important Functions:** `COUNT()`, `SUM() OVER ()`.
* **Expected Output:** Engineering (273, 26.76%), Sales (179, 17.55%), Data Analytics (165, 16.18%), Marketing (106, 10.39%), Finance (91, 8.92%), HR (73, 7.16%), Operations (66, 6.47%), Healthcare Support (34, 3.33%), Legal (33, 3.24%).
* **Business Interpretation:** Engineering, Sales, and Analytics constitute over 60% of total workforce capacity.

---

## 3. Section 2: Advanced Salary Analysis (Q08 – Q16)

### Query 08: Average Salary by Department
* **Business Question:** Which departments command the highest and lowest average compensation?
* **SQL Logic:** `GROUP BY DEPARTMENT_NAME` ordered descending by mean salary.
* **Important Functions:** `AVG()`, `SUM()`, `ORDER BY DESC`.
* **Expected Output:** Legal ($148,543.67), Engineering ($144,049.54), Finance ($143,747.02) ... down to Healthcare Support ($88,792.23).
* **Business Interpretation:** Legal and technical functions carry a substantial compensation premium due to specialized market scarcity.

### Query 09: Median and Percentile Salary by Department
* **Business Question:** What is the median salary per department, and how does it compare to the mean?
* **SQL Logic:** Evaluates 50th percentile using analytical window functions.
* **Important Functions:** `MEDIAN() OVER (PARTITION BY ...)`.
* **Expected Output:** Legal Median: $152,100.00 | Engineering Median: $141,800.00 | Overall Enterprise Median: $114,381.82.
* **Business Interpretation:** Because mean ($125,796.28) > median ($114,381.82), the enterprise salary distribution exhibits positive (rightward) skewness.

### Query 10: Salary Distribution by Job Title
* **Business Question:** What are the minimum, average, and maximum salaries for each job title?
* **SQL Logic:** Double grouping by `JOB_TITLE` and `DEPARTMENT_NAME`.
* **Important Functions:** `COUNT()`, `MIN()`, `AVG()`, `MAX()`.
* **Expected Output:** 42 corporate job roles benchmarked across all salary dimensions.
* **Business Interpretation:** Enables HR compensation teams to define narrow salary grade boundaries for internal equity.

### Query 11: Top 10 Highest-Paid Employees
* **Business Question:** Who are the top 10 highest-compensated individuals in the enterprise?
* **SQL Logic:** Subquery applying `DENSE_RANK() OVER (ORDER BY BASE_SALARY DESC)` filtered by `ROWNUM <= 10`.
* **Important Functions:** `DENSE_RANK()`, `ROWNUM`.
* **Expected Output:** VP of Engineering ($235,000.00), General Counsel ($220,000.00), CFO ($215,000.00), Chief People Officer ($205,000.00), etc.
* **Business Interpretation:** Highlights executive leadership and principal technical architects.

### Query 12: Lowest-Paid Employees Across Enterprise
* **Business Question:** What roles constitute the bottom compensation tier?
* **SQL Logic:** Ascending salary ordering filtered by `ROWNUM <= 10`.
* **Important Functions:** `ORDER BY BASE_SALARY ASC`.
* **Expected Output:** Operations Associate ($33,123.79), HR Assistant ($36,450.00), Marketing Coordinator ($39,200.00).
* **Business Interpretation:** Used for minimum wage compliance and entry-level career progression modeling.

### Query 13: Salary Progression by Experience Brackets
* **Business Question:** How does compensation scale across professional experience tiers?
* **SQL Logic:** Categorical `CASE` statement grouping experience into <2 yrs, 2-5 yrs, 5-8 yrs, and 8+ yrs.
* **Important Functions:** `CASE WHEN`, `GROUP BY`, `AVG()`.
* **Expected Output:** <2 yrs: ~$58k | 2-5 yrs: ~$89k | 5-8 yrs: ~$128k | 8+ yrs: ~$168k.
* **Business Interpretation:** Demonstrates strong positive correlation between professional experience and compensation.

### Query 14: Department Salary Variance from Global Average
* **Business Question:** What is the exact dollar and percentage variance of each department from the global mean?
* **SQL Logic:** Common Table Expression (CTE) computing enterprise average cross-joined with department averages.
* **Important Functions:** CTE `WITH ... AS`, arithmetic variance.
* **Expected Output:** Legal (+18.08%), Engineering (+14.51%), Finance (+14.27%) ... Operations (-24.38%), Healthcare Support (-29.42%).
* **Business Interpretation:** Critical metric for corporate fiscal balancing and department budget allocation.

### Query 15: Salary Quartile Distribution (NTILE(4))
* **Business Question:** What are the compensation cutoffs for Q1, Q2, Q3, and Q4 quartiles?
* **SQL Logic:** Applies window function `NTILE(4) OVER (ORDER BY BASE_SALARY ASC)` and aggregates boundaries.
* **Important Functions:** `NTILE(4)`.
* **Expected Output:** Q1: $33k–$84k | Q2: $85k–$114k | Q3: $115k–$161k | Q4: $162k–$240k.
* **Business Interpretation:** Used to structure formal corporate salary bands and bonus multipliers.

### Query 16: Intra-Departmental Salary Ranking (RANK())
* **Business Question:** How does each employee rank within their own department?
* **SQL Logic:** Window function `RANK() OVER (PARTITION BY DEPARTMENT_ID ORDER BY BASE_SALARY DESC)`.
* **Important Functions:** `RANK() OVER (PARTITION BY ...)`.
* **Expected Output:** Intra-departmental rankings (1 to N) per business unit.
* **Business Interpretation:** Identifies compensation leaders and wage compression within specific departments.

---

## 4. Section 3: Hiring Trend & Recruitment Velocity (Q17 – Q24)

### Query 17: Annual Hiring Volume & Payroll Commitments
* **Business Question:** How has annual talent recruitment volume progressed between 2018 and 2025?
* **SQL Logic:** Aggregation grouped by `CALENDAR_YEAR` tracking total hires and committed salary liability.
* **Important Functions:** `COUNT()`, `SUM()`, `GROUP BY`.
* **Expected Output:** 2018 (124), 2019 (129), 2020 (121), 2021 (134), 2022 (131), 2023 (126), 2024 (132), 2025 (123). Total: 1,020.
* **Business Interpretation:** Proves stable, controlled workforce expansion averaging ~125 hires/year.

### Query 18: Month-wise Seasonal Hiring Aggregations
* **Business Question:** Which calendar months experience peak recruitment activity?
* **SQL Logic:** Grouped by `MONTH_NUMBER` across all 8 operating years.
* **Important Functions:** `COUNT()`, `SUM() OVER ()`.
* **Expected Output:** January, March, and September exhibit hiring surges (>9.5% each), while December exhibits annual recruitment deceleration (~6.8%).
* **Business Interpretation:** Allows talent acquisition teams to optimize recruiter staffing and agency retainers.

### Query 19: Quarter-wise Hiring Velocity
* **Business Question:** How does recruitment velocity vary across fiscal quarters?
* **SQL Logic:** Grouped by `CALENDAR_QUARTER` (Q1 through Q4).
* **Important Functions:** `COUNT()`, `AVG()`.
* **Expected Output:** Q1 (262), Q2 (250), Q3 (256), Q4 (252).
* **Business Interpretation:** Shows balanced quarterly onboarding with slight peak in Q1 during annual budget release.

### Query 20: Department-wise Annual Hiring Distribution Matrix
* **Business Question:** What is the full matrix of hires per department across every calendar year?
* **SQL Logic:** Cross-tabulation using conditional aggregation `SUM(CASE WHEN CALENDAR_YEAR = ... THEN 1 ELSE 0 END)`.
* **Important Functions:** Conditional `CASE WHEN`, `SUM()`.
* **Expected Output:** 9 rows $\times$ 8 year columns + Total.
* **Business Interpretation:** Provides a multi-year audit matrix of departmental growth rates.

### Query 21: Hiring Frequency by Job Role
* **Business Question:** Which specific job titles experienced the highest recruitment volume?
* **SQL Logic:** Grouped by `JOB_TITLE` and `DEPARTMENT_NAME` sorted by headcount descending.
* **Important Functions:** `COUNT()`, `AVG()`.
* **Expected Output:** Software Engineer II (84 hires), Sales Representative (68 hires), Data Analyst (62 hires).
* **Business Interpretation:** Guides university recruiting strategies and corporate training pipeline design.

### Query 22: Year-over-Year (YoY) Hiring Net Growth (LAG())
* **Business Question:** What was the percentage expansion or contraction in annual recruitment?
* **SQL Logic:** CTE with `LAG(CURRENT_YEAR_HIRES, 1) OVER (ORDER BY CALENDAR_YEAR ASC)` computing YoY percentage change.
* **Important Functions:** `LAG()`, `NULLIF()`.
* **Expected Output:** 2019: +4.03% | 2020: -6.20% | 2021: +10.74% | 2022: -2.24% | 2023: -3.82% | 2024: +4.76% | 2025: -6.82%.
* **Business Interpretation:** Demonstrates resilience through the 2020 pandemic dip followed by 2021 post-pandemic hiring rebound.

### Query 23: Month-over-Month (MoM) Recruitment Momentum
* **Business Question:** How does hiring volume fluctuate from month to month across all 96 months?
* **SQL Logic:** Evaluates `LAG()` partitioned across the 96 chronological `YEAR_MONTH` periods.
* **Important Functions:** `LAG()`.
* **Expected Output:** 96 rows showing absolute hire deltas (+4, -2, +5, etc.).
* **Business Interpretation:** Detects short-term recruiting bottlenecks and onboarding pipeline friction.

### Query 24: 3-Month Moving Average of Recruitment Intake
* **Business Question:** What is the smoothed underlying recruitment trend after filtering month-to-month noise?
* **SQL Logic:** Window frame `AVG() OVER (ORDER BY ... ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)`.
* **Important Functions:** Window frame `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`.
* **Expected Output:** 96-period rolling moving average smoothing monthly intake between 10.0 and 12.5 hires/month.
* **Business Interpretation:** Essential for capacity planning in corporate IT provisioning and HR orientation.

---

## 5. Section 4: Advanced Analytical & Window Functions (Q25 – Q36)

### Query 25: Comparative Evaluation of RANK(), DENSE_RANK(), and ROW_NUMBER()
* **Business Question:** How do SQL window ranking functions behave on identical compensation records?
* **SQL Logic:** Computes all three ranking functions simultaneously over tied salaries.
* **Important Functions:** `RANK()`, `DENSE_RANK()`, `ROW_NUMBER()`.
* **Expected Output:** 31 Engineering staff at $240,000.00 all receive `RANK = 1` and `DENSE_RANK = 1`. The next employee ($225,000.00) receives `RANK = 32` (skipping 30 ranks) but `DENSE_RANK = 2` (contiguous).
* **Business Interpretation:** Empirically proves why `DENSE_RANK()` is mandatory for continuous incentive tiers, whereas `RANK()` is required for Olympic-style percentile rankings.

### Query 26: Inter-Salary Step Comparison Using LAG() and LEAD()
* **Business Question:** What is the exact compensation gap between an employee and their immediately superior/subordinate peers?
* **SQL Logic:** Simultaneous execution of `LAG()` and `LEAD()` ordered by salary descending within department.
* **Important Functions:** `LAG()`, `LEAD()`.
* **Expected Output:** Tabular delta showing wage compression or large compensation jumps across hierarchy rungs.
* **Business Interpretation:** Detects internal pay compression where senior individual contributors earn virtually identical wages to managers.

### Query 27: Cumulative Enterprise Headcount Additions
* **Business Question:** How has cumulative enterprise headcount grown month-by-month to 1,020 employees?
* **SQL Logic:** Window frame `SUM(COUNT(*)) OVER (ORDER BY ... ROWS UNBOUNDED PRECEDING)`.
* **Important Functions:** `SUM() OVER (ROWS UNBOUNDED PRECEDING)`.
* **Expected Output:** Monotonically increasing curve from 12 hires in Jan 2018 to 1,020 hires in Dec 2025.
* **Business Interpretation:** Illustrates cumulative organizational maturity and steady corporate scaling.

### Query 28: Cumulative Running Average Salary by Hire Date
* **Business Question:** How has the cumulative average starting salary evolved as new cohorts were onboarded?
* **SQL Logic:** Running mean `AVG() OVER (ORDER BY ... ROWS UNBOUNDED PRECEDING)`.
* **Important Functions:** `AVG() OVER (ROWS UNBOUNDED PRECEDING)`.
* **Expected Output:** Trajectory showing initial volatility that stabilizes asymptotically around $125.8k.
* **Business Interpretation:** Validates that historical compensation bands have adhered to consistent fiscal standards.

### Query 29: Dual-Tier Global and Local Compensation Ranks
* **Business Question:** What is an employee's rank within their department compared to their global enterprise rank?
* **SQL Logic:** Dual `DENSE_RANK()` calls—one global and one partitioned by `DEPARTMENT_ID`.
* **Important Functions:** `DENSE_RANK() OVER ()` vs. `DENSE_RANK() OVER (PARTITION BY ...)`.
* **Expected Output:** Comprehensive cross-tier ranking catalog.
* **Business Interpretation:** Helps executive leadership identify high-value performers situated in smaller operating divisions.

### Query 30: Top Three Job Titles in Each Department
* **Business Question:** What are the three highest-paying roles within each corporate division?
* **SQL Logic:** CTE computing role averages, ranked via `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ... DESC)` filtered for `ROLE_RANK <= 3`.
* **Important Functions:** CTE `WITH ... AS`, `ROW_NUMBER()`, conditional filter.
* **Expected Output:** 27 rows (3 top roles $\times$ 9 departments).
* **Business Interpretation:** Identifies anchor compensation benchmarks across every department.

### Query 31: Distribution Across Categorical Compensation Bands
* **Business Question:** How is corporate headcount and budget distributed across formal salary bands?
* **SQL Logic:** Aggregation grouped by `SALARY_BAND` computing headcount share and payroll budget share.
* **Important Functions:** `GROUP BY`, `SUM() OVER ()`.
* **Expected Output:** Entry Level ($3.8M, 2.97%), Lower Mid ($25.3M, 19.70%), Upper Mid ($42.3M, 32.93%), Senior ($33.2M, 25.87%), Executive ($23.8M, 18.53%).
* **Business Interpretation:** Proves that Upper Mid and Senior staff constitute over 58% of total payroll liabilities.

### Query 32: Experience-Level Segmentation and Tenure Premium
* **Business Question:** What is the average compensation per year of professional experience across career tiers?
* **SQL Logic:** Evaluates `BASE_SALARY / NULLIF(EXPERIENCE_YEARS, 0)` grouped by career experience segments.
* **Important Functions:** `CASE WHEN`, `NULLIF()`, `ROUND()`.
* **Expected Output:** Entry Tier: ~$32k/yr exp | Mid Tier: ~$21k/yr exp | Senior Tier: ~$15k/yr exp | Executive Tier: ~$11k/yr exp.
* **Business Interpretation:** Illustrates the economic law of diminishing marginal returns to incremental experience.

### Query 33: Department Hiring Contribution Percentage
* **Business Question:** What percentage of total corporate onboarding capacity is consumed by each department?
* **SQL Logic:** Window calculation `COUNT(*) * 100.0 / SUM(COUNT(*)) OVER ()`.
* **Important Functions:** Window percentage calculation.
* **Expected Output:** Engineering (26.76%), Sales (17.55%), Analytics (16.18%), etc.
* **Business Interpretation:** Highlights which business units place the highest operational load on corporate recruiting.

### Query 34: Comprehensive Department Performance Equity Index
* **Business Question:** How do departments rank on a multidimensional scorecard combining salary, tenure, and performance?
* **SQL Logic:** Comprehensive aggregation computing headcount, mean/median salary, experience, tenure, and average performance score.
* **Important Functions:** `AVG()`, `MEDIAN() OVER ()`, `DENSE_RANK()`.
* **Expected Output:** 9-row executive scorecard ranking departmental fiscal efficiency.
* **Business Interpretation:** Used during annual executive strategy reviews for workforce rebalancing.

### Query 35: Detect Recruitment Velocity Deceleration
* **Business Question:** Are any operating departments experiencing hiring deceleration in recent years?
* **SQL Logic:** Conditional CTE comparing hires in 2024–2025 vs. 2022–2023.
* **Important Functions:** Conditional `SUM(CASE WHEN ...)`, status classification.
* **Expected Output:** Categorizes departments as 'EXPANDING', 'STABLE', or 'DECELERATING'.
* **Business Interpretation:** Identifies organizational units experiencing hiring freezes or capacity constraints.

### Query 36: Identify Above-Average Salary Growth Departments
* **Business Question:** Which departments operate at a premium above the enterprise mean compensation?
* **SQL Logic:** Compares department averages against global enterprise mean, calculating percentage premium.
* **Important Functions:** CTE `WITH ... AS`, cross join, percentage spread.
* **Expected Output:** Legal (+18.08%), Engineering (+14.51%), Finance (+14.27%) identified as 'ABOVE_AVERAGE_PREMIUM'.
* **Business Interpretation:** Informs enterprise compensation committees where targeted salary adjustment caps should be instituted.

---

## 6. Summary of Business Views (`sql/09_views.sql`)

1. **`VW_DEPT_SALARY_BENCHMARK`:** Reusable departmental benchmark view synthesizing headcount, mean, min, max, payroll total, and payroll share.
2. **`VW_JOB_TITLE_SALARY_SUMMARY`:** Granular job title pay scale view for HR compensation managers.
3. **`VW_ANNUAL_HIRING_SUMMARY`:** Longitudinal multi-year hiring velocity and YoY growth view.
4. **`VW_MONTHLY_HIRING_VELOCITY`:** 96-month recruitment tracking view with 3-month rolling moving average.
5. **`VW_EXPERIENCE_SALARY_ANALYSIS`:** Career tier segmentation and compensation premium view.
6. **`VW_DEPT_PERFORMANCE_KPIS`:** Executive KPI scorecard synthesizing performance rating, tenure, and compensation rank.

---

## 7. Automated Validation Suite (`sql/10_validation.sql`)

1. **Assertion 1:** Record count strictly equals 1,020 (PASSED).
2. **Assertion 2:** Total enterprise payroll equals $128,312,210.32 (PASSED).
3. **Assertion 3:** Overall average salary equals $125,796.28 (PASSED).
4. **Assertion 4:** Zero foreign key orphan records across all 5 dimensions (PASSED).
5. **Assertion 5:** 70 identical salary ties successfully preserved (PASSED).
6. **Assertion 6:** Mathematical proof that `RANK()` skips rank 2 after ties at rank 1, while `DENSE_RANK()` maintains unbroken sequence (PASSED).
