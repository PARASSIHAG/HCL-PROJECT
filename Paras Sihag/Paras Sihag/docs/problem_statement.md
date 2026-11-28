# Problem Statement and KPI Definitions
**Experiment 11 – Salary and Hiring Trends by Department**  
**Student Name:** Paras Sihag  
**Academic Level:** B.Tech 2nd Year – Data Analytics  
**College:** ABES Engineering College  
**Domain:** HR and Education Analytics  

---

## 1. Official Problem Statement (Exactly Three Sentences)

Modern enterprises experience significant workforce attrition, budgetary inefficiencies, and compliance risks when compensation structures, departmental recruitment velocity, and salary equity lack empirical visibility. This project resolves these challenges by constructing an end-to-end data analytics and business intelligence pipeline that ingests, cleanses, standardizes, and models departmental compensation and hiring records. By deploying advanced SQL window ranking functions, parametric statistical evaluations, and interactive multi-dimensional dashboards, the system delivers actionable workforce planning insights to optimize departmental salary expenditures and forecast strategic hiring trends.

---

## 2. Measurable Project Objectives

1. **Objective 1 (Data Ingestion & Integrity):** Ingest raw HR transactional datasets containing 1,000+ records and systematically flag, log, and isolate anomalies (duplicate IDs, future hire dates, salary ties, missing values) with 100% auditability.
2. **Objective 2 (Departmental Compensation Benchmarking):** Compute exact department-wise average, median, minimum, maximum, and total salary expenditures, reconciling Python results against SQL and Excel with zero numerical discrepancy.
3. **Objective 3 (Window Ranking Differentiation):** Demonstrate and statistically validate the mathematical difference between Oracle SQL `RANK()` and `DENSE_RANK()` window functions when evaluating departmental salary hierarchies with tied compensation values.
4. **Objective 4 (Temporal Recruitment Velocity Tracking):** Quantify monthly and year-over-year (YoY) hiring trajectories using SQL `LAG()` analytical functions to identify seasonal recruitment surges and departmental expansion rates.
5. **Objective 5 (Compensation Band Segmentation):** Formulate rule-based categorical salary bands (Entry Level, Lower Mid, Upper Mid, Senior, Executive) to map workforce compensation distributions across business units.
6. **Objective 6 (Experience-Compensation Correlation):** Quantify the empirical correlation between professional experience (tenure) and annual compensation across diverse job roles and educational qualifications.
7. **Objective 7 (Cross-Platform Model Validation):** Ensure 100% computational reconciliation across Python (Pandas), Oracle SQL / SQLite fallback, Microsoft Excel, and Power BI DAX calculations.
8. **Objective 8 (Executive Visual Reporting):** Design an enterprise-grade, four-page interactive business intelligence dashboard with dynamic slicers, drill-through workflows, and automated summary reports for senior HR leadership.

---

## 3. Core Business Questions Addressed

1. **Which department has the highest average salary?**  
   Identifies the business unit commanding the highest per-capita compensation package (e.g., Executive Leadership / Data Analytics / Engineering).
2. **Which department has the lowest average salary?**  
   Highlights potential compensation compression or operational labor focus (e.g., Administrative / Support).
3. **Which department has the highest employee count?**  
   Pinpoints the organization's largest operational workforce base.
4. **How many employees were hired each month?**  
   Measures recruitment velocity across chronological periods.
5. **How has hiring changed year by year?**  
   Tracks longitudinal enterprise headcount expansion or contraction.
6. **Which job titles receive the highest average salaries?**  
   Benchmarks individual job title market competitiveness within each department.
7. **How are employees distributed across salary bands?**  
   Assesses organizational pyramid structure (Entry vs Mid vs Senior vs Leadership).
8. **Which departments have the highest salary expenditure?**  
   Identifies the primary departmental drivers of total payroll liability.
9. **Does experience have a relationship with salary?**  
   Evaluates return on seniority and pay-for-experience equity across job families.
10. **Which employees have the highest salaries?**  
    Provides top-tier compensation auditability and executive governance.
11. **How do department-wise salary rankings compare?**  
    Compares intra-departmental rank distributions using `RANK()` vs `DENSE_RANK()`.
12. **Which months show the highest hiring activity?**  
    Isolates seasonal recruitment patterns to align HR talent acquisition capacity.

---

## 4. Mathematical KPI Definitions

### KPI 1: Total Active Headcount ($N$)
- **Mathematical Formula:** $N = \sum_{i=1}^{m} EmployeeID_i$ (Count of unique active employees)
- **Numerator:** Count of valid, non-duplicated active employee records
- **Denominator:** N/A (Discrete count)
- **Aggregation Method:** `COUNT(DISTINCT EmployeeID)`
- **Filters:** Exclude terminated employees if status is inactive; exclude rejected raw records.
- **Null Handling:** Reject or flag null employee identifiers.
- **Business Meaning:** Total productive human capital deployed in the enterprise.

### KPI 2: Total Salary Expenditure ($S_{total}$)
- **Mathematical Formula:** $S_{total} = \sum_{i=1}^{N} Salary_i$
- **Numerator:** Sum of base annual salary for all valid active employees
- **Denominator:** N/A
- **Aggregation Method:** `SUM(Salary)`
- **Filters:** Valid positive salaries ($Salary > 0$).
- **Null Handling:** Nulls strictly excluded from aggregation and logged in data quality audit.
- **Business Meaning:** Total annual fixed compensation cost committed to payroll.

### KPI 3: Departmental Average Salary ($\overline{S}_{dept}$)
- **Mathematical Formula:** $\overline{S}_{dept} = \frac{\sum_{i \in dept} Salary_i}{N_{dept}}$
- **Numerator:** Sum of annual salaries within department $dept$
- **Denominator:** Number of valid employees within department $dept$ ($N_{dept}$)
- **Aggregation Method:** `AVG(Salary)` grouped by `Department`
- **Filters:** $Salary > 0$, valid department assignment.
- **Null Handling:** Zero or negative values quarantined during cleaning.
- **Business Meaning:** The benchmark compensation level per employee in a given business unit.

### KPI 4: Departmental Median Salary ($\tilde{S}_{dept}$)
- **Mathematical Formula:** $\tilde{S}_{dept} = \text{Median}(\{Salary_i \mid i \in dept\})$
- **Numerator / Mechanism:** Middle value of sorted departmental salaries (50th percentile)
- **Denominator:** N/A
- **Aggregation Method:** `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY Salary)`
- **Filters:** Non-null positive salaries.
- **Null Handling:** Nulls omitted from ranking window.
- **Business Meaning:** Robust measure of central tendency unaffected by extreme executive compensation outliers.

### KPI 5: Department Salary Share (%)
- **Mathematical Formula:** $\text{Share}_{dept} = \frac{S_{total, dept}}{S_{total}} \times 100\%$
- **Numerator:** Total salary expenditure of department $dept$
- **Denominator:** Total enterprise salary expenditure ($S_{total}$)
- **Aggregation Method:** `(SUM(Salary) / SUM(SUM(Salary)) OVER ()) * 100`
- **Filters:** All valid enterprise records.
- **Null Handling:** Division by zero protected; handled as 0% if total is zero.
- **Business Meaning:** Departmental share of total company compensation budget.

### KPI 6: Monthly Hiring Velocity ($H_{m,y}$)
- **Mathematical Formula:** $H_{m,y} = \sum \mathbb{I}(\text{Year}(HireDate) = y \land \text{Month}(HireDate) = m)$
- **Numerator:** Count of employee onboarding events occurring in month $m$ of year $y$
- **Denominator:** N/A
- **Aggregation Method:** `COUNT(EmployeeID)` grouped by `Year`, `Month`
- **Filters:** Valid historical hire dates ($\le \text{CurrentDate}$). Future hire dates quarantined.
- **Null Handling:** Null hire dates flagged in data quality log.
- **Business Meaning:** Speed of organizational recruitment across calendar months.

### KPI 7: Month-over-Month (MoM) Hiring Growth ($\Delta H_{mom}$)
- **Mathematical Formula:** $\Delta H_{mom} = \frac{H_t - H_{t-1}}{H_{t-1}} \times 100\%$
- **Numerator:** Net change in onboarding count ($H_t - H_{t-1}$) where $H_{t-1} = \text{LAG}(H_t, 1)$
- **Denominator:** Prior month hiring count ($H_{t-1}$)
- **Aggregation Method:** Window analytical function with `LAG()`
- **Filters:** Consecutive calendar months.
- **Null Handling:** If $H_{t-1} = 0$ or null, display 0.0% or "Baseline Month".
- **Business Meaning:** Directional acceleration or slowdown in talent acquisition.

### KPI 8: Intra-Departmental Salary Rank ($Rank_{dept}$ vs $DenseRank_{dept}$)
- **Mathematical Formula:**
  - $RANK(): 1 + \sum_{j \ne i} \mathbb{I}(Salary_j > Salary_i)$
  - $DENSE\_RANK(): 1 + \sum_{distinct(Salary_j) > Salary_i} 1$
- **Numerator / Computation:** Window evaluation ordered descending by `Salary` partitioned by `Department`
- **Aggregation Method:** `RANK() OVER (PARTITION BY Department ORDER BY Salary DESC)` vs `DENSE_RANK() OVER (PARTITION BY Department ORDER BY Salary DESC)`
- **Filters:** Cleaned active departmental records.
- **Null Handling:** Ranked last or excluded.
- **Business Meaning:** Relative compensation hierarchy within peer groups; highlights compensation ties and gap anomalies.
