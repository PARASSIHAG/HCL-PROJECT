# Entity Relationship (ER) Diagram
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  
**Architecture:** 3rd Normal Form (3NF) Relational Architecture  

---

## 1. Relational ER Diagram (Mermaid)

```mermaid
erDiagram
    DEPARTMENT ||--o{ EMPLOYEE : employs
    JOB_ROLE ||--o{ EMPLOYEE : assigns
    LOCATION ||--o{ EMPLOYEE : stations
    EMPLOYEE ||--o{ SALARY_HISTORY : receives
    EMPLOYEE ||--o{ PERFORMANCE_REVIEW : evaluated_in

    DEPARTMENT {
        int DepartmentID PK
        string DepartmentName UK
        string Division
        string CostCenter
    }

    JOB_ROLE {
        int JobID PK
        string JobTitle UK
        string JobLevel
        decimal MinSalary
        decimal MaxSalary
    }

    LOCATION {
        int LocationID PK
        string City UK
        string State
        string Country
    }

    EMPLOYEE {
        string EmployeeID PK
        string FirstName
        string LastName
        int DepartmentID FK
        int JobID FK
        int LocationID FK
        date HireDate
        decimal ExperienceYears
        string EducationLevel
        string EmploymentStatus
    }

    SALARY_HISTORY {
        int SalaryRecordID PK
        string EmployeeID FK
        decimal BaseSalary
        date EffectiveDate
        string PayFrequency
    }

    PERFORMANCE_REVIEW {
        int ReviewID PK
        string EmployeeID FK
        int ReviewYear
        int PerformanceRating
    }
```

---

## 2. Relational Schema Entity Specifications

### 2.1 Entity: `DEPARTMENT`
- **Primary Key:** `DepartmentID` (INTEGER, Identity)
- **Attributes:**
  - `DepartmentName` (VARCHAR2(50), NOT NULL, UNIQUE): Canonical corporate department name.
  - `Division` (VARCHAR2(50)): High-level corporate division.
  - `CostCenter` (VARCHAR2(20)): Accounting ledger cost center code.
- **Relationships:** One-to-many relationship with `EMPLOYEE`.

### 2.2 Entity: `JOB_ROLE`
- **Primary Key:** `JobID` (INTEGER, Identity)
- **Attributes:**
  - `JobTitle` (VARCHAR2(80), NOT NULL, UNIQUE): Official job designation.
  - `JobLevel` (VARCHAR2(20)): Hierarchy level (Entry, Mid, Senior, Lead, Executive).
  - `MinSalary` / `MaxSalary` (NUMBER(12,2)): Statutory salary bracket bounds.
- **Relationships:** One-to-many relationship with `EMPLOYEE`.

### 2.3 Entity: `LOCATION`
- **Primary Key:** `LocationID` (INTEGER, Identity)
- **Attributes:**
  - `City` (VARCHAR2(50), NOT NULL, UNIQUE): Corporate metropolitan site.
  - `Country` (VARCHAR2(50)): Operating jurisdiction.
- **Relationships:** One-to-many relationship with `EMPLOYEE`.

### 2.4 Entity: `EMPLOYEE`
- **Primary Key:** `EmployeeID` (VARCHAR2(16), NOT NULL)
- **Foreign Keys:**
  - `DepartmentID` $\to$ `DEPARTMENT(DepartmentID)`
  - `JobID` $\to$ `JOB_ROLE(JobID)`
  - `LocationID` $\to$ `LOCATION(LocationID)`
- **Attributes:**
  - `FirstName`, `LastName` (VARCHAR2(50))
  - `HireDate` (DATE, NOT NULL, CHECK `HireDate <= DATE '2025-12-31'`)
  - `ExperienceYears` (NUMBER(4,1), CHECK `ExperienceYears >= 0`)
  - `EducationLevel` (VARCHAR2(30))
  - `EmploymentStatus` (VARCHAR2(20))
