# Power BI Data Model Relationships
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  

---

```
                                  ┌──────────────────┐
                                  │  DimDepartment   │
                                  ├──────────────────┤
                                  │ DepartmentKey PK │
                                  │ DepartmentName   │
                                  │ Division         │
                                  └─────────┬────────┘
                                            │ 1
                                            │
                                            │ *
┌────────────────┐ 1           * ┌──────────┴───────────┐ *           1 ┌────────────────┐
│   DimEmployee  ├───────────────┤ FactEmployeeSalary   ├───────────────┤     DimJob     │
├────────────────┤               ├──────────────────────┤               ├────────────────┤
│ EmployeeKey PK │               │ FactSalaryKey PK     │               │ JobKey PK      │
│ EmployeeID     │               │ EmployeeKey FK       │               │ JobTitle       │
│ FullName       │               │ DepartmentKey FK     │               │ JobFamily      │
│ EducationLevel │               │ JobKey FK            │               │ DefaultBand    │
└────────────────┘               │ DateKey FK           │               └────────────────┘
                                 │ LocationKey FK       │
                                 │ BaseSalary           │
                                 │ ExperienceYears      │
                                 │ TenureYears          │
                                 └──────────┬───────────┘
                                            │ *
                                            │
                                            │ 1
                                  ┌─────────┴────────┐
                                  │     DimDate      │
                                  ├──────────────────┤
                                  │ DateKey PK       │
                                  │ FullDate         │
                                  │ CalendarYear     │
                                  │ MonthNumber      │
                                  │ MonthName        │
                                  │ YearMonth        │
                                  └──────────────────┘
```

---

## Relationship Metadata Table

| From Table (Dimension) | From Column | To Table (Fact) | To Column | Active | Cross-Filtering |
|:---|:---|:---|:---|:---:|:---:|
| `DimDepartment` | `DepartmentKey` | `FactEmployeeSalary` | `DepartmentKey` | Yes | Single |
| `DimEmployee` | `EmployeeKey` | `FactEmployeeSalary` | `EmployeeKey` | Yes | Single |
| `DimJob` | `JobKey` | `FactEmployeeSalary` | `JobKey` | Yes | Single |
| `DimDate` | `DateKey` | `FactEmployeeSalary` | `DateKey` | Yes | Single |
| `DimLocation` | `LocationKey` | `FactEmployeeSalary` | `LocationKey` | Yes | Single |
