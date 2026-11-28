# Software Requirements Specification (SRS)
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag (B.Tech 2nd Year – Data Analytics)  
**Institution:** ABES Engineering College  
**Version:** 1.0.0 | **Status:** Approved / Baseline  

---

## 1. Introduction
### 1.1 Purpose
This Software Requirements Specification (SRS) establishes the complete functional, non-functional, data, and interface requirements for the **Salary and Hiring Trends Analytics System**. It serves as the formal technical agreement for pipeline implementation, database schema architecture, analytical modeling, business intelligence visualization, and quality validation.

### 1.2 Scope
The system ingests enterprise HR compensation and onboarding transactional records, subjects them to deterministic data hygiene algorithms, loads them into relational dimensional schemas, executes advanced SQL analytical window queries, reconciles statistical KPIs across multiple analytical engines (Python, SQL, Excel, Power BI), and serves interactive visual dashboards to human resource planners.

### 1.3 Definitions, Acronyms, and Abbreviations
- **CRISP-DM:** Cross-Industry Standard Process for Data Mining
- **DAX:** Data Analysis Expressions (Power BI calculation language)
- **DDL / DML:** Data Definition Language / Data Manipulation Language
- **DENSE_RANK():** SQL analytical function that assigns consecutive ranks without skipping numbers upon ties
- **RANK():** SQL analytical function that assigns equal ranks to ties and skips subsequent ranking positions
- **LAG():** SQL window function to access prior row values within an ordered partition
- **MoM / YoY:** Month-over-Month / Year-over-Year
- **PBIX:** Power BI Desktop project file extension
- **SLA:** Service Level Agreement
- **SRS:** Software Requirements Specification

---

## 2. Overall Description
### 2.1 Product Perspective
The system functions as a self-contained, modular analytics suite operating across batch processing (Python ETL), relational persistence (Oracle / SQLite), presentation reporting (Power BI & Streamlit), and spreadsheet reconciliation (Excel).

```
[Raw HR CSV] ──> [Python Cleansing Engine] ──> [Clean Data Repository]
                           │                               │
            [Data Quality Audit Log]          ┌────────────┴────────────┐
                                              ▼                         ▼
                                      [Relational DB]          [Analytics & Viz]
                                   (Oracle DDL / SQLite)      (Python / Streamlit)
                                              │                         │
                                      [SQL Analytics]          [Excel & Power BI]
                                              │                         │
                                              └────────────┬────────────┘
                                                           ▼
                                            [Reconciliation Engine & Audit]
```

### 2.2 User Characteristics
- **Executive HR Leadership / VP of HR:** Requires high-level KPI cards, departmental budget totals, and strategic wage trends.
- **Talent Acquisition Director:** Requires monthly onboarding velocity, hiring seasonality patterns, and department growth rates.
- **Compensation & Benefits Analyst:** Requires granular intra-departmental salary rankings, salary band distributions, and experience correlations.
- **Academic Evaluator / Data Engineer:** Requires verifiable code modularity, strict constraint validation, query efficiency, and test suite reproducibility.

### 2.3 Operating Environment
- **Operating System:** Windows 10/11, Linux (Ubuntu 20.04+), macOS.
- **Runtime Environment:** Python 3.10+ (Standard runtime with Pandas, NumPy, Matplotlib, Seaborn, OpenPyXL, SQLite3, Streamlit, ReportLab).
- **Database Targets:** Oracle Database 19c/21c (Enterprise/XE) with local SQLite 3 zero-configuration fallback.
- **BI Platforms:** Microsoft Power BI Desktop 2024+, Microsoft Excel 2016+ / Microsoft 365, Modern Web Browsers (Chrome, Edge).

### 2.4 Assumptions and Constraints
- The dataset utilizes US Dollar ($) or standardized local currency as uniform base compensation.
- Raw employee identifiers must uniquely identify a worker; duplicates represent either data corruption or re-hiring events that must be quarantined or reconciled.
- The system operates in offline/sandboxed environments without requiring unvetted cloud API dependencies.

---

## 3. Functional Requirements

| ID | Requirement Description | Priority | Verification Method |
|:---|:---|:---:|:---|
| **FR1** | **Raw Data Ingestion:** System shall load CSV records and validate schema headers, character encodings, and row integrity. | Critical | Automated Unit Test |
| **FR2** | **Duplicate ID Quarantine:** System shall detect duplicated `EmployeeID` values, isolate them to `rejected_records.csv`, and log the action in `data_quality_log.csv`. | Critical | Pipeline Execution & Audit |
| **FR3** | **Future Date Detection:** System shall flag any `HireDate` strictly greater than the designated audit date, quarantining records to prevent trend distortion. | High | Automated Validation Test |
| **FR4** | **Salary Tie Preservation:** System shall strictly preserve legitimate salary ties to enable mathematical verification of `RANK()` vs `DENSE_RANK()`. | Critical | SQL Assertion Test |
| **FR5** | **Departmental Cleansing:** System shall standardize department names (trim whitespace, normalize title casing) to prevent fragmented groupings. | High | Regression Test |
| **FR6** | **Experience & Salary Boundary Check:** System shall validate that $Salary > 0$ and $ExperienceYears \ge 0$, flagging anomalies. | High | Boundary Value Testing |
| **FR7** | **Salary Band Categorization:** System shall segment salaries into categorical bands: Entry Level, Lower Mid, Upper Mid, Senior, Executive. | Medium | Transformation Verification |
| **FR8** | **Relational Star Schema:** System shall generate DDL scripts for `FactEmployeeSalary` and dimension tables (`DimEmployee`, `DimDepartment`, `DimJob`, `DimDate`, `DimLocation`). | High | Schema Execution Test |
| **FR9** | **SQL Window Function Execution:** System shall execute at least 15 distinct analytical business queries, explicitly contrasting `RANK()`, `DENSE_RANK()`, and `ROW_NUMBER()`. | Critical | Query Result Verification |
| **FR10** | **Lag-Based Hiring Velocity:** System shall compute month-over-month hiring count changes using the SQL `LAG()` window function. | High | Query Assertion Test |
| **FR11** | **Exploratory Visualizations:** System shall automatically generate and export at least 12 distinct analytical charts in high-resolution PNG format. | High | Visual Output Inspection |
| **FR12** | **Multi-Tab Excel Workbook:** System shall construct an Excel workbook with 10 formatted sheets featuring native formulas (SUMIFS, COUNTIFS, AVERAGEIFS). | High | Workbook Inspection |
| **FR13** | **Power BI DAX Modeling:** System shall provide verified DAX measure syntax for 15 core business KPIs aligned with the Star Schema. | High | DAX Reconciliation |
| **FR14** | **Interactive Streamlit Web Dashboard:** System shall provide a web dashboard with sidebar multi-filters, KPI cards, and dynamic visual charts. | High | Application Execution |
| **FR15** | **End-to-End Test Suite:** System shall execute automated unit and integration tests, outputting results to `reports/test_results.csv`. | Critical | Automated Test Runner |
| **FR16** | **Cross-Engine Reconciliation:** System shall compute and verify that Python, SQL, and Excel department averages and totals match exactly. | Critical | Reconciliation Audit |

---

## 4. Non-Functional Requirements

| ID | Non-Functional Requirement | Measurement Metric | Verification Method |
|:---|:---|:---|:---|
| **NFR1** | **Data Integrity & Precision** | 0.00% rounding discrepancy across analytical engines up to 2 decimal places. | Automated Reconciliation Script |
| **NFR2** | **Pipeline Execution Speed** | Complete ETL and analytical generation completed in under 30 seconds for 10,000 records. | Benchmark Execution Timer |
| **NFR3** | **Reproducibility** | Master pipeline execution script (`run_pipeline.py`) executes end-to-end with zero manual intervention. | Clean Environment Execution |
| **NFR4** | **Modularity & Maintainability** | Separation of concerns across `config`, `data_loader`, `cleaning`, `sql`, and `visualization` modules. | Code Structure Audit |
| **NFR5** | **Defensive Error Handling** | System traps I/O errors, date parsing failures, and database connection timeouts gracefully with meaningful logs. | Exception Fault Injection |
| **NFR6** | **Security & Privacy** | No personally identifiable secrets or credentials hardcoded; `.env.example` provided. | Static Security Scan |
| **NFR7** | **Visual Accessibility & Aesthetics**| Professional corporate HR color palette (navy, slate, teal, coral) with high contrast and readable typography. | UI/UX Evaluation |
| **NFR8** | **Portability** | Platform executes on Windows, macOS, and Linux without native binary compilation dependencies. | Cross-Platform Compatibility Test |

---

## 5. Data Requirements & Schema Specifications
- **Input Data Format:** Comma-Separated Values (CSV), UTF-8 encoded.
- **Attributes Required:**
  - `EmployeeID` (Alphanumeric/Integer, Primary Key)
  - `FirstName`, `LastName` (String)
  - `Department` (Categorical String)
  - `JobTitle` (Categorical String)
  - `HireDate` (ISO-8601 Date format: YYYY-MM-DD)
  - `Salary` (Numeric, Non-negative, 2 decimal places)
  - `ExperienceYears` (Numeric, Integer/Float $\ge 0$)
  - `EducationLevel` (Categorical: High School, Bachelor's, Master's, PhD)
  - `Location` (Categorical String / City)
  - `PerformanceScore` (Categorical / Ordinal 1-5)

---

## 6. Acceptance Criteria

1. **Department Averages:** All department average salaries calculated via Python, SQL, and Excel must match identically.
2. **Window Ranking Correctness:** `RANK()` must skip positions on tied salaries ($1, 2, 2, 4$), while `DENSE_RANK()` must not skip ($1, 2, 2, 3$).
3. **Temporal Hiring Velocity:** Monthly and yearly hiring counts must accurately reflect employee onboarding timestamps without counting quarantined future dates.
4. **Data Quality Documentation:** All anomalies (duplicates, future dates, negative values) must be explicitly quantified in `reports/data_quality_log.csv`.
5. **Zero Test Failures:** 100% of pipeline validation tests in `tests/test_pipeline.py` must achieve `PASS` status.
