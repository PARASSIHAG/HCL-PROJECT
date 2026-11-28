# Power BI Four-Page Report Design Specifications
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  

---

## Page 1: Executive Overview
- **Header:** Corporate HR Analytics Dashboard | Executive Summary
- **KPI Card Row:**
  1. `[Total Employees]` (1,020 Active Staff)
  2. `[Average Salary]` ($125,796.28)
  3. `[Total Salary Expenditure]` ($128.31M Annual Payroll)
  4. `[Total Departments]` (9 Functional Units)
- **Visuals:**
  - **Bar Chart (Top Left):** Employee Count by Department (Clustered horizontal bar, sorted descending).
  - **Bar Chart (Top Right):** Average Base Salary by Department (Navy blue palette with data labels).
  - **Line Chart (Bottom Left):** Monthly Hiring Trend (2018–2025 recruitment velocity).
  - **Donut Chart (Bottom Right):** Payroll Budget Expenditure Share by Department.
- **Slicers (Top Ribbon):** Department Dropdown, Year Slider (2018–2025), Location Multi-select.

---

## Page 2: Departmental Salary & Ranking Analysis
- **Header:** Departmental Compensation Equity & Hierarchy Ranking
- **Visuals:**
  - **Matrix Visual:** Department Salary Summary (Headcount, Average Salary, Median Salary, Min, Max, Total Expenditure).
  - **Rank Comparison Table:** Side-by-side comparison of `RANK()` vs `DENSE_RANK()` demonstrating the gap created by tied salaries.
  - **Box & Whisker Plot:** Departmental wage spread, quartiles, and executive outliers.
  - **Bar Chart:** Top 15 Highest-Compensated Job Titles in the Enterprise.
- **Interactive Slicers:** Job Family Slicer, Salary Band Slicer (`Entry Level` to `Executive`).

---

## Page 3: Recruitment & Hiring Velocity
- **Header:** Talent Acquisition Velocity & Longitudinal Trends
- **Visuals:**
  - **Area / Line Chart:** Chronological Monthly Onboarding Volume with Trend Line.
  - **Bar Chart:** Annual Headcount Growth (2018 to 2025).
  - **Heatmap Matrix:** Department vs Calendar Year recruitment matrix.
  - **KPI Cards:** Busiest Hiring Year (2025), Busiest Month, Average Monthly Run-rate (10.6 hires/month).
- **Drill-Through Target:** Right-click department on Page 1 or 2 drills through to detailed departmental onboarding history.

---

## Page 4: Strategic HR Insights & Recommendations
- **Header:** Strategic Workforce Planning & Compensation Advisory
- **Visuals:**
  - **Scatter Plot with Trendline:** Annual Base Salary vs Professional Industry Experience (Tenure progression).
  - **Pyramid / Bar Visual:** Salary Band Distribution (Entry, Lower Mid, Upper Mid, Senior, Executive).
  - **Callout Insight Cards:**
    - *Insight 1:* Legal and Engineering command 48% higher average compensation than operational support functions.
    - *Insight 2:* Ranks jump by 31 positions after tied top earners when using standard `RANK()`; recommend `DENSE_RANK()` for fair employee performance banding.
    - *Insight 3:* Hiring rate has maintained a stable ~128 hires/year average, proving steady enterprise expansion.
- **Recommendations Panel:** Structured compensation grading, standardized salary band ceilings, and quarterly recruitment planning.
