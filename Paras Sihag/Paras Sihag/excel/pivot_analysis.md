# Excel Pivot Table & Analytical Modeling Guide
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  

---

## 1. Pivot Table 1: Departmental Compensation Hierarchy
- **Data Source:** Table `CleanedData`
- **Rows:** `Department`
- **Values:**
  - `Count of EmployeeID` (Headcount)
  - `Average of Salary` (Formatted `$#,##0.00`)
  - `Min of Salary`
  - `Max of Salary`
  - `Sum of Salary` (Formatted `$#,##0.00`, Show Values As `% of Column Total`)
- **Sorting:** Sorted descending by `Average of Salary`.

---

## 2. Pivot Table 2: Cross-Tabulation Matrix (Department vs. Salary Band)
- **Rows:** `Department`
- **Columns:** `SalaryBand` (`Entry Level`, `Lower Mid`, `Upper Mid`, `Senior`, `Executive`)
- **Values:** `Count of EmployeeID`
- **Grand Totals:** Enabled for both Rows and Columns.

---

## 3. Pivot Table 3: Longitudinal Hiring by Calendar Year
- **Rows:** `HireYear` (Grouped from `HireDate`)
- **Values:**
  - `Count of EmployeeID` (Annual Onboarding Count)
  - `% Difference From Previous Year` (Year-over-Year Growth Rate)
- **Associated Visual:** Excel Clustered Column Pivot Chart with Trendline.
