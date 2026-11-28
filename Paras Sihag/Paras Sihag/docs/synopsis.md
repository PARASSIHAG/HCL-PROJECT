# Academic Project Synopsis
**Experiment 11: Salary and Hiring Trends by Department**  
**Candidate Name:** Paras Sihag  
**Roll / Student ID:** 2300320130000 (B.Tech 2nd Year – Data Analytics)  
**Institution:** ABES Engineering College, Ghaziabad  
**Department:** Department of Computer Science & Engineering / Information Technology  
**Academic Session:** 2025–2026  

---

## 1. Project Title
**Salary and Hiring Trends by Department: An End-to-End Analytics, Database Modeling, and Business Intelligence System**

## 2. Introduction
In competitive knowledge and service economies, human capital constitutes both the largest operational expenditure and the primary engine of value creation. Ensuring equitable, market-aligned compensation while maintaining sustainable recruitment velocity requires rigorous data analytics. This project explores departmental compensation hierarchies and longitudinal hiring trends using an empirical dataset of over 1,000 employee records. Through structured data engineering, database modeling, statistical exploration, and interactive business intelligence, the project delivers holistic organizational visibility to executive HR leadership.

## 3. Problem
Organizations frequently suffer from departmental compensation inequities, budget overruns, unmonitored hiring spikes, and analytical discrepancies arising from fragmented spreadsheet tracking. Without centralized data pipelines, HR leaders cannot easily benchmark intra-departmental wage tiers, contrast tied compensation ranks, or forecast recruitment seasonality. Furthermore, raw HR transactional logs often contain anomalies—such as duplicate IDs, negative salaries, salary ties, and future hiring dates—which distort managerial reporting if not rigorously cleansed and reconciled across platforms.

## 4. Objectives
- Establish an automated, repeatable Python data cleaning and validation pipeline capable of isolating edge-case anomalies.
- Architect an enterprise relational schema and dimensional Star Schema optimized for analytical querying.
- Formulate complex Oracle SQL analytical queries utilizing window functions (`RANK()`, `DENSE_RANK()`, `ROW_NUMBER()`, `LAG()`) to dissect salary hierarchies and hiring velocity.
- Reconcile department-wise compensation metrics across Python, SQL, Microsoft Excel, and Power BI DAX models.
- Develop interactive dashboards in Streamlit and Power BI featuring multi-criteria slicing, salary-band segmentation, and drill-through capabilities.
- Construct a comprehensive testing suite guaranteeing zero mathematical divergence between platform engines.

## 5. Scope
The scope encompasses end-to-end data processing for a mid-to-large enterprise workforce across nine core functional departments (Engineering, Data Analytics, Human Resources, Sales, Marketing, Finance, Operations, Healthcare Support, and Legal) spanning historical onboarding records from 2018 to 2025. It evaluates salary distributions, educational levels, job levels, and experience tiers. Scope boundaries exclude payroll disbursement processing, real-time biometric attendance feeds, and live ERP database triggers.

## 6. Data Source
- **Primary Source Foundation:** Legitimate public HR repository structures modeled upon the IBM HR Analytics Employee Attrition & Performance dataset and the Dr. Carla Rich HR Dataset v14 (Kaggle).
- **Dataset Classification:** HR Departmental Compensation & Recruitment Registry.
- **Record Volume:** 1,000+ transactional records with comprehensive attribute coverage including Employee ID, Full Name, Department, Job Title, Education, Experience, Hire Date, Salary, Location, and Status.
- **Supplementary Test Scenarios:** Explicitly documented data-quality test rows injected to validate pipeline resilience against duplicate IDs, salary ties, future hire dates, and negative values.

## 7. Tools and Technologies
- **Programming & Data Science:** Python 3.10+, Pandas, NumPy, SciPy, Matplotlib, Seaborn.
- **Database Management:** Oracle SQL 19c/21c DDL/DML, SQLite 3 fallback engine.
- **Business Intelligence & Reporting:** Microsoft Power BI Desktop (DAX, Star Schema, Slicers), Streamlit Web App.
- **Spreadsheet Analytics:** Microsoft Excel (Power Query specifications, Pivot Tables, SUMIFS/COUNTIFS).
- **Testing & Quality Assurance:** Pytest, custom assertion engines, automated reconciliation logging.
- **Documentation & Publishing:** Markdown, ReportLab (PDF generation), Git / GitHub repository.

## 8. Methodology
The project follows the standard **CRISP-DM (Cross-Industry Standard Process for Data Mining)** methodology:
1. **Business Understanding:** KPI definition, business question formalization, and requirement specification.
2. **Data Understanding & Inspection:** Schema auditing, null evaluation, and structural profiling.
3. **Data Preparation & Cleansing:** Rule-based anomaly quarantine, standardizing department naming, parsing dates, and feature engineering (salary bands, tenure).
4. **Data Modeling & Storage:** Normalization into 3NF and Star Schema; loading into relational staging tables.
5. **Analytical Computation & SQL Querying:** Execution of 15+ business queries using window ranking and aggregation.
6. **Exploratory Data Analysis & Visualization:** Univariate and multivariate statistical visualization.
7. **Business Intelligence Delivery:** Power BI DAX modeling, Excel workbook generation, and Streamlit app deployment.
8. **Evaluation & Verification:** Cross-engine reconciliation, automated test suite execution, and faculty audit.

## 9. Deliverables
1. Complete modular Python pipeline (`src/`) with data loader, cleaner, validator, and visualizer.
2. Production-grade Oracle SQL scripts (DDL, constraints, views, business queries, indexes) and SQLite runner.
3. Fully functional interactive Streamlit dashboard (`app/streamlit_app.py`).
4. Microsoft Excel analysis workbook (`excel/analysis_workbook.xlsx`) with 10 formatted sheets and Pivot tables.
5. Power BI design assets, data model documentation, DAX measure repository, and mockups.
6. Jupyter Notebook (`notebooks/06_final_analysis.ipynb`) with complete narrative markdown and outputs.
7. Automated testing suite (`tests/`) and reconciliation reports (`reports/reconciliation_report.csv`).
8. Executive final academic PDF report (`reports/final_report.pdf`) and 50+ Viva Q&A document.

## 10. Six-Week Project Schedule

| Week | Phase | Key Milestone Deliverables |
|:---:|:---|:---|
| **Week 1** | Project Definition & Dataset Selection | Problem formulation, KPI definition, public dataset auditing, synopsis sign-off (`docs/problem_statement.md`, `docs/synopsis.md`). |
| **Week 2** | Data Exploration, Dictionary & Cleaning | Profiling raw data, anomaly cataloging, building modular Pandas cleansing engine, generating `reports/data_quality_log.csv`. |
| **Week 3** | Database Architecture & Oracle SQL | Star Schema modeling, Oracle DDL generation, SQLite loader implementation, loading dimensions and fact tables. |
| **Week 4** | Advanced SQL Analytics & Window Logic | Formulating 15+ business queries, verifying `RANK()` vs `DENSE_RANK()` with salary ties, lag-based hiring velocity. |
| **Week 5** | Excel Modeling & Power BI Dashboards | Building multi-tab Excel workbook with formulas, constructing Power BI DAX measures, developing Streamlit app. |
| **Week 6** | Testing, Audit, Documentation & Review | Executing test suite, generating charts, producing academic PDF report, viva preparation, and final quality audit. |

## 11. Expected Outcome
The resulting platform establishes a reliable, fully reproducible data analytics solution that demonstrates academic rigour and industry alignment. The analysis provides deep insights into departmental compensation disparities, isolates the mathematical nuances of SQL window ranking, and arms organizational planners with predictive recruitment velocity metrics.
