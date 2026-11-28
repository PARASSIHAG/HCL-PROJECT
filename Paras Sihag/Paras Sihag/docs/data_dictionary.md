# Enterprise Data Dictionary
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  
**Target Schema:** Relational Staging & Dimensional Star Schema  

---

## 1. Relational Staging & Cleaned Master Table: `hr_salary_data_clean`

| Table | Column | Type | Nullable | Primary Key | Foreign Key | Description | Example Value | Validation Rule |
|:---|:---|:---|:---:|:---:|:---:|:---|:---|:---|
| `hr_salary_data_clean` | `EmployeeID` | VARCHAR(16) | No | Yes | No | Unique business identifier assigned to each employee upon onboarding. | `EMP-01042` | Must match regex `^EMP-\d{5}$` and be distinct. |
| `hr_salary_data_clean` | `FirstName` | VARCHAR(50) | No | No | No | Legal first name of the employee. | `Aarav` | Non-empty alphabetic string. |
| `hr_salary_data_clean` | `LastName` | VARCHAR(50) | No | No | No | Legal family surname of the employee. | `Sharma` | Non-empty alphabetic string. |
| `hr_salary_data_clean` | `Department` | VARCHAR(50) | No | No | Yes (`DimDepartment`) | Functional corporate department. | `Engineering` | Standardized title case; must exist in canonical department list. |
| `hr_salary_data_clean` | `JobTitle` | VARCHAR(80) | No | No | Yes (`DimJob`) | Official corporate job title or organizational role. | `Senior Software Engineer` | Non-empty string; mapped to job family. |
| `hr_salary_data_clean` | `HireDate` | DATE | No | No | Yes (`DimDate`) | Effective calendar start date of employment. | `2021-04-18` | Valid date $\le$ Audit Benchmark Date (`2025-12-31`). |
| `hr_salary_data_clean` | `Salary` | DECIMAL(12,2) | No | No | No | Base annual compensation in USD. | `128500.00` | $Salary > 0$; numeric float with 2 decimal places. Ties permitted. |
| `hr_salary_data_clean` | `ExperienceYears`| DECIMAL(4,1) | No | No | No | Total professional industry experience in years. | `7.5` | $ExperienceYears \ge 0.0$ and $\le 45.0$. |
| `hr_salary_data_clean` | `EducationLevel` | VARCHAR(30) | No | No | No | Highest completed academic qualification. | `Bachelor's` | Allowed: `High School`, `Bachelor's`, `Master's`, `PhD`. |
| `hr_salary_data_clean` | `Location` | VARCHAR(50) | No | No | Yes (`DimLocation`) | Work metropolitan office location. | `San Francisco` | Allowed major metropolitan hub. |
| `hr_salary_data_clean` | `PerformanceScore`| INTEGER | No | No | No | Annual performance evaluation score (1 to 5 scale). | `4` | Integer $\in \{1, 2, 3, 4, 5\}$. |
| `hr_salary_data_clean` | `EmploymentStatus`| VARCHAR(20) | No | No | No | Current organizational employment standing. | `Active` | Allowed: `Active`, `On Leave`, `Terminated`. |

---

## 2. Derived Feature Attributes (Engineered Features)

| Table | Column | Type | Derived From | Description | Example Value | Business Logic |
|:---|:---|:---|:---|:---|:---|:---|
| `hr_salary_data_clean` | `HireYear` | INTEGER | `HireDate` | Calendar year of employee hire. | `2021` | `EXTRACT(YEAR FROM HireDate)` |
| `hr_salary_data_clean` | `HireMonth` | INTEGER | `HireDate` | Calendar month number (1–12) of employee hire. | `4` | `EXTRACT(MONTH FROM HireDate)` |
| `hr_salary_data_clean` | `HireMonthName` | VARCHAR(12) | `HireDate` | Full month name of employee hire. | `April` | `TO_CHAR(HireDate, 'Month')` |
| `hr_salary_data_clean` | `HireYearMonth` | VARCHAR(7) | `HireDate` | ISO year-month string for temporal grouping. | `2021-04` | `TO_CHAR(HireDate, 'YYYY-MM')` |
| `hr_salary_data_clean` | `SalaryBand` | VARCHAR(20) | `Salary` | Categorical compensation tier. | `Senior` | Case classification based on corporate salary bands. |
| `hr_salary_data_clean` | `TenureYears` | DECIMAL(4,1) | `HireDate` | Total tenure completed up to audit benchmark date. | `4.7` | `ROUND((AuditDate - HireDate)/365.25, 1)` |
| `hr_salary_data_clean` | `DeptSalaryRank`| INTEGER | `Salary`, `Department` | Intra-departmental salary rank with gaps for ties (`RANK`). | `2` | `RANK() OVER (PARTITION BY Department ORDER BY Salary DESC)` |
| `hr_salary_data_clean` | `DeptSalaryDenseRank`| INTEGER | `Salary`, `Department` | Intra-departmental salary rank without gaps (`DENSE_RANK`).| `2` | `DENSE_RANK() OVER (PARTITION BY Department ORDER BY Salary DESC)` |
| `hr_salary_data_clean` | `OverallSalaryRank`| INTEGER | `Salary` | Enterprise-wide salary rank using `RANK()`. | `45` | `RANK() OVER (ORDER BY Salary DESC)` |
