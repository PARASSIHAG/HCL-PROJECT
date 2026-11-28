# Complete Viva Voce Questions & Answers (50+ Questions)
**Experiment 11: Salary and Hiring Trends by Department**  
**Student Name:** Paras Sihag | **College:** ABES Engineering College  
**Domain:** HR & Education Analytics | **Target:** Academic Viva & Technical Interviews  

---

## Part 1: Python & Pandas Analytics (10 Questions)

### Q1: Why did you choose Pandas for the data cleansing pipeline?
**Answer:** Pandas provides vectorised array operations, robust missing-value handling, flexible datetime parsing, and seamless group-by aggregations. This allows our pipeline to process 1,000+ records deterministically in milliseconds with complete audit logging.

### Q2: How did you detect and handle duplicate employee IDs?
**Answer:** We used `df.duplicated(subset=['EmployeeID'], keep='first')`. The first legitimate entry was retained, while all duplicate rows were quarantined to `reports/rejected_records.csv` and logged in `reports/data_quality_log.csv`.

### Q3: Why is standardising department names essential?
**Answer:** In raw transactional datasets, department names often have erratic casing or whitespace (e.g., `' sales '`, `'SALES'`, `'sales'`). Without string trimming and title casing, Pandas and SQL treat them as distinct departments, creating fragmented aggregations and inaccurate averages.

### Q4: How did you identify future hire dates?
**Answer:** We established an audit anchor benchmark date (`2025-12-31`). Any hire date exceeding this date was flagged using datetime comparison and quarantined to avoid distorting historical recruitment metrics.

### Q5: How did you ensure salary ties were not accidentally removed during deduplication?
**Answer:** Deduplication was strictly restricted to the unique business key `EmployeeID`. Deduplication was never executed on the `Salary` column, ensuring all genuine compensation ties were preserved for ranking analysis.

### Q6: What is the difference between `mean()` and `median()` in compensation analysis?
**Answer:** `mean()` calculates the arithmetic average but is highly sensitive to extreme outliers (such as C-level executive compensation). `median()` identifies the 50th percentile, providing a robust measure of central tendency for typical employee compensation.

### Q7: How did you engineer the `SalaryBand` feature?
**Answer:** Using a custom classification function applied via `.apply()`, mapping annual salary into five discrete corporate tiers: Entry Level ($0–$55k), Lower Mid ($55k–$80k), Upper Mid ($80k–$110k), Senior ($110k–$150k), and Executive ($150k+).

### Q8: How did you calculate employee tenure?
**Answer:** Tenure was derived dynamically by calculating the difference between the audit benchmark date (`2025-12-31`) and `HireDate`, converted to years by dividing by 365.25 and rounding to one decimal place.

### Q9: How does Pandas implement SQL window ranking functions?
**Answer:** Pandas provides `.groupby('Department')['Salary'].rank()`. Specifying `method='min'` replicates SQL `RANK()`, while `method='dense'` replicates SQL `DENSE_RANK()`, and `method='first'` replicates `ROW_NUMBER()`.

### Q10: How did you manage memory and performance during dataset generation?
**Answer:** We used fixed random seeds (`seed=42`) with NumPy vectorised distributions rather than iterative Python loops, generating 1,000+ records with clean data typing in under 0.2 seconds.

---

## Part 2: Oracle SQL & Relational Databases (10 Questions)

### Q11: What is the difference between `RANK()`, `DENSE_RANK()`, and `ROW_NUMBER()`?
**Answer:**
- `ROW_NUMBER()` assigns contiguous, unique sequential integers ($1, 2, 3, \dots$) regardless of ties.
- `RANK()` assigns identical ranks to tied values but skips subsequent numbers ($1, 1, 1 \dots \to 4$).
- `DENSE_RANK()` assigns identical ranks to tied values without skipping subsequent numbers ($1, 1, 1 \dots \to 2$).

### Q12: Why did you use `PARTITION BY` in your ranking queries?
**Answer:** `PARTITION BY Department` resets the ranking window for each department independently, enabling intra-departmental salary hierarchies rather than one global ranking.

### Q13: How does the `LAG()` window function assist in hiring trend analysis?
**Answer:** `LAG(MonthlyHires, 1)` accesses the previous month's recruitment count within an ordered chronological partition, allowing direct calculation of Month-over-Month (MoM) net changes and growth percentages without self-joins.

### Q14: What is the benefit of a Kimball Star Schema over a single flat staging table?
**Answer:** A Star Schema separates numerical facts (`FactEmployeeSalary`) from descriptive context (`DimDepartment`, `DimJob`, `DimDate`). This eliminates redundancy, enforces referential integrity via foreign keys, and speeds up analytical slice-and-dice queries in Power BI and SQL.

### Q15: What CHECK constraints did you implement in Oracle DDL?
**Answer:** We implemented `CHECK (BASE_SALARY > 0)`, `CHECK (EXPERIENCE_YEARS >= 0)`, `CHECK (HIRE_DATE <= DATE '2025-12-31')`, and `CHECK (PERFORMANCE_SCORE BETWEEN 1 AND 5)`.

### Q16: How did you index the fact table for analytical performance?
**Answer:** We created composite B-tree indexes on `(DEPARTMENT_KEY, BASE_SALARY DESC)` for rapid intra-departmental window rankings, and on `(DATE_KEY, BASE_SALARY)` for fast time-series rollups.

### Q17: What is the purpose of the staging table `STG_HR_EMPLOYEES`?
**Answer:** The staging table provides a landing zone where cleaned CSV records are loaded before undergoing surrogate key resolution and dimensional mapping into the Star Schema.

### Q18: What is a Common Table Expression (CTE) and where did you use it?
**Answer:** A CTE (`WITH ... AS (...)`) defines a temporary named result set. We used CTEs in `query_08`, `query_12`, and `query_16` to structure multi-stage aggregations like calculating lag baselines before computing percentage changes.

### Q19: Why was SQLite selected as the local database fallback?
**Answer:** SQLite 3.25+ natively supports SQL window functions (`RANK`, `DENSE_RANK`, `LAG`, `OVER()`), providing full functional equivalence with Oracle SQL without requiring an external database server during offline evaluation.

### Q20: How did you verify fact-to-dimension referential integrity?
**Answer:** We executed left join queries from `FACT_EMPLOYEE_SALARY` to all dimension tables looking for null primary keys. An orphan count of zero proved 100% key integrity.

---

## Part 3: Microsoft Power BI & DAX (10 Questions)

### Q21: What is the difference between an Implicit and Explicit measure in Power BI?
**Answer:** An implicit measure is generated automatically when dragging a numeric column into a visual (e.g., auto-sum). An explicit measure is formulated using DAX (e.g., `[Total Salary Expenditure] = SUM(...)`), ensuring consistent formatting, reusable business logic, and strict filter context control.

### Q22: Why should all DAX measures reside in a dedicated calculation table?
**Answer:** Storing measures in a `_Measures` table isolates business logic from underlying schema columns, preventing clutter and simplifying model navigation.

### Q23: How does `ALLSELECTED()` differ from `ALL()` in DAX?
**Answer:** `ALL()` clears all filters on a table or column across the entire data model. `ALLSELECTED()` clears inner visual filters while preserving filters applied externally via slicers.

### Q24: Why is it necessary to Mark `DimDate` as a Date Table?
**Answer:** Marking as a Date Table ensures Power BI disables automatic hidden date hierarchies, enforcing the use of the conformed date dimension and enabling accurate time intelligence calculations like `DATEADD`.

### Q25: How did you implement dynamic Month-over-Month hiring growth in DAX?
**Answer:** Using `DATEADD('DimDate'[FullDate], -1, MONTH)` inside `CALCULATE([Total Employees])` to compute the prior month baseline, then using `DIVIDE()` to calculate growth safely without divide-by-zero errors.

### Q26: What filter direction was configured in the Star Schema?
**Answer:** Unidirectional (Single) cross-filtering from dimension tables (1) to the fact table (*). Bidirectional filtering was avoided to eliminate ambiguity and prevent performance degradation.

### Q27: How does drill-through functionality benefit executive HR users?
**Answer:** It allows an executive reviewing high-level departmental KPIs on Page 1 to right-click a specific department and drill through to Page 3, filtering hiring trends and staff rosters for that department automatically.

### Q28: How were salary bands modeled in Power BI?
**Answer:** Either through calculated columns using DAX `SWITCH(TRUE(), ...)` or by linking a disconnected threshold configuration table via `KEEPFILTERS()`.

### Q29: How did you ensure consistent visual formatting across all 4 report pages?
**Answer:** By applying a corporate theme JSON palette (Navy `#1B365D`, Teal `#008080`, Coral `#E06D53`), standardized typography, card padding, and aligned visual containers.

### Q30: How did you verify DAX measure calculations?
**Answer:** By cross-checking DAX outputs against our automated Python assertions and SQL query results, ensuring identical figures ($125,796.28 average salary, $128,312,210.32 total budget).

---

## Part 4: Microsoft Excel & Financial Modeling (10 Questions)

### Q31: Which native Excel formulas did you use in the Department Summary sheet?
**Answer:** `=COUNTIFS()` for headcount, `=AVERAGEIFS()` for mean wage, `=SUMIFS()` for total payroll, `=MINIFS()` for minimum salary, and `=MAXIFS()` for maximum salary.

### Q32: Why use `AVERAGEIFS` instead of manual subtotaling?
**Answer:** `AVERAGEIFS` dynamically links to the `Cleaned Data` table using criteria matching, automatically recalculating if data is filtered or expanded.

### Q33: How does Power Query handle automated data transformation in Excel?
**Answer:** Power Query records sequential M-code transformation steps (promoted headers, type casting, duplicate removal, row filtering) that re-execute deterministically upon workbook refresh.

### Q34: What is the advantage of using structured Excel Tables (`ListObject`)?
**Answer:** Structured tables enable readable column formulas (e.g., `[@[Salary]]`), automatic formula propagation, dynamic range expansion, and structured referencing in Pivot Tables.

### Q35: How did you prevent `#DIV/0!` errors in Excel percentage formulas?
**Answer:** By wrapping ratio formulas in `=IFERROR(value, 0.00%)` or conditional checks `=IF(denominator = 0, 0, numerator / denominator)`.

### Q36: What is a Cross-Tabulation Pivot Table?
**Answer:** A two-dimensional matrix that displays one categorical variable on rows (Department) and another on columns (SalaryBand), with aggregated employee counts in intersecting cells.

### Q37: How did you reconcile Excel total payroll with Python?
**Answer:** `=SUM('Cleaned Data'!G2:G1021)` returned `$128,312,210.32`, matching the Python sum and SQL fact table sum down to the cent.

### Q38: How does Conditional Formatting improve executive scanning in Excel?
**Answer:** Soft color scales and data bars visually highlight high-expenditure departments and compensation outliers without cluttering cell values.

### Q39: What is the purpose of the KPI Dashboard sheet in Excel?
**Answer:** It aggregates executive metric cards and reconciles totals from the analytical sheets against source records.

### Q40: Can Excel replicate SQL window ranking?
**Answer:** Yes, modern Excel supports `=RANK.EQ()`, `=RANK.AVG()`, and dynamic array functions like `=SORTBY()`, allowing similar ranking demonstrations.

---

## Part 5: Project-Specific & Viva Defense (10 Questions)

### Q41: Why did you choose this project?
**Answer:** Departmental compensation equity and talent acquisition velocity are fundamental enterprise data analytics challenges. The project combines Python ETL, relational Star Schema modeling, advanced SQL window functions, and multi-platform business intelligence.

### Q42: What is the official problem statement in exactly three sentences?
**Answer:** Modern enterprises experience significant workforce attrition, budgetary inefficiencies, and compliance risks when compensation structures, departmental recruitment velocity, and salary equity lack empirical visibility. This project resolves these challenges by constructing an end-to-end data analytics and business intelligence pipeline that ingests, cleanses, standardizes, and models departmental compensation and hiring records. By deploying advanced SQL window ranking functions, parametric statistical evaluations, and interactive multi-dimensional dashboards, the system delivers actionable workforce planning insights to optimize departmental salary expenditures and forecast strategic hiring trends.

### Q43: Which department has the highest average salary and why?
**Answer:** Legal has the highest average salary ($148,543.67), driven by specialized corporate counsel credentials, followed closely by Engineering ($144,049.54).

### Q44: Which department has the largest total payroll expenditure?
**Answer:** Engineering accounts for $39,325,524.42 (30.65% of total payroll liability) due to having both high compensation and the largest workforce (273 employees).

### Q45: What happens when compensation values tie when using `RANK()` vs `DENSE_RANK()`?
**Answer:** In Engineering, 31 employees share the top compensation tier ($240,000.00). `RANK()` assigns Rank 1 to all 31 and skips to Rank 32 for the next employee. `DENSE_RANK()` assigns Rank 1 to all 31 and assigns Rank 2 to the next employee without skipping.

### Q46: How did you identify seasonal hiring patterns?
**Answer:** By aggregating hires into calendar months and evaluating month-over-month percentage changes using `LAG()`, identifying stable recruitment across all quarters averaging ~10.6 hires/month.

### Q47: What was the correlation between experience and salary?
**Answer:** A strong positive Pearson correlation ($r \approx 0.61$), demonstrating clear pay-for-experience progression across the organization.

### Q48: What data quality anomalies were deliberately tested?
**Answer:** We tested 10 scenarios: duplicate employee IDs, salary ties, future hire dates, missing salaries, missing departments, negative salaries, negative experience, inconsistent department casing, invalid date formats, and conflicting duplicate records.

### Q49: What are the primary limitations of the current analysis?
**Answer:** The dataset reflects base compensation only (excluding bonuses, equity, and benefits) and treats employee records as single-snapshot annual figures rather than real-time payroll ledger entries.

### Q50: How is this project industry-ready?
**Answer:** It features production-grade modular Python packages, enterprise Oracle DDL, automated test suites (15/15 passed), a cross-engine reconciliation audit, interactive Streamlit and Power BI dashboards, and a 10-sheet financial Excel workbook.

---

## 3-Minute Viva Presentation Script

> "Good morning, respected evaluators. My name is Paras Sihag, a 2nd-year B.Tech Data Analytics student at ABES Engineering College. Today, I present Experiment 11: **Salary and Hiring Trends by Department**.
> 
> In competitive enterprises, compensation and talent acquisition drive organizational performance. However, unmonitored salary disparities and hiring spikes create budgetary liabilities.
> 
> To address this, I built an end-to-end data analytics pipeline:
> First, my Python cleansing engine ingests 1,034 raw records, quarantines 14 anomalies (duplicates, future dates, invalid values), and standardizes 1,020 clean employee records while strictly preserving salary ties.
> 
> Second, I designed a Kimball Star Schema with a central fact table and five dimension tables. Using Oracle SQL and SQLite window functions, I proved that when 31 engineers share the top salary of $240k, `RANK()` skips 30 positions jumping to Rank 32, whereas `DENSE_RANK()` maintains unbroken sequence integrity, assigning Rank 2.
> 
> Third, I built an automated testing suite that runs 15 tests, achieving a 100% pass rate. Crucially, my cross-engine reconciliation proves that Python, SQL, Excel, and Power BI compute an identical total payroll of **$128,312,210.32** with zero discrepancy.
> 
> Finally, I delivered four reporting interfaces: an interactive Streamlit dashboard, a 10-sheet Excel workbook with native formulas, a four-page Power BI executive report, and an automated ReportLab PDF report.
> 
> Thank you, and I look forward to your questions."
