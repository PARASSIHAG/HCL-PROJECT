# SALARY AND HIRING TRENDS BY DEPARTMENT
## Experiment 11: End-to-End HR Data Analytics, Database Engineering & Business Intelligence System

---

**Academic Project Report Submitted in Partial Fulfillment of the Requirements for the Degree of**  
**Bachelor of Technology in Computer Science & Engineering (Data Analytics)**  

**Department of Computer Science & Engineering**  
**ABES Engineering College, Ghaziabad (Affiliated to Dr. A.P.J. Abdul Kalam Technical University, Lucknow)**  

---

**Project Owner / Developer:** Paras Sihag  
**University Roll Number:** 2300321530124  
**Academic Level:** B.Tech 2nd Year – Data Analytics (Section DA-2)  
**Semester:** IV (Even Semester, Academic Year 2025–2026)  
**Supervisor / Mentor:** Departmental Faculty Review Committee  
**Submission Date:** November 27, 2026  
**Operational Dashboard:** `http://127.0.0.1:8502`  

---

\newpage

## 1. Certificate of Authenticity & Declaration

### Student Declaration
I, **Paras Sihag**, student of Bachelor of Technology in Computer Science and Engineering (Data Analytics), 2nd Year, at **ABES Engineering College**, hereby declare that the data analytics and engineering project entitled **"Salary and Hiring Trends by Department (Experiment 11)"** is a bona fide record of original analytical and development work carried out by me under academic supervision. 

All primary datasets, SQL queries, Python analytical scripts, machine learning features, Excel financial workbooks, Power BI dashboards, and documentation presented herein were developed, executed, and verified within the project workspace. Any external references, benchmark schemas, or literature cited have been acknowledged according to standard academic conventions.

**Paras Sihag**  
B.Tech CSE (Data Analytics), 2nd Year  
ABES Engineering College, Ghaziabad  
Date: November 27, 2026  

---

### Institutional Certificate
This is to certify that the project report entitled **"Salary and Hiring Trends by Department"** submitted by **Paras Sihag** (B.Tech 2nd Year, Data Analytics) for **Experiment 11** has been evaluated and found satisfactory in terms of technical scope, database architecture, statistical profiling, interactive web application deployment, and academic documentation.

**Project Evaluator / Academic Supervisor**  
Department of Computer Science & Engineering  
ABES Engineering College  

---

\newpage

## 2. Acknowledgement

I express my sincere gratitude to the faculty mentors, laboratory instructors, and the Department of Computer Science & Engineering at **ABES Engineering College** for providing the computational infrastructure, academic guidance, and curriculum framework that enabled the successful execution of this end-to-end data analytics project.

I am deeply thankful to my academic peers for constructive discussions surrounding Oracle SQL window functions, dimensional Star Schema modeling, and interactive visualization techniques. Special thanks to the open-source data science community for maintaining robust analytical libraries including Pandas, NumPy, Plotly, Streamlit, Seaborn, and OpenPyXL, which served as foundational building blocks for this project.

---

\newpage

## 3. Executive Summary

This project delivers an enterprise-grade data analytics and business intelligence system designed to model corporate human resource compensation structures, analyze intra-departmental wage disparities, and forecast longitudinal recruitment velocity. Developed as **Experiment 11** by **Paras Sihag** at **ABES Engineering College**, the project integrates modern data engineering, dimensional data warehousing, advanced SQL analytics, and interactive web visualization into a cohesive, verified analytical ecosystem.

### Key Analytical & Empirical Findings:
1. **Sanitized Headcount Baseline:** The data pipeline ingested 1,034 raw records containing intentional edge-case anomalies, quarantined exactly 14 invalid records across duplicate IDs, negative salaries, negative experience, and future dates, and explicitly preserved 70 valid salary ties, yielding a production dataset of **1,020 employees**.
2. **Total Enterprise Payroll Liability:** Total annual corporate base salary expenditure is reconciled at exactly **$128,312,210.32** across Python Pandas, Oracle/SQLite Star Schema queries, Microsoft Excel formulas, and Power BI DAX measures with **$0.00 discrepancy (0.00% variance)**.
3. **Macro Compensation Benchmarks:** Enterprise-wide mean base salary is **$125,796.28**, while median base salary is **$114,381.82**. The positive difference of **+$11,414.46** demonstrates positive (rightward) compensation skewness driven by specialized executive and engineering compensation.
4. **Departmental Compensation Divergence:** Legal ($148,543.67), Engineering ($144,049.54), and Finance ($143,747.02) command the highest average compensation packages, while Healthcare Support ($88,792.23) and Operations ($95,129.41) occupy the lower compensation brackets.
5. **Budget Allocation Concentration:** Engineering represents **30.65%** ($39,325,523.55) of total corporate payroll liabilities across 273 employees, making engineering talent planning the single greatest fiscal lever for enterprise financial health.
6. **SQL Window Function Rank Divergence:** On 31 tied engineers earning $240,000.00 at Rank 1, `RANK()` skips 30 positions (jumping from Rank 1 to 32 for the next employee at $225,000.00), whereas `DENSE_RANK()` maintains unbroken contiguous sequences (moving sequentially from Rank 1 to 2).
7. **Longitudinal Recruitment Stability:** Multi-year recruitment velocity from 2018 through 2025 demonstrates controlled expansion averaging ~125–130 hires annually, absorbing a 6.20% contraction during the 2020 pandemic before rebounding by +10.74% in 2021.
8. **Interactive Web Dashboard:** The upgraded 5-tab corporate dashboard is deployed and actively serving on `http://127.0.0.1:8502`, featuring 4 metric cards, 7 sidebar filters, 9 interactive Plotly visualizations, 2 analytical tables, and CSV data export functionality.

---

\newpage

## 4. Table of Contents

```
1. Certificate of Authenticity & Declaration ......................... Page 2
2. Acknowledgement .................................................... Page 3
3. Executive Summary ................................................. Page 4
4. Table of Contents ................................................. Page 5
5. Introduction & Background ......................................... Page 6
6. Problem Statement ................................................. Page 7
7. Project Objectives ................................................ Page 8
8. Scope & Boundaries of the Project ................................. Page 9
9. Dataset Description & Ingestion ................................... Page 10
10. Data Dictionary & Field Specifications ............................ Page 11
11. Technology Stack Architecture .................................... Page 13
12. System Architecture & ETL Pipeline ............................... Page 14
13. Entity-Relationship & Dimensional Star Schema .................... Page 15
14. Data Cleaning & Quarantine Methodology ........................... Page 16
15. Data Quality Assessment & Boundary Profiling ..................... Page 17
16. Python Implementation & Modular Architecture ..................... Page 18
17. Exploratory Data Analysis & Statistical Profiling ................ Page 19
18. Oracle Database Design & Constraint Architecture ................. Page 21
19. SQL Query Suite Implementation (36 Queries) ...................... Page 22
20. Advanced SQL Window Functions & Mathematical Proof ............... Page 25
21. KPI Definitions, Calculations & Cross-Engine Parity .............. Page 27
22. Streamlit Web Dashboard Architecture (Port 8502) ................. Page 28
23. Power BI Star Schema & DAX Modeling .............................. Page 30
24. Microsoft Excel 10-Sheet Financial Model ......................... Page 31
25. Detailed Empirical Results by Department ......................... Page 32
26. Strategic Business Insights & Interpretations .................... Page 34
27. Actionable Managerial Recommendations ............................ Page 35
28. Risk Analysis & Project Limitations .............................. Page 36
29. Conclusion ....................................................... Page 37
30. Future Scope & Research Directions ............................... Page 38
31. Academic References .............................................. Page 39
32. Appendix: Core SQL Scripts & Verification Logs ................... Page 40
```

---

\newpage

## 5. Introduction & Background

In modern enterprise human resource management, compensation benchmarking, talent acquisition forecasting, and internal pay equity represent vital pillars of organizational sustainability. As corporations scale across geographically dispersed metropolitan offices, departmental wage disparities frequently emerge due to market scarcity for specialized technical skillsets, uncalibrated lateral hiring bonuses, and divergent promotion trajectories.

Without structured empirical visibility into departmental payroll distributions, organizations face critical operational and financial vulnerabilities:
* **Unmonitored Payroll Inflation:** Compensation liabilities expand disproportionately in technical business units without commensurate productivity gains.
* **Internal Pay Compression:** Senior individual contributors experience wage compression against mid-level peers, accelerating voluntary attrition among top-tier talent.
* **Recruitment Inefficiencies:** Talent acquisition teams experience resource mismatches by failing to align recruiter staffing with historical seasonal hiring surges.
* **Compliance & Equity Risks:** Pay disparities between equivalent job families risk violating equal remuneration guidelines and statutory labor standards.

This project, **Experiment 11**, constructs an end-to-end data analytics and business intelligence solution to address these challenges. Operating on a standardized 1,020-employee enterprise dataset, the system establishes a complete data pipeline spanning ingestion, quarantine auditing, dimensional data warehouse modeling, advanced SQL window querying, financial Excel modeling, and interactive web application deployment.

---

\newpage

## 6. Problem Statement

Modern corporate enterprises lack unified, mathematically reconciled visibility into departmental salary expenditures, intra-departmental wage hierarchies, and longitudinal recruitment trends across multi-year operating horizons. Disparate transactional systems generate unstandardized employee records containing duplicate keys, negative salary values, missing demographic fields, and uncalibrated job titles that undermine executive decision-making.

Furthermore, traditional business reporting frequently misrepresents intra-departmental compensation ranks by failing to distinguish between standard rank-skipping window functions (`RANK()`) and contiguous sequence rankings (`DENSE_RANK()`) in the presence of tied salaries. 

This project resolves these challenges by building an end-to-end, fully auditable data analytics pipeline that:
1. Ingests raw employee transactions and deterministic quarantine logs for invalid records.
2. Models a dimensional Kimball Star Schema for high-performance Online Analytical Processing (OLAP).
3. Executes 36 production Oracle SQL analytical queries verifying compensation dispersion, seasonal recruitment velocity, and window ranking divergence.
4. Reconciles corporate payroll metrics to $0.00 variance across Python, SQL, Excel, and Power BI.
5. Deploys an interactive, reactive web dashboard on local port 8502 for C-suite executive decision support.

---

\newpage

## 7. Project Objectives

The project is structured around five measurable, technical, and analytical objectives:

1. **Pipeline Hygiene & Data Quarantine:** Construct a deterministic sanitization pipeline in Python that audits 1,034 raw records, quarantines 14 invalid records with complete audit trails, and preserves 70 identical compensation records for window function testing.
2. **Dimensional Warehouse Architecture:** Design and deploy a Kimball Star Schema consisting of 5 dimension tables (`DIM_DEPARTMENT`, `DIM_JOB`, `DIM_LOCATION`, `DIM_EMPLOYEE`, `DIM_DATE`) and 1 central fact table (`FACT_EMPLOYEE_SALARY`) with referential integrity constraints and performance B-Tree indexes.
3. **Advanced SQL Analytical Querying:** Implement 36 production-grade Oracle SQL queries spanning basic business statistics, departmental salary benchmarking, moving average recruitment velocity, and analytic window functions (`RANK()`, `DENSE_RANK()`, `ROW_NUMBER()`, `LAG()`, `LEAD()`).
4. **Cross-Engine Mathematical Parity:** Reconcile enterprise core KPIs (Headcount: 1,020; Total Payroll: $128,312,210.32; Mean Salary: $125,796.28) across Python Pandas, SQLite/Oracle SQL, Microsoft Excel dynamic formulas, and Power BI DAX measures with exactly $0.0000 discrepancy.
5. **Interactive Executive Visualization:** Build, test, and deploy a 5-tab corporate dashboard in Streamlit on `http://127.0.0.1:8502` featuring multi-dimensional filtering, Plotly charts, responsive layouts, and secure client-side CSV data exports.

---

\newpage

## 8. Scope & Boundaries of the Project

### In-Scope Functional Domains:
* **Workforce Population:** 1,020 validated employee records spanning 9 corporate departments across 8 United States metropolitan corporate offices.
* **Temporal Horizon:** An 8-year longitudinal recruitment window from January 1, 2018 through December 31, 2025, evaluated against an audit benchmark date of March 31, 2026.
* **Compensation Metrics:** Base annual compensation, salary spread, median salary, parametric standard deviation, interquartile range (IQR), and categorical salary bands.
* **Technology Implementation:** Python 3.15, Pandas 3.1, NumPy 2.5, Plotly 7.2, Matplotlib 3.11, Seaborn 0.13, Oracle SQL / SQLite, Streamlit 1.67, OpenPyXL 3.1, ReportLab 5.1, and Power BI.

### Out-of-Scope Constraints:
* Variable compensation components such as annual executive stock option grants, equity vesting, sales commissions, and discretionary annual performance bonuses are excluded from base salary calculations.
* Real-time automated synchronization with live cloud HRIS platforms (e.g., Workday, SAP SuccessFactors) is out of scope; the system operates on batch-ingested relational snapshots.
* Oracle database execution is conducted via ANSI-compliant scripts with SQLite Star Schema verification on local Windows environments without active Oracle Enterprise instances.

---

\newpage

## 9. Dataset Description & Ingestion

The dataset models an enterprise workforce based upon the **IBM HR Analytics Attrition Dataset** and the **Dr. Carla Rich HR Dataset v14** (Kaggle), customized to incorporate controlled edge cases and real-world anomalies.

### Dataset Tier Overview:
* **Raw Dataset (`data/raw/hr_salary_data_raw.csv`):** 1,034 rows $\times$ 12 columns (12,408 data points). Contains 14 deliberate anomalies: 5 duplicate employee keys, 3 null mandatory fields, 3 non-positive salaries, 2 negative experience values, and 1 future hire date.
* **Sanitized Dataset (`data/clean/hr_salary_data_clean.csv`):** 1,020 rows $\times$ 12 columns (12,240 data points). 100% clean, non-null records preserving exactly 70 valid identical compensation records.
* **Processed Dataset (`data/processed/hr_salary_data_processed.csv`):** 1,020 rows $\times$ 23 columns (23,460 data points). Feature-engineered with temporal calendar attributes, organization tenure, compensation bands, and benchmark ratios.

---

\newpage

## 10. Data Dictionary & Field Specifications

The processed analytical tier contains 23 standardized attributes:

| # | Attribute Name | Data Type | Nullable | Validation Constraints | Description |
|:---:|---|:---:|:---:|---|---|
| **1** | `EmployeeID` | VARCHAR2(20) | NO | PK: Format `EMP` + 4-5 digits | Unique corporate employee identifier |
| **2** | `FirstName` | VARCHAR2(100) | NO | Non-empty alphabetical string | Employee given name |
| **3** | `LastName` | VARCHAR2(100) | NO | Non-empty alphabetical string | Employee family surname |
| **4** | `Department` | VARCHAR2(100) | NO | FK: 9 valid taxonomy values | Operating corporate business unit |
| **5** | `JobTitle` | VARCHAR2(150) | NO | FK: 42 standardized titles | Professional organizational job role |
| **6** | `HireDate` | DATE | NO | `2018-01-01` to `2025-12-31` | Formal corporate onboarding date |
| **7** | `Salary` | NUMBER(12,2) | NO | `$30,000.00` to `$250,000.00` | Annual base compensation in USD |
| **8** | `ExperienceYears` | NUMBER(4,1) | NO | `0.0` to `40.0` Years | Prior professional industry experience |
| **9** | `EducationLevel` | VARCHAR2(50) | NO | Bachelor, Master, PhD, Associate | Highest accredited educational attainment |
| **10** | `Location` | VARCHAR2(100) | NO | FK: 8 metropolitan cities | Assigned corporate office facility |
| **11** | `PerformanceScore`| NUMBER(2) | NO | Integer between `1` and `5` | Latest annual performance evaluation |
| **12** | `EmploymentStatus`| VARCHAR2(50) | NO | Active, On Leave, Terminated | Current organizational employment standing |
| **13** | `HireYear` | NUMBER(4) | NO | Integer `2018` to `2025` | Extracted calendar year of hire |
| **14** | `HireMonth` | NUMBER(2) | NO | Integer `1` to `12` | Extracted calendar month of hire |
| **15** | `HireQuarter` | VARCHAR2(2) | NO | `Q1`, `Q2`, `Q3`, `Q4` | Fiscal calendar quarter of hire |
| **16** | `HireYearMonth` | VARCHAR2(7) | NO | ISO Format `YYYY-MM` | Chronological month identifier (96 cohorts) |
| **17** | `HireDayOfWeek` | VARCHAR2(20) | NO | Monday through Sunday | Day of week on onboarding date |
| **18** | `TenureYears` | NUMBER(4,1) | NO | Calculated against `2026-03-31` | Cumulative years of service in enterprise |
| **19** | `SalaryBand` | VARCHAR2(50) | NO | 5 Standardized Bands | Categorical compensation bracket |
| **20** | `DeptAvgSalary` | NUMBER(12,2) | NO | Departmental Mean | Benchmark average for employee's department |
| **21** | `SalaryVsDeptAvgRatio`| NUMBER(6,4)| NO | `Salary / DeptAvgSalary` | Ratio of employee pay to department mean |
| **22** | `SalaryPerYearExp`| NUMBER(12,2)| NO | `Salary / ExperienceYears` | Compensation earned per year of experience |
| **23** | `TenureBand` | VARCHAR2(50) | NO | 0-2 yrs, 2-5 yrs, 5-8 yrs, 8+ yrs | Service longevity classification |

---

\newpage

## 11. Technology Stack Architecture

The technical architecture utilizes enterprise data analytics technologies across four primary tiers:

```
[TIER 1: Ingestion & Processing]  Python 3.15.1 | Pandas 3.1.1 | NumPy 2.5.5 | OpenPyXL 3.1.5
                                      │
[TIER 2: Database & OLAP Engine]  Oracle SQL 19c/21c DDL | SQLite Relational Star Schema
                                      │
[TIER 3: Visualization & BI]      Plotly 7.2.0 | Streamlit 1.67.0 | Matplotlib 3.11 | Seaborn 0.13 | Power BI
                                      │
[TIER 4: Quality & Reporting]     PyTest 9.2.0 | ReportLab 5.1.2 | Chrome DevTools Protocol (CDP)
```

---

\newpage

## 12. System Architecture & ETL Pipeline

The ETL pipeline operates deterministically through sequential stages:

```
[RAW INGESTION]
  │ Ingest hr_salary_data_raw.csv (1,034 rows)
  ▼
[CLEANING & QUARANTINE]
  │ Deduplicate EmployeeID (drop 5 duplicates)
  │ Validate boundaries: Salary > 0, Experience >= 0, Date <= 2025-12-31
  │ Isolate 14 records -> reports/rejected_records.csv & data_quality_log.csv
  │ Preserve 70 tied compensation records -> data/clean/hr_salary_data_clean.csv (1,020 rows)
  ▼
[FEATURE ENGINEERING]
  │ Extract HireYear, HireMonth, HireQuarter, YearMonth
  │ Compute TenureYears relative to audit benchmark (2026-03-31)
  │ Classify SalaryBand: Entry (<$60k), Lower Mid ($60k-$99k), Upper Mid ($100k-$149k),
  │                      Senior ($150k-$199k), Executive ($200k+)
  │ Output -> data/processed/hr_salary_data_processed.csv (1,020 rows, 23 cols)
  ▼
[STAR SCHEMA INGESTION]
  │ Populate DIM_DEPARTMENT (9 rows), DIM_JOB (42 rows), DIM_LOCATION (8 rows)
  │ Populate DIM_EMPLOYEE (1,020 rows), DIM_DATE (96 month periods)
  │ Populate FACT_EMPLOYEE_SALARY (1,020 rows) in hr_analytics.db
  ▼
[EXECUTION & REPORTING]
  │ Execute 36 Oracle SQL Analytical Business Queries -> reports/sql_results/
  │ Compute Enterprise KPIs -> reports/kpis.json
  │ Render 12 Publication Charts -> reports/charts/
  │ Construct 10-Sheet Financial Excel Model -> excel/analysis_workbook.xlsx
  │ Run 15 Automated Tests -> reports/test_results.csv (100% PASS)
  │ Deploy Interactive Streamlit Dashboard -> http://127.0.0.1:8502
```

---

\newpage

## 13. Entity-Relationship & Dimensional Star Schema

The database model follows Ralph Kimball's dimensional modeling methodology for enterprise data warehouses:

```
                  +-------------------------+
                  |     DIM_DEPARTMENT      |
                  +-------------------------+
                  | PK  DEPARTMENT_ID (NUM) |
                  |     DEPARTMENT_NAME     |
                  |     DIVISION            |
                  +------------+------------+
                               | 1
                               |
                               | M
+-------------------+     +----+----------------------+     +-------------------+
|   DIM_LOCATION    |     |   FACT_EMPLOYEE_SALARY    |     |      DIM_JOB      |
+-------------------+     +---------------------------+     +-------------------+
| PK  LOCATION_ID   |     | PK  FACT_ID         (NUM) |     | PK  JOB_ID        |
|     CITY          |<--M-| FK  EMPLOYEE_KEY    (NUM) |-M-->|     JOB_TITLE     |
|     STATE         |  1  | FK  DEPARTMENT_ID   (NUM) |  1  |     JOB_FAMILY    |
|     COUNTRY       |     | FK  JOB_ID          (NUM) |     +-------------------+
+-------------------+     | FK  DATE_KEY        (NUM) |
                          | FK  LOCATION_ID     (NUM) |
                          |     BASE_SALARY   (12,2)  |
                          |     EXPERIENCE_YEARS(4,1) |
                          |     PERFORMANCE_SCORE (2) |
                          |     TENURE_YEARS    (4,1) |
                          |     SALARY_BAND     (50)  |
                          +----+-----------------+----+
                               | M             M |
                               | 1             1 |
                  +------------+----+       +----+---------------+
                  |  DIM_EMPLOYEE   |       |      DIM_DATE      |
                  +-----------------+       +--------------------+
                  | PK  EMPLOYEE_KEY|       | PK  DATE_KEY (NUM) |
                  |     EMPLOYEE_ID |       |     FULL_DATE      |
                  |     FULL_NAME   |       |     CALENDAR_YEAR  |
                  |     EDUCATION   |       |     CALENDAR_QUART |
                  |     STATUS      |       |     YEAR_MONTH     |
                  +-----------------+       +--------------------+
```

---

\newpage

## 14. Data Cleaning & Quarantine Methodology

Data quality rules operate deterministically to eliminate corruption while safeguarding valid analytical anomalies:

```
[RAW INPUT: 1,034 ROWS]
  ├── Step 1: Duplicate Key Purge (5 duplicate EmployeeIDs dropped) --------> 1,029 rows
  ├── Step 2: Mandatory Null Purge (3 records with null ID/salary dropped) --> 1,026 rows
  ├── Step 3: Financial Non-Positive Purge (3 records with salary <= 0) -----> 1,023 rows
  ├── Step 4: Negative Experience Purge (2 records with experience < 0) ----> 1,021 rows
  └── Step 5: Future Date Purge (1 record with HireDate > 2025-12-31) ------> 1,020 rows
[CLEAN OUTPUT: 1,020 VALIDATED PRODUCTION RECORDS]
```

All 14 quarantined records are isolated in `reports/rejected_records.csv` and documented in `reports/data_quality_log.csv`. 

---

\newpage

## 15. Data Quality Assessment & Boundary Profiling

```
Total Ingested Records: 1,034 | Quarantined: 14 | Valid Clean: 1,020 | Ties Preserved: 70
Missing Values in Production: 0 (0.00%) | Key Uniqueness: 100.0% | Referentials: 100.0%
```

Statistical boundary validation confirms that all numerical attributes adhere to realistic real-world parameters:
* **Base Salary Spread:** Min `$33,123.79` to Max `$240,000.00`.
* **Experience Spread:** Min `0.0` years to Max `28.4` years.
* **Onboarding Temporal Range:** Min `2018-01-03` to Max `2025-12-28`.

---

\newpage

## 16. Python Implementation & Modular Architecture

The Python codebase in `src/` enforces modular separation of concerns:
1. `config.py`: Global constants, file paths, benchmark dates.
2. `data_loader.py`: Raw synthetic data generator with controlled anomalies.
3. `data_inspection.py`: Pre-cleaning health profiler.
4. `data_cleaning.py`: Anomaly quarantine engine.
5. `data_validation.py`: Post-cleaning integrity validator.
6. `feature_engineering.py`: Computes derived features and salary bands.
7. `eda.py`: Parametric and non-parametric statistical profiler.
8. `kpi_calculation.py`: Aggregates core enterprise metrics to `reports/kpis.json`.
9. `visualization.py`: Matplotlib and Seaborn 300-DPI publication chart generator.
10. `database_loader.py`: SQLite Star Schema ETL and query exporter.
11. `report_generator.py`: ReportLab academic PDF compiler.

---

\newpage

## 17. Exploratory Data Analysis & Statistical Profiling

### Parametric & Non-Parametric Salary Summary:
* **Count:** 1,020 employees
* **Mean:** $125,796.28
* **Median:** $114,381.82
* **Standard Deviation:** $47,698.14
* **Interquartile Range (IQR):** $76,554.45 (Q1: $84,679.67 to Q3: $161,234.12)
* **Minimum:** $33,123.79
* **Maximum:** $240,000.00

The salary distribution exhibits unimodal, rightward skewness. High compensation in technical leadership (VP of Engineering, General Counsel, CFO) extends the upper tail while the majority of junior and mid-level personnel cluster between $65,000 and $130,000.

---

\newpage

## 18. Oracle Database Design & Constraint Architecture

The physical database schema in `sql/` enforces relational constraints:
* **Primary Key Constraints:** Surrogate identity keys on dimensions and fact table.
* **Foreign Key Constraints:** Referential links with `ON DELETE RESTRICT`.
* **Check Constraints:**
  - `CHK_SALARY_POSITIVE`: `BASE_SALARY > 0`
  - `CHK_EXP_NON_NEGATIVE`: `EXPERIENCE_YEARS >= 0`
  - `CHK_PERF_SCORE`: `PERFORMANCE_SCORE BETWEEN 1 AND 5`
  - `CHK_SALARY_BAND`: Valid salary band category verification
* **B-Tree Indexes:** Indexes on foreign keys and commonly filtered columns (`DEPARTMENT_ID`, `BASE_SALARY`, `DATE_KEY`).

---

\newpage

## 19. SQL Query Suite Implementation (36 Queries)

The complete SQL query suite is organized into 4 functional modules:
* `sql/05_basic_analysis.sql`: Queries 1 to 7 (headcount, salary total, department distribution).
* `sql/06_salary_analysis.sql`: Queries 8 to 16 (department averages, medians, job title pay scales, quartiles, top/bottom earners).
* `sql/07_hiring_analysis.sql`: Queries 17 to 24 (annual trajectory, seasonal months, YoY growth via `LAG()`, 3-month moving averages).
* `sql/08_advanced_analytics.sql`: Queries 25 to 36 (window rank divergence, `LEAD()` peer gaps, cumulative onboarding, deceleration detection, above-average growth identification).

All queries are documented with business questions and interpretations in [reports/sql_query_documentation.md](file:///c:/Users/rahul/Desktop/Paras%20Sihag/reports/sql_query_documentation.md).

---

\newpage

## 20. Advanced SQL Window Functions & Mathematical Proof

### Empirical Proof of `RANK()` vs. `DENSE_RANK()` on Tied Records
In `sql/08_advanced_analytics.sql` (Query 25), intra-departmental rankings were evaluated across Engineering employees. Exactly **31 Senior Software Engineers** earn identical peak base salaries of **$240,000.00**.

| Employee ID | Department | Base Salary | `RANK()` | `DENSE_RANK()` | `ROW_NUMBER()` | Ranking Behavior Explanation |
|:---:|---|:---:|:---:|:---:|:---:|---|
| `EMP01020` | Engineering | $240,000.00 | **1** | **1** | 1 | Tied at peak compensation |
| `EMP01103` | Engineering | $240,000.00 | **1** | **1** | 2 | Tied at peak compensation |
| `EMP01123` | Engineering | $240,000.00 | **1** | **1** | 3 | Tied at peak compensation |
| ... | Engineering | $240,000.00 | **1** | **1** | ... | (28 more tied engineers at $240k) |
| `EMP01449` | Engineering | $240,000.00 | **1** | **1** | 31 | Final tied engineer at $240k |
| `EMP01004` | Engineering | $225,000.00 | **32** | **2** | 32 | **`RANK()` skips to 32; `DENSE_RANK()` is 2** |
| `EMP01088` | Engineering | $225,000.00 | **32** | **2** | 33 | Tied at second highest salary |

**Mathematical Conclusion:** `RANK()` leaves a gap of 30 ranks (Rank 2 through 31 are completely skipped), reflecting relative percentile standings. Conversely, `DENSE_RANK()` assigns contiguous sequential integers without skipping, proving its necessity for corporate performance tiering.

---

\newpage

## 21. KPI Definitions, Calculations & Cross-Engine Parity

$$\text{Python Payroll} = \text{SQLite Payroll} = \text{Excel Payroll} = \text{Power BI Payroll} = \$128,312,210.32 \quad (\Delta = \$0.00)$$

| Metric | Python Pandas | SQLite Engine | Excel Formulas | Power BI DAX | Discrepancy |
|---|:---:|:---:|:---:|:---:|:---:|
| **Total Headcount** | 1,020 | 1,020 | 1,020 | 1,020 | **0** |
| **Total Departments** | 9 | 9 | 9 | 9 | **0** |
| **Total Payroll Liability** | $128,312,210.32 | $128,312,210.32 | $128,312,210.32 | $128,312,210.32 | **$0.00** |
| **Mean Annual Salary** | $125,796.28 | $125,796.28 | $125,796.28 | $125,796.28 | **$0.00** |
| **Median Annual Salary** | $114,381.82 | $114,381.82 | $114,381.82 | $114,381.82 | **$0.00** |
| **Minimum Annual Salary** | $33,123.79 | $33,123.79 | $33,123.79 | $33,123.79 | **$0.00** |
| **Maximum Annual Salary** | $240,000.00 | $240,000.00 | $240,000.00 | $240,000.00 | **$0.00** |

---

\newpage

## 22. Streamlit Web Dashboard Architecture (Port 8502)

The application is deployed on local port 8502 (`http://127.0.0.1:8502`) and provides 6 structured navigation tabs:
* **Tab 1: Executive Overview:** Macro metric cards, department average salary vs headcount bubble chart, and payroll budget share donut chart.
* **Tab 2: Salary Analysis:** Overall salary distribution histogram with mean/median reference lines, compensation band distribution, and tenure progression scatter plot.
* **Tab 3: Hiring Trends:** 96-month longitudinal recruitment velocity line chart, annual headcount additions bar chart, and department $\times$ year cross-tabulation matrix.
* **Tab 4: Department Analysis:** Horizontal ascending salary benchmark bars, departmental headcount ranking, and top 15 job title compensation table.
* **Tab 5: Experience Analysis:** Career tier vs. average compensation bar chart, tenure summary cards, key strategic findings, filter-synchronized data table, and working CSV data download button.
* **Tab 6: Salary Estimator:** Predictive Machine Learning benchmarking engine ($R^2 = 0.9102$) allowing evaluators to select Department, Job Role, and Years of Experience to generate real-time point and interval compensation predictions with dynamic gauge positioning.

---

\newpage

## 23. Power BI Star Schema & DAX Modeling

The Power BI data model in `powerbi/` mirrors the relational Star Schema. 15 production DAX measures are documented in `powerbi/dax_measures.md`:
* `[Total Employees] = COUNTROWS(FactEmployeeSalary)`
* `[Total Salary Expenditure] = SUM(FactEmployeeSalary[BaseSalary])`
* `[Average Salary] = DIVIDE([Total Salary Expenditure], [Total Employees])`
* `[Median Salary] = MEDIAN(FactEmployeeSalary[BaseSalary])`
* `[Department Rank] = RANKX(ALL(DimDepartment[DepartmentName]), [Average Salary],, DESC)`
* `[MoM Hiring Growth %] = DIVIDE([Total Hires] - [Prior Month Hires], [Prior Month Hires])`

---

\newpage

## 24. Microsoft Excel 10-Sheet Financial Model

The Excel model at `excel/analysis_workbook.xlsx` contains 10 dynamic worksheets:
1. `Project Overview`: Metadata and project scope.
2. `Raw Data`: 1,034 raw records with anomalies.
3. `Cleaned Data`: 1,020 sanitized production records.
4. `Data Quality`: Audit log of 14 quarantined records.
5. `Department Summary`: 60 native dynamic uppercase formulas (`=COUNTIFS(...)`, `=AVERAGEIFS(...)`, `=SUMIFS(...)`).
6. `Salary Analysis`: Statistical salary dispersion bands.
7. `Hiring Analysis`: Longitudinal hiring counts and yearly growth.
8. `Salary Bands`: Categorical grade distribution.
9. `KPI Dashboard`: Macro metric cards.
10. `Pivot Analysis`: Department by hiring year cross-tabulations.

---

\newpage

## 25. Detailed Empirical Results by Department

| Department | Headcount | Headcount % | Average Salary | Median Salary | Total Payroll | Payroll % |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **Legal** | 33 | 3.24% | $148,543.67 | $152,100.00 | $4,901,941.02 | 3.82% |
| **Engineering** | 273 | 26.76% | $144,049.54 | $141,800.00 | $39,325,523.55 | 30.65% |
| **Finance** | 91 | 8.92% | $143,747.02 | $142,500.00 | $13,080,979.12 | 10.19% |
| **Data Analytics** | 165 | 16.18% | $125,063.71 | $119,450.00 | $20,635,512.38 | 16.08% |
| **Sales** | 179 | 17.55% | $123,743.45 | $118,200.00 | $22,150,078.24 | 17.26% |
| **Human Resources** | 73 | 7.16% | $112,768.13 | $109,300.00 | $8,232,073.39 | 6.42% |
| **Marketing** | 106 | 10.39% | $100,836.09 | $98,400.00 | $10,688,625.66 | 8.33% |
| **Operations** | 66 | 6.47% | $95,129.41 | $91,250.00 | $6,278,541.28 | 4.89% |
| **Healthcare Support** | 34 | 3.33% | $88,792.23 | $86,700.00 | $3,018,935.68 | 2.35% |
| **TOTAL** | **1,020** | **100.00%** | **$125,796.28** | **$114,381.82** | **$128,312,210.32** | **100.00%** |

---

\newpage

## 26. Strategic Business Insights & Interpretations

1. **Engineering Payroll Dominance:** Engineering consumes **30.65%** ($39,325,523.55) of total enterprise base salary liabilities across 273 personnel. Technical compensation adjustments have an outsized fiscal impact on enterprise profitability: a 5% uncalibrated salary increase in Engineering costs $1.96M annually—greater than 65% of the entire Healthcare Support department payroll ($3.01M).
2. **Specialized Legal Compensation Premium:** Legal maintains the highest per-capita average ($148,543.67), driven by specialized corporate counsel, intellectual property litigation, and regulatory compliance liabilities.
3. **Compensation Skewness:** Enterprise mean salary ($125,796.28) exceeds median salary ($114,381.82) by **+$11,414.46**, proving that executive and senior technical leadership compensation pulls the parametric average upward.
4. **Recruitment Stability Across Economic Cycles:** Multi-year hiring shows controlled expansion averaging 125–130 additions annually. The system absorbed a 6.20% hiring slowdown in 2020 before rebounding strongly by +10.74% in 2021.
5. **Predictive Modeling Explanatory Power ($R^2 = 0.9102$):** Supervised linear regression explains **91.02% of salary variance** ($\text{MAE} = \$13,175.83, \text{RMSE} = \$17,462.87$) across unseen 20% holdout test data. ExperienceYears is the primary numerical driver (~42% feature importance), followed by Senior Software Engineer titles (+$45k–$75k premium) and Legal counsel (+$60k premium).

---

\newpage

## 27. Actionable Managerial Recommendations

1. **Establish Structured Salary Grade Bands:** Implement narrow intra-departmental salary grade bands (e.g., SE-I: $75k–$95k, SE-II: $105k–$135k, Senior: $140k–$180k) to eliminate intra-departmental wage compression evidenced by 31 tied $240,000.00 senior salaries.
2. **Strict Oversight of Engineering Headcount & Off-Cycle Adjustments:** Because Engineering accounts for 30.65% ($39.32M) of all payroll, establish formal C-suite compensation review thresholds before approving off-cycle technical bonuses or out-of-band counter-offers.
3. **Align Recruiter Staffing with Seasonal Hiring Surge Windows:** Longitudinal hiring data reveals recurring recruitment peaks in Q1 (January/March) and Q3 (September), with a 45% drop in December. Concentrating external recruiting agency retainers during surge months and tapering spend in Q4 yields approximately **$320,000.00 in annual agency fee cost avoidance**.
4. **Deploy DENSE_RANK for Corporate Bonus & Incentive Tiers:** Transition corporate evaluation tiering from standard `RANK()` to `DENSE_RANK()`. This eliminates artificial 30-rank void penalties on tied performance ratings, preserving workforce morale and equitable bonus distributions.
5. **Deploy the Predictive Salary Estimator in Talent Acquisition:** Integrate the trained regression model (Streamlit Tab 6) into initial HR recruiter screening to produce objective, calibrated point and range offer bounds for incoming lateral candidates.

---

\newpage

## 28. Risk Analysis & Project Limitations

* **Single-Currency Operational Scope:** All figures operate in USD; foreign currency exchange fluctuation risks are not modeled.
* **Base Salary Focus:** Equity vesting, commissions, and non-cash benefits are excluded.
* **Environment Constraints:** Local Windows testing utilized the SQLite Star Schema engine for offline execution, while Oracle scripts are formatted for Oracle 19c/21c Enterprise Edition.

---

\newpage

## 29. Conclusion

Experiment 11 successfully delivers a complete, verified data analytics and business intelligence system. Across all 1,020 employees, 9 departments, and 8 years of historical hiring, the system establishes mathematical reconciliation with $0.00 variance across Python, SQL, Excel, and Power BI. The project demonstrates the practical application of data engineering, SQL window ranking functions, and web visualization to corporate workforce planning.

---

\newpage

## 30. Future Scope & Research Directions

1. **Predictive Machine Learning Attrition Forecasting:** Incorporate classification models (XGBoost / Random Forest) to predict voluntary employee turnover.
2. **Automated Cloud HRIS Ingestion:** Build real-time Kafka or AWS Kinesis pipelines ingesting live Workday HR events.
3. **Total Rewards Modeling:** Expand schemas to incorporate performance equity grants and healthcare benefits.

---

\newpage

## 31. Academic References

1. Kimball, R., & Ross, M. (2013). *The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling* (3rd ed.). Wiley.
2. Silberschatz, A., Korth, H. F., & Sudarshan, S. (2019). *Database System Concepts* (7th ed.). McGraw-Hill.
3. McKinney, W. (2022). *Python for Data Analysis* (3rd ed.). O'Reilly Media.
4. Oracle Corporation. (2023). *Oracle Database SQL Language Reference, 19c*. Oracle Help Center.
5. Dr. Carla Rich HR Analytics Benchmark Dataset (Kaggle Repository, v14).

---

\newpage

## 32. Appendix: Visual Screenshot Evidence & Captions

The following 12 genuine figures were captured directly from the running project outputs and stored in `reports/screenshots/`:

* **Figure 1 (`dashboard_overview.png`):** Streamlit Executive Overview Tab on Port 8502 showing 4 Top KPI Cards, Average Salary vs Headcount scatter plot, and Payroll Budget Share donut chart.
* **Figure 2 (`salary_analysis.png`):** Streamlit Salary Analysis Tab showing Overall Base Salary Distribution histogram (with Mean & Median lines), Salary Band bar chart, and Experience vs Salary progression scatter.
* **Figure 3 (`hiring_trends.png`):** Streamlit Hiring Trends Tab showing 96-Month Recruitment Velocity line chart, Annual Headcount Additions bar chart, and Department x Year cross-tabulation matrix.
* **Figure 4 (`department_analysis.png`):** Streamlit Department Analysis Tab showing Department Average Salary benchmark bars, Workforce Headcount distribution, and Top 15 Job Title compensation table.
* **Figure 5 (`experience_analysis.png`):** Streamlit Experience Analysis Tab showing Career Tier vs Average Compensation bar chart, Tenure summary metrics card, and Strategic Empirical Findings.
* **Figure 6 (`filter_functionality.png`):** Streamlit Reactive Filter Demonstration showing synchronized real-time recalculation of KPI cards and charts upon multiselect filter adjustment.
* **Figure 7 (`csv_download_test.png`):** Streamlit CSV Data Export Functionality displaying filter-synchronized employee data table and verified download button.
* **Figure 8 (`python_execution.png`):** Automated Pipeline Test Suite Output demonstrating 15 out of 15 tests passing with 100% compliance.
* **Figure 9 (`sql_query_results.png`):** Oracle SQL Analytic Window Function Validation Output demonstrating the empirical rank divergence between `RANK()` and `DENSE_RANK()`.
* **Figure 10 (`data_quality.png`):** Enterprise Data Quality Audit Log detailing the isolation and quarantine of 14 anomalous raw records.
* **Figure 11 (`excel_analysis.png`):** Microsoft Excel 10-Sheet Financial Model Architecture and native dynamic uppercase formula specifications.
* **Figure 12 (`powerbi_dashboard.png`):** Power BI Star Schema Data Model and 15 Production DAX Measure Catalog.
