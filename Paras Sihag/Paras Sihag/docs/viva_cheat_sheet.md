# 1-Page Viva Defense Cheat Sheet
**Experiment 11: Salary and Hiring Trends by Department**  
**Student:** Paras Sihag | **Roll No:** 2300321530124 | **Institution:** ABES Engineering College  
**Operational Dashboard:** `http://127.0.0.1:8502` | **Status:** 100% Verified Distinction Standard  

---

## 1. Exact Dataset Metrics & Pipeline Hygiene
* **Raw Dataset Ingestion:** **1,034 records** $\times$ 12 columns.
* **Deterministic Quarantine:** **14 anomalous records** isolated into `reports/rejected_records.csv` (5 duplicate IDs, 3 missing mandatory fields, 3 non-positive salaries, 2 negative experience, 1 future hire date).
* **Sanitized Production Baseline:** **1,020 employees** spanning 9 corporate departments across 8 metropolitan office locations.
* **Preserved Salary Ties:** Exactly **70 identical compensation records** preserved for SQL window function testing.
* **Temporal Horizon:** **8 calendar years** (January 1, 2018 to December 31, 2025; 96 monthly cohorts).

---

## 2. Reconciled Core Enterprise KPIs (`reports/kpis.json`)
* **Total Corporate Annual Base Payroll:** **$128,312,210.32** (Reconciled with **$0.00 discrepancy** across Python, SQL, Excel, and Power BI).
* **Mean Annual Base Salary:** **$125,796.28**
* **Median Annual Base Salary:** **$114,381.82**
* **Parametric Skewness:** **+$11,414.46** (Rightward compensation tail driven by executive and principal engineering roles).
* **Salary Spread:** Min **$33,123.79** to Max **$240,000.00**.
* **Highest-Paying Department:** **Legal** ($148,543.67 avg across 33 staff).
* **Largest Department & Payroll:** **Engineering** (273 staff; **$39,325,523.55**; **30.65%** of total corporate payroll).
* **Lowest-Paying Department:** **Healthcare Support** ($88,792.23 avg across 34 staff).
* **Busiest Recruitment Year:** **2024** (145 new hires); Peak Month: **October 2018** (22 new hires).

---

## 3. Key SQL Window Functions & Behavioral Proof
* **`RANK()`:** Computes relative competition rank with gaps. On 31 tied Senior Software Engineers at $240,000.00 receiving **Rank 1**, `RANK()` skips 30 positions, assigning **Rank 32** to the next employee ($225,000.00).
* **`DENSE_RANK()`:** Computes contiguous ranking without gaps. On the same 31 tied engineers at **Rank 1**, `DENSE_RANK()` advances sequentially to **Rank 2** for the next employee. It is mathematically required for corporate bonus tiers.
* **`ROW_NUMBER()`:** Enforces strictly unique, non-tied sequential integers (1 through 31) for deterministic UI pagination.
* **`LAG()`:** Accesses previous calendar periods within partitions to calculate Month-over-Month (MoM) and Year-over-Year (YoY) recruitment velocity.

---

## 4. Supervised Predictive Model Metrics
* **Linear Regression (OLS):** **$R^2 = 0.9102$** on 20% holdout test data (91.02% of salary variance explained); **$\text{MAE} = \$13,175.83$**; **$\text{RMSE} = \$17,462.87$**.
* **Random Forest Regressor (30 Trees):** **$R^2 = 0.8645$**; **$\text{MAE} = \$15,240.10$**.
* **Primary Feature Drivers:** `ExperienceYears` accounts for **~42%** of predictive importance, followed by Senior Technical job titles (+$45k–$75k premium) and Legal counsel (+$60k premium).
* **Production Deployment:** Live point and interval compensation estimator integrated into **Streamlit Tab 6 (Port 8502)**.

---

## 5. Top 5 Likely Viva Questions & 2-Sentence Answers

### Q1: Why did you implement a Kimball Star Schema instead of 3rd Normal Form (3NF)?
> **Answer:** A Kimball Star Schema denormalizes dimensions around a central numerical fact table (`FACT_EMPLOYEE_SALARY`), minimizing expensive multi-table relational joins for high-performance OLAP aggregations. This architecture directly enables sub-millisecond query execution in business intelligence tools like Power BI and Streamlit.

### Q2: What is the empirical difference between `RANK()` and `DENSE_RANK()`, and why does it matter to HR leadership?
> **Answer:** When salary ties occur, `RANK()` skips subsequent integer positions (jumping from 1 to 32 across 31 tied engineers), whereas `DENSE_RANK()` assigns contiguous sequential ranks (1 to 2). Using `RANK()` in corporate evaluation systems unfairly penalizes high performers by creating artificial percentile rank voids, making `DENSE_RANK()` the equitable standard for bonus tiering.

### Q3: How did you prove that payroll calculations are mathematically identical across all platforms?
> **Answer:** We executed identical aggregation formulas across Python Pandas (`df['Salary'].sum()`), SQLite Star Schema (`SUM(BASE_SALARY)`), Microsoft Excel (`=SUM(Cleaned_Data!G:G)`), and Power BI DAX (`[Total Salary Expenditure]`). All four engines reconciled to exactly **$128,312,210.32** with **$0.00 discrepancy**, verified by automated test assertions.

### Q4: Why is an $R^2$ of 0.9102 significant for the Salary Estimator regression model?
> **Answer:** An $R^2$ of 0.9102 indicates that 91.02% of all salary variation across the enterprise is explained by professional experience, operating department, and standardized job titles. This high goodness-of-fit allows HR talent acquisition teams to generate objective, calibrated compensation offers that eliminate uncalibrated lateral hiring premiums.

### Q5: What is the single biggest fiscal vulnerability identified, and how should management address it?
> **Answer:** Engineering consumes **30.65%** ($39.32M) of total corporate payroll liabilities across 273 personnel, meaning a mere 5% uncalibrated salary increase in Engineering costs $1.96M annually (exceeding 65% of Healthcare Support's entire budget). Management must enforce strict C-suite compensation review thresholds for technical roles and establish structured salary grade bands to prevent off-cycle wage compression.
