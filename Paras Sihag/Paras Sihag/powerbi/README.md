# Power BI Data Model & DAX Implementation Guide
**Experiment 11: Salary and Hiring Trends by Department**  
**Developer / Author:** Paras Sihag | **Institution:** ABES Engineering College  

---

## Overview

This directory provides the technical specifications, dimensional star schema architecture, production DAX measures, and multi-page layout designs to build or audit the enterprise Power BI analytical report (`.pbix`) using `data/processed/hr_salary_data_processed.csv`.

The data model reconciles corporate payroll liabilities to **$128,312,210.32** across 1,020 employees with **$0.00 discrepancy** against Python, SQLite Star Schema, and Microsoft Excel.

---

## Directory Contents

| File | Purpose |
|:---|:---|
| [`data_model.md`](data_model.md) | Kimball Star Schema specifications, table schemas, and data types |
| [`relationships.md`](relationships.md) | Cardinality definitions (1-to-many) and single-directional cross-filtering |
| [`dax_measures.md`](dax_measures.md) | 15 production DAX measures (aggregations, ratios, and time intelligence) |
| [`report_design.md`](report_design.md) | Visual layout specifications for 4 executive reporting pages |

---

## Step-by-Step Guide to Build `.pbix` in Power BI Desktop

### Step 1: Ingest Processed Data
1. Open **Power BI Desktop**.
2. Select **Get Data** -> **Text/CSV**.
3. Browse and select: `data/processed/hr_salary_data_processed.csv` (1,020 rows, 23 columns).
4. Click **Transform Data** to open Power Query Editor.

### Step 2: Dimensional Star Schema Extraction (Power Query)
From the primary table, create the 5 conformed dimension tables and central fact table as defined in [`data_model.md`](data_model.md):
- **`DimDepartment`**: Reference query -> Group by `Department` -> Add Index Column `DepartmentKey`.
- **`DimJob`**: Reference query -> Group by `JobTitle` -> Add Index Column `JobKey`.
- **`DimLocation`**: Reference query -> Group by `Location` -> Add Index Column `LocationKey`.
- **`DimEmployee`**: Reference query -> Select `EmployeeID`, `FirstName`, `LastName`, `EducationLevel`, `EmploymentStatus` -> Add `EmployeeKey`.
- **`DimDate`**: Generate contiguous dates from `2018-01-01` to `2025-12-31` -> Mark as Date Table.
- **`FactEmployeeSalary`**: Merge dimension keys, retain numerical metrics (`BaseSalary`, `ExperienceYears`, `PerformanceScore`, `TenureYears`), and remove redundant text attributes.
5. Click **Close & Apply**.

### Step 3: Establish Relational Cardinality
In the **Model View**, establish 1-to-many (`1:*`) unidirectional relationships from dimensions to the central fact table as documented in [`relationships.md`](relationships.md):
- `DimDepartment[DepartmentKey]` 1 -> * `FactEmployeeSalary[DepartmentKey]`
- `DimJob[JobKey]` 1 -> * `FactEmployeeSalary[JobKey]`
- `DimLocation[LocationKey]` 1 -> * `FactEmployeeSalary[LocationKey]`
- `DimEmployee[EmployeeKey]` 1 -> * `FactEmployeeSalary[EmployeeKey]`
- `DimDate[DateKey]` 1 -> * `FactEmployeeSalary[DateKey]`

### Step 4: Implement DAX Measures
Create an empty table `_Measures` and insert the 15 production DAX measures from [`dax_measures.md`](dax_measures.md):
- **Core Aggregations:** `[Total Employees]`, `[Total Salary Expenditure]`, `[Average Salary]`, `[Median Salary]`, `[Min Salary]`, `[Max Salary]`
- **Ranking & Department:** `[Department Rank]`, `[Pct of Total Payroll]`, `[Salary vs Dept Avg Ratio]`
- **Time Intelligence:** `[Total Hires]`, `[Prior Month Hires]`, `[MoM Hiring Growth %]`, `[Prior Year Hires]`, `[YoY Hiring Growth %]`, `[3M Moving Avg Hires]`

### Step 5: Construct 4-Page Executive Dashboard
Follow the visual layout guidelines in [`report_design.md`](report_design.md):
1. **Page 1: Executive Overview** (KPI cards, Dept Salary vs Headcount scatter, Budget Donut).
2. **Page 2: Salary Disparity & Bands** (Salary histogram, salary band matrix, experience vs salary scatter).
3. **Page 3: Longitudinal Hiring Trends** (96-month hiring line chart, seasonal surge bars, YoY growth).
4. **Page 4: Department Benchmarking** (Department rankings, job title salary ladder table).

### Step 6: Verify Model Accuracy
Verify the card visual for `[Total Salary Expenditure]` matches exactly **$128,312,210.32** and `[Total Employees]` equals **1,020**. Save the file as `powerbi/hr_salary_analytics.pbix`.
