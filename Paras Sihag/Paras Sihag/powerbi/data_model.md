# Power BI Data Model & Star Schema Configuration
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  

---

## 1. Relational Cardinality & Filter Directions

The Power BI tabular data model strictly adheres to a **Kimball Star Schema** with unidirectional (1-to-many) cross-filter directions from dimension tables to the central fact table:

| Dimension Table | Primary Key | Fact Table | Foreign Key | Cardinality | Cross-Filter Direction | Security Filtering |
|:---|:---|:---|:---|:---:|:---:|:---:|
| `DimDepartment` | `DepartmentKey` | `FactEmployeeSalary` | `DepartmentKey` | 1 : * | Single (`Dim` filters `Fact`) | No |
| `DimJob` | `JobKey` | `FactEmployeeSalary` | `JobKey` | 1 : * | Single (`Dim` filters `Fact`) | No |
| `DimLocation` | `LocationKey` | `FactEmployeeSalary` | `LocationKey` | 1 : * | Single (`Dim` filters `Fact`) | No |
| `DimEmployee` | `EmployeeKey` | `FactEmployeeSalary` | `EmployeeKey` | 1 : * | Single (`Dim` filters `Fact`) | No |
| `DimDate` | `DateKey` | `FactEmployeeSalary` | `DateKey` | 1 : * | Single (`Dim` filters `Fact`) | No |

---

## 2. Date Table Configuration
- The table `DimDate` is officially designated as a **Mark as Date Table** in Power BI Desktop using `FullDate` as the unique, contiguous calendar key.
- Time intelligence functions (`DATEADD`, `SAMEPERIODLASTYEAR`, `TOTALYTD`) reference `DimDate[FullDate]`.
- Sort-by Column configurations:
  - `MonthName` sorted by `MonthNumber`.
  - `CalendarQuarter` sorted by `QuarterNumber`.
  - `YearMonth` sorted by `DateKey`.

---

## 3. Formatting & Data Types

- `BaseSalary`: Currency format, USD (`$#,##0.00`).
- `ExperienceYears`: Decimal number, 1 decimal place (`0.0`).
- `TenureYears`: Decimal number, 1 decimal place (`0.0`).
- `PerformanceScore`: Whole number (`0`).
- `FullDate`: Short Date (`YYYY-MM-DD`).
