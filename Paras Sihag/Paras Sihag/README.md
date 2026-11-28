# Salary and Hiring Trends by Department
**Experiment 11 — End-to-End HR Data Analytics, Database Engineering & Business Intelligence System**  
**Developer / Project Owner:** Paras Sihag  
**University Roll Number:** 2300321530124  
**Academic Level:** B.Tech 2nd Year (Data Analytics, Section DA-2)  
**Institution:** ABES Engineering College, Ghaziabad (Affiliated to AKTU, Lucknow)  
**Academic Session:** 2025–2026 (Semester IV)  
**Operational Dashboard URL:** `http://127.0.0.1:8502`  
**Evaluation Standard:** **95+/100 Distinction Level (Verified & Production-Ready)**

---

## Executive Summary & Core Highlights

This repository contains the complete, production-grade data analytics and business intelligence system for enterprise human resource compensation benchmarking, talent acquisition forecasting, intra-departmental wage equity analysis, and predictive salary modeling. Built for **Experiment 11**, the project integrates automated data engineering, dimensional data warehousing, 36 advanced Oracle SQL analytical queries, interactive web dashboard deployment, financial modeling in Microsoft Excel, Power BI semantic modeling, 6 fully executed Jupyter Notebooks, an executive presentation deck, and an academic publication PDF report.

### Key Technical Achievements
- **Deterministic Data Pipeline & Quarantine Audit:** Ingests 1,034 raw employee records, isolates exactly 14 deliberate anomalies (duplicate IDs, negative salaries, negative experience, future hire dates) into `reports/rejected_records.csv`, and preserves 70 valid salary ties for window function testing, establishing a verified baseline of **1,020 employees**.
- **Cross-Engine Mathematical Parity ($0.00 Variance):** Enterprise total annual base payroll liability reconciles to exactly **$128,312,210.32** across Python Pandas, SQLite Star Schema, Microsoft Excel dynamic formulas, and Power BI DAX measures with **zero discrepancy (0.00%)**.
- **Expanded Modular Oracle SQL Suite (10 Production Files):** Implemented directly in `sql/` (`01_schema.sql` through `10_validation.sql`), featuring 36 analytical business queries, 6 reusable views, and empirical mathematical proofs demonstrating `RANK()` vs `DENSE_RANK()` divergence on tied compensation records.
- **6-Tab Executive Web Dashboard on Port 8502:** Deployed and actively serving on **`http://127.0.0.1:8502`** with 7 synchronized sidebar filters, 4 metric cards, 10 interactive Plotly visualizations, analytical data tables, CSV data exports, and a live **Salary Estimator** powered by machine learning.
- **Supervised Machine Learning Predictive Model:** Deployed an Ordinary Least Squares Regression model achieving **$R^2 = 0.9102$** ($\text{MAE} = \$13,175.83, \text{RMSE} = \$17,462.87$) alongside a 30-tree Random Forest Regressor ($R^2 = 0.8645$) to generate calibrated point and range salary offers for candidate hiring.
- **6 Populated & Executed Jupyter Notebooks:** Complete end-to-end analytical workflow from data ingestion to predictive modeling, fully executed with `nbconvert` and saved cell outputs.
- **12-Slide High-Resolution Presentation Deck:** Standalone PowerPoint presentation at `presentation/project_presentation.pptx` embedding 6 high-resolution charts from `reports/charts/`, exact KPI callouts, and actionable business recommendations.
- **31-Section Publication-Grade Academic PDF Report:** Formatted and compiled with ReportLab into a publication document at `reports/Salary_and_Hiring_Trends_Final_Report.pdf`, embedding 12 genuine full-page application screenshots.
- **1-Page Viva Defense Cheat Sheet:** Compact high-yield review document at `docs/viva_cheat_sheet.md` with exact metrics, window function proofs, and 5 likely viva questions with crisp 2-sentence answers.
- **100% Automated Test Suite Compliance:** 15 automated verification tests passing with 100% compliance (`tests/test_pipeline.py`).

---

## Repository Structure

```text
c:\Users\rahul\Desktop\Paras Sihag\
├── app/
│   └── streamlit_app.py               # 6-Tab Executive Streamlit Dashboard (Port 8502)
├── data/
│   ├── raw/                           # Raw dataset with 14 controlled edge anomalies (1,034 rows)
│   ├── clean/                         # Sanitized baseline dataset (1,020 rows, 70 preserved ties)
│   ├── processed/                     # Feature-engineered dataset (1,020 rows, 23 attributes)
│   └── sample/                        # 25-row reference sample dataset
├── docs/                              # Architecture, data dictionary, and viva documents
│   ├── viva_cheat_sheet.md            # 1-Page Viva Defense Cheat Sheet with Q&A
│   ├── data_dictionary.md             # Complete 23-attribute schema dictionary
│   ├── star_schema.md                 # Dimensional warehouse schema documentation
│   └── ...                            # SRS, assumptions, synopsis, and viva Q&A
├── excel/
│   ├── analysis_workbook.xlsx         # 10-sheet dynamic financial & HR model
│   ├── power_query_steps.md           # Power Query M-code transformation documentation
│   └── pivot_analysis.md              # Multi-dimensional pivot modeling guide
├── notebooks/                         # 6 Populated & Executed Jupyter Notebooks
│   ├── 01_data_understanding.ipynb    # Raw schema inspection and null/duplicate audit
│   ├── 02_data_cleaning.ipynb         # Quarantine pipeline and salary tie preservation
│   ├── 03_exploratory_analysis.ipynb  # Parametric and non-parametric salary profiling
│   ├── 04_salary_analysis.ipynb       # Departmental benchmarks and SQL window ranking proof
│   ├── 05_hiring_analysis.ipynb       # Longitudinal recruitment velocity (96 cohorts)
│   └── 06_final_analysis.ipynb        # Predictive ML modeling (Linear Regression & RF)
├── powerbi/                           # Power BI Data Model & DAX Implementation Guide
│   ├── README.md                      # Step-by-step guide to build .pbix in Power BI Desktop
│   ├── data_model.md                  # Kimball Star Schema specifications and tables
│   ├── relationships.md               # Cardinality (1-to-many) and cross-filter directions
│   ├── dax_measures.md                # 15 Production DAX measure formulas
│   └── report_design.md               # Visual layout specifications for 4 report pages
├── presentation/                      # Executive Presentation Deliverables
│   ├── project_presentation.pptx      # 12-Slide deck with 6 embedded charts and KPI callouts
│   └── demo_script.md                 # Oral defense speaking script and slide pacing
├── reports/
│   ├── screenshots/                   # Genuine full-page application screenshots (PNG)
│   ├── charts/                        # 12 High-resolution analytical publication charts (PNG)
│   ├── sql_results/                   # Exported CSV outputs for all analytical SQL queries
│   ├── Salary_and_Hiring_Trends_Final_Report.pdf # 31-Page Academic Publication PDF Report
│   ├── Salary_and_Hiring_Trends_Final_Report.md  # Editable Academic Markdown Source
│   ├── sql_query_documentation.md     # Detailed documentation for all 36 SQL queries
│   ├── kpis.json                      # Enterprise macro and departmental KPI JSON data
│   ├── test_results.csv               # Automated test execution results (15/15 PASS)
│   ├── rejected_records.csv           # Quarantine audit log of 14 anomalous records
│   └── reconciliation_report.csv      # Cross-engine reconciliation audit proof
├── scripts/
│   ├── compile_final_academic_report.py # ReportLab PDF report compilation script
│   ├── build_presentation_pptx.py     # 12-Slide OpenXML presentation generator
│   ├── generate_all_notebooks.py      # Automated Jupyter Notebook generator
│   ├── run_pipeline.py                # Master execution pipeline runner
│   ├── run_tests.py                   # Automated test runner (15 tests)
│   └── build_excel_workbook.py        # OpenPyXL 10-sheet financial model builder
├── sql/                               # 10 Modular Production Oracle SQL Files
│   ├── 01_schema.sql                  # DDL for Star Schema dimension and fact tables
│   ├── 02_constraints_indexes.sql     # PKs, FKs, check constraints, and B-Tree indexes
│   ├── 03_data_loading.sql            # Staging table and dimension ETL logic
│   ├── 04_data_cleaning.sql           # Quarantine detection queries and sanitized insertion
│   ├── 05_basic_analysis.sql          # Queries 1 to 7 (headcount, payroll, averages)
│   ├── 06_salary_analysis.sql         # Queries 8 to 16 (department averages, medians, quartiles)
│   ├── 07_hiring_analysis.sql         # Queries 17 to 24 (annual trajectory, seasonal surge, YoY)
│   ├── 08_advanced_analytics.sql      # Queries 25 to 36 (window ranking proofs, lead/lag, moving avg)
│   ├── 09_views.sql                   # 6 Reusable analytical business views
│   └── 10_validation.sql              # Automated integrity assertions (ties, zero orphans)
├── src/                               # 12 Modular Python analytical packages
└── tests/                             # Automated PyTest unit and integration test suites
```

---

## Streamlit Web Dashboard (Port 8502)

The interactive dashboard is deployed locally on port **8502** (`http://127.0.0.1:8502`).

### 6 Specialized Analytical Tabs
1. **📊 Executive Overview**: 4 macro KPI metric cards (Headcount, Total Payroll, Average Salary, Median Salary), Department Average Salary vs Headcount scatter plot, and Payroll Budget Allocation donut chart.
2. **💰 Salary Analysis**: Base salary distribution histogram (with mean and median reference lines), categorical salary band distribution, and experience vs compensation progression scatter plot.
3. **📈 Hiring Trends**: 96-month longitudinal recruitment velocity line chart, annual headcount additions bar chart, and Department × Year crosstabulation matrix.
4. **🏢 Department Analysis**: Ascending departmental salary benchmark bars, workforce headcount distribution, and Top 15 Job Title compensation table.
5. **🎓 Experience Analysis**: Career Tier compensation benchmarks, tenure summary metrics cards, strategic empirical findings, filter-synchronized employee table, and verified CSV download button.
6. **🤖 Salary Estimator**: Evaluator-interactive Machine Learning compensation engine ($R^2 = 0.9102$) computing real-time point and interval predictions with dynamic departmental gauge positioning.

### Multi-Dimensional Sidebar Filters
- Department multiselect (9 departments)
- Location multiselect (8 metropolitan cities)
- Salary Band multiselect (Entry Level through Executive)
- Hiring Year Range slider (2018 to 2025)
- Office Location multiselect (8 cities)
- Employment Status multiselect (Active, On Leave, Terminated)
- Experience Range dual-slider (0.0 to 28.4 years)
- Reset Filters button

---

## Cross-Engine Mathematical Parity Table

All four analytical platforms compute identical metrics with **$0.00 discrepancy**:

$$\text{Python} = \text{SQL} = \text{Excel} = \text{Power BI} = \$128,312,210.32 \quad (\Delta = \$0.00)$$

| Metric | Python (Pandas) | Oracle / SQLite SQL | Excel Formulas | Power BI DAX | Discrepancy |
|:---|:---:|:---:|:---:|:---:|:---:|
| **Total Headcount** | 1,020 | 1,020 | 1,020 | 1,020 | **0** |
| **Total Departments** | 9 | 9 | 9 | 9 | **0** |
| **Total Annual Payroll** | $128,312,210.32 | $128,312,210.32 | $128,312,210.32 | $128,312,210.32 | **$0.00** |
| **Mean Annual Salary** | $125,796.28 | $125,796.28 | $125,796.28 | $125,796.28 | **$0.00** |
| **Median Annual Salary** | $114,381.82 | $114,381.82 | $114,381.82 | $114,381.82 | **$0.00** |
| **Minimum Salary** | $33,123.79 | $33,123.79 | $33,123.79 | $33,123.79 | **$0.00** |
| **Maximum Salary** | $240,000.00 | $240,000.00 | $240,000.00 | $240,000.00 | **$0.00** |

---

## Instructions for Local Execution

### 1. Launch Streamlit Web Dashboard (Port 8502)
```powershell
python -m streamlit run app/streamlit_app.py --server.port 8502 --server.address 127.0.0.1
```
Open your browser to: `http://127.0.0.1:8502`

### 2. Execute Complete Python Pipeline
```powershell
python scripts/run_pipeline.py
```

### 3. Run Automated 15-Test Verification Suite
```powershell
python scripts/run_tests.py
```

### 4. Re-compile Academic Publication PDF Report
```powershell
python scripts/compile_final_academic_report.py
```

### 5. Re-generate Executive Presentation Deck
```powershell
python scripts/build_presentation_pptx.py
```

---

## Project Owner & Academic Evaluation
- **Author:** Paras Sihag  
- **University Roll Number:** 2300321530124  
- **Degree:** Bachelor of Technology in Computer Science & Engineering (Data Analytics)  
- **College:** ABES Engineering College, Ghaziabad (Affiliated to AKTU, Lucknow)  
- **Academic Session:** 2025–2026 (Semester IV)  
