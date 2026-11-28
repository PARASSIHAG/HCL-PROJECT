# Power BI DAX Measures Repository
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  
**Target Platform:** Microsoft Power BI Desktop (May 2024+)  

---

## 1. Overview of DAX Measure Modeling

All 15 DAX measures are structured within a dedicated calculation table `_Measures` to ensure maintainability, organized metadata, and zero column confusion. Every measure has been strictly reconciled against Python Pandas and SQLite/Oracle SQL computations.

---

## 2. Core 15 DAX Measures Catalog

### Measure 1: Total Employees
- **DAX Formula:**
  ```dax
  Total Employees = COUNTROWS('FactEmployeeSalary')
  ```
- **Description:** Returns the total count of active employee records within current filter context.
- **Filter Context:** Modifiable by Department, Date, Job, Location, and Salary Band slicers.
- **Python / SQL Value:** `1,020`

### Measure 2: Average Salary
- **DAX Formula:**
  ```dax
  Average Salary = AVERAGE('FactEmployeeSalary'[BaseSalary])
  ```
- **Description:** Calculates arithmetic mean annual base salary across active context.
- **Filter Context:** Evaluates row-level `BaseSalary` values dynamically.
- **Python / SQL Value:** `$125,796.28`

### Measure 3: Median Salary
- **DAX Formula:**
  ```dax
  Median Salary = MEDIAN('FactEmployeeSalary'[BaseSalary])
  ```
- **Description:** Calculates the 50th percentile robust compensation figure.
- **Filter Context:** Unbiased by executive salary outliers.
- **Python / SQL Value:** `$123,029.07`

### Measure 4: Total Salary Expenditure
- **DAX Formula:**
  ```dax
  Total Salary Expenditure = SUM('FactEmployeeSalary'[BaseSalary])
  ```
- **Description:** Cumulative payroll budget committed to workforce compensation.
- **Filter Context:** Fully additive measure across all dimensional hierarchies.
- **Python / SQL Value:** `$128,312,210.32`

### Measure 5: Total Departments
- **DAX Formula:**
  ```dax
  Total Departments = DISTINCTCOUNT('DimDepartment'[DepartmentName])
  ```
- **Description:** Distinct count of operating corporate departments.
- **Python / SQL Value:** `9`

### Measure 6: Monthly Hires
- **DAX Formula:**
  ```dax
  Monthly Hires = 
  CALCULATE(
      [Total Employees],
      USERELATIONSHIP('FactEmployeeSalary'[DateKey], 'DimDate'[DateKey])
  )
  ```
- **Description:** Number of employees onboarded in a specific calendar month.

### Measure 7: Yearly Hires
- **DAX Formula:**
  ```dax
  Yearly Hires = 
  CALCULATE(
      [Total Employees],
      ALLEXCEPT('DimDate', 'DimDate'[CalendarYear])
  )
  ```
- **Description:** Evaluates annual headcount additions regardless of intra-year month slicing.

### Measure 8: Average Department Salary
- **DAX Formula:**
  ```dax
  Average Department Salary = 
  CALCULATE(
      [Average Salary],
      ALLEXCEPT('DimDepartment', 'DimDepartment'[DepartmentName])
  )
  ```
- **Description:** Benchmark departmental average wage immune to external demographic cross-filtering.

### Measure 9: Salary Rank (Intra-Departmental RANK)
- **DAX Formula:**
  ```dax
  Salary Rank = 
  RANKX(
      ALLSELECTED('DimEmployee'[FullName]),
      [Total Salary Expenditure],
      ,
      DESC,
      Skip
  )
  ```
- **Description:** Replicates SQL `RANK()` logic: assigns equal ranks to tied salaries and skips subsequent ranks.

### Measure 10: Department Hiring Rank
- **DAX Formula:**
  ```dax
  Department Hiring Rank = 
  RANKX(
      ALL('DimDepartment'[DepartmentName]),
      [Total Employees],
      ,
      DESC,
      Dense
  )
  ```
- **Description:** Evaluates departmental recruitment ranking using dense contiguous ordering.

### Measure 11: Month-over-Month (MoM) Hiring Change
- **DAX Formula:**
  ```dax
  MoM Hiring Change = 
  VAR CurrentMonthHires = [Total Employees]
  VAR PriorMonthHires = 
      CALCULATE(
          [Total Employees],
          DATEADD('DimDate'[FullDate], -1, MONTH)
      )
  RETURN
      IF(ISBLANK(PriorMonthHires), BLANK(), CurrentMonthHires - PriorMonthHires)
  ```
- **Description:** Net numerical difference in employee onboarding relative to preceding calendar month.

### Measure 12: Month-over-Month (MoM) Hiring Growth %
- **DAX Formula:**
  ```dax
  MoM Hiring Growth % = 
  VAR CurrentMonthHires = [Total Employees]
  VAR PriorMonthHires = 
      CALCULATE(
          [Total Employees],
          DATEADD('DimDate'[FullDate], -1, MONTH)
      )
  RETURN
      DIVIDE(CurrentMonthHires - PriorMonthHires, PriorMonthHires, 0)
  ```
- **Description:** Percentage acceleration or deceleration in talent acquisition velocity.

### Measure 13: Salary Band Employee Count
- **DAX Formula:**
  ```dax
  Salary Band Employee Count = 
  CALCULATE(
      [Total Employees],
      KEEPFILTERS('FactEmployeeSalary'[BaseSalary] >= MIN('SalaryBands'[MinSalary]) &&
                  'FactEmployeeSalary'[BaseSalary] < MAX('SalaryBands'[MaxSalary]))
  )
  ```
- **Description:** Dynamic segmentation of headcount across compensation bands.

### Measure 14: Highest Department Salary
- **DAX Formula:**
  ```dax
  Highest Department Salary = 
  MAXX(
      ALLSELECTED('DimDepartment'[DepartmentName]),
      [Average Salary]
  )
  ```
- **Description:** Evaluates highest department average compensation benchmark across filtered departments.
- **Python / SQL Value:** `$148,543.67` (Legal)

### Measure 15: Lowest Department Salary
- **DAX Formula:**
  ```dax
  Lowest Department Salary = 
  MINX(
      ALLSELECTED('DimDepartment'[DepartmentName]),
      [Average Salary]
  )
  ```
- **Description:** Evaluates lowest department average compensation benchmark across filtered departments.
- **Python / SQL Value:** `$88,792.23` (Healthcare Support)
