# Star Schema Dimensional Model
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  
**Target:** Business Intelligence & Power BI Data Warehouse Model  

---

## 1. Dimensional Architecture Overview

To support high-performance analytical querying, slice-and-dice exploration, and Power BI DAX calculations, the relational staging schema is modeled into a classic **Kimball Star Schema**.

The dimensional model consists of one central fact table (`FactEmployeeSalary`) surrounded by five conformed dimension tables:
1. `DimEmployee` (SCD Type 1 / Employee demographics)
2. `DimDepartment` (Functional business units)
3. `DimJob` (Job roles and levels)
4. `DimDate` (Calendar time dimension for temporal hiring velocity)
5. `DimLocation` (Metropolitan geographic branches)

---

## 2. Star Schema Diagram (Mermaid)

```mermaid
classDiagram
    class FactEmployeeSalary {
        +int FactSalaryKey PK
        +int EmployeeKey FK
        +int DepartmentKey FK
        +int JobKey FK
        +int DateKey FK
        +int LocationKey FK
        +decimal BaseSalary
        +decimal ExperienceYears
        +decimal TenureYears
        +int PerformanceScore
        +int EmployeeCount
    }

    class DimEmployee {
        +int EmployeeKey PK
        +string EmployeeID UK
        +string FullName
        +string FirstName
        +string LastName
        +string EducationLevel
        +string EmploymentStatus
    }

    class DimDepartment {
        +int DepartmentKey PK
        +string DepartmentName UK
        +string Division
    }

    class DimJob {
        +int JobKey PK
        +string JobTitle UK
        +string JobFamily
        +string DefaultSalaryBand
    }

    class DimDate {
        +int DateKey PK
        +date FullDate UK
        +int Year
        +int Quarter
        +int MonthNumber
        +string MonthName
        +string YearMonth
        +int DayOfWeek
    }

    class DimLocation {
        +int LocationKey PK
        +string City UK
        +string StateRegion
        +string Country
    }

    DimEmployee "1" --> "*" FactEmployeeSalary : joins
    DimDepartment "1" --> "*" FactEmployeeSalary : categorizes
    DimJob "1" --> "*" FactEmployeeSalary : classifies
    DimDate "1" --> "*" FactEmployeeSalary : temporal_anchor
    DimLocation "1" --> "*" FactEmployeeSalary : locates
```

---

## 3. Dimensional Attribute Specifications

### 3.1 Central Fact Table: `FactEmployeeSalary`
- **Granularity:** One row per individual active employee contract record.
- **Surrogate Keys:**
  - `FactSalaryKey` (Primary Key, Integer)
  - `EmployeeKey` (Foreign Key $\to$ `DimEmployee`)
  - `DepartmentKey` (Foreign Key $\to$ `DimDepartment`)
  - `JobKey` (Foreign Key $\to$ `DimJob`)
  - `DateKey` (Foreign Key $\to$ `DimDate`, hire date reference)
  - `LocationKey` (Foreign Key $\to$ `DimLocation`)
- **Additive Measures:**
  - `BaseSalary`: Annual gross base compensation ($). Fully additive across departments and jobs.
  - `EmployeeCount`: Uniform integer constant ($1$) for atomic headcount summation.
- **Semi-Additive / Non-Additive Measures:**
  - `ExperienceYears`: Prior industry experience in decimal years.
  - `TenureYears`: Company tenure calculated relative to audit benchmark date.
  - `PerformanceScore`: Ordinal rating (1 to 5).

### 3.2 Dimension: `DimEmployee`
- `EmployeeKey` (Surrogate PK)
- `EmployeeID` (Natural Business Key, e.g. `EMP-01042`)
- `FullName`, `FirstName`, `LastName`
- `EducationLevel` (`High School`, `Bachelor's`, `Master's`, `PhD`)
- `EmploymentStatus` (`Active`, `On Leave`, `Terminated`)

### 3.3 Dimension: `DimDepartment`
- `DepartmentKey` (Surrogate PK)
- `DepartmentName` (`Data Analytics`, `Engineering`, `Finance`, `Healthcare Support`, `Human Resources`, `Legal`, `Marketing`, `Operations`, `Sales`)
- `Division` (Technology, Business Operations, Corporate Services)

### 3.4 Dimension: `DimJob`
- `JobKey` (Surrogate PK)
- `JobTitle` (`Senior Software Engineer`, `Data Analyst`, etc.)
- `JobFamily` (`Software & Data`, `Sales & Business`, `Finance & Accounting`, `People & Culture`)
- `DefaultSalaryBand` (`Entry Level`, `Lower Mid`, `Upper Mid`, `Senior`, `Executive`)

### 3.5 Dimension: `DimDate`
- `DateKey` (Surrogate PK, integer format `YYYYMMDD`, e.g., `20210418`)
- `FullDate` (DATE)
- `Year` (e.g. `2021`)
- `Quarter` (e.g. `Q2`)
- `MonthNumber` (`1` through `12`)
- `MonthName` (`January` through `December`)
- `YearMonth` (`2021-04`)
- `DayOfWeek` (`1` through `7`)

### 3.6 Dimension: `DimLocation`
- `LocationKey` (Surrogate PK)
- `City` (`New York`, `San Francisco`, `Chicago`, `Austin`, `Boston`, `Seattle`, `Atlanta`, `Dallas`)
- `Country` (`United States`)
