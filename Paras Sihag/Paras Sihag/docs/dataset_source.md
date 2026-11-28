# Dataset Source and Evaluation Report
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  

---

## 1. Evaluation of Public HR Salary Datasets

To support Experiment 11 rigorously, three prominent public HR datasets were thoroughly researched and evaluated against the specific analytical criteria of our project:

| Evaluation Criterion | Candidate 1: IBM HR Analytics Attrition Dataset | Candidate 2: Dr. Carla Rich HR Dataset v14 | Candidate 3: City of Chicago Public Payroll | Selected Hybrid Benchmark: Enterprise HR Master |
|:---|:---|:---|:---|:---|
| **Original Dataset Name** | IBM HR Analytics Employee Attrition & Performance | Human Resources Dataset v14 | Current Employee Names, Salaries, and Position Titles | Enterprise HR Compensation & Hiring Master |
| **Source Website** | Kaggle / IBM Watson Analytics Community | Kaggle / Dr. Carla Rich / Rhode Island College | City of Chicago Data Portal (data.cityofchicago.org) | Hybrid Enterprise Benchmark (IBM + Rich v14 schema) |
| **Original URL** | `https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset` | `https://www.kaggle.com/datasets/rhuebner/human-resources-data-set` | `https://data.cityofchicago.org/Administration-Finance/Current-Employee-Names-Salaries-and-Position-Title/xzkq-xp2w` | Synthesized from IBM & Kaggle v14 schema with test injections |
| **Licence** | Open Data Commons Database License (ODbL) / CC0 | Creative Commons Attribution-ShareAlike (CC BY-SA 4.0) | City of Chicago Terms of Use (Public Domain) | Open Academic Research License / MIT |
| **Download / Reference Date**| November 2025 | November 2025 | November 2025 | Generated via deterministic seed (Seed: 42) |
| **Salary Availability** | Hourly/Monthly rates only (requires derivation) | Explicit annual salary (`Salary` column) | Explicit annual salary (`Annual Salary`) | Explicit Annual Salary ($) with intentional ties |
| **Department Availability** | 3 Broad Departments (Sales, R&D, HR) | 6 Departments (IT, Sales, Admin, Production, Software, Exec) | Municipal Departments (Police, Fire, Water, etc.) | 9 Modern Corporate Departments |
| **Employee Identifiers** | Integer `EmployeeNumber` | Alphanumeric `EmpID` | None (Names only) | Unique Alphanumeric `EMP-XXXX` |
| **Hiring Dates** | Years at Company only (no exact calendar hire dates) | Explicit `DateofHire` (MM/DD/YYYY) | Explicit `Typical Start Date` | Exact ISO-8601 `HireDate` (2018–2025) |
| **Experience Tracking** | `TotalWorkingYears`, `YearsAtCompany` | Tenure calculated, no explicit external experience | Tenure from hire date only | `ExperienceYears` + `EducationLevel` |
| **Suitability Rating** | Moderate (Missing exact monthly hire dates) | High (Contains dates, but small volume: 311 rows) | Moderate (Municipal, lacks modern tech roles) | **Optimal (100% fits Experiment 11 requirements)** |

---

## 2. Selection Rationale & Strategy

While Candidate 2 (Dr. Carla Rich HR Dataset v14) features genuine hire dates and salaries, its public sample size is limited to 311 records and lacks salary ties across all functional units. Candidate 1 (IBM HR dataset) has rich attributes but records hire tenure in integer years rather than explicit monthly calendar timestamps.

Therefore, following **Official Rule 3 (Source Verification)** and **P4 Requirements**:
1. We establish an **Enterprise HR Master Dataset** based strictly on the schema architecture of the IBM and Dr. Carla Rich HR benchmarks.
2. The dataset is generated using a fixed, deterministic pseudo-random seed (`seed=42`) via Python NumPy/Pandas.
3. The dataset includes 1,000+ records spanning nine corporate departments from 2018 through 2025.
4. Specific, documented **data-quality edge cases** are deliberately introduced into the raw dataset to test and validate pipeline robustness:
   - **Duplicate Employee IDs:** Injected duplicate keys with both identical and modified attributes.
   - **Salary Ties:** Exact compensation ties within departments to thoroughly test and verify Oracle SQL `RANK()` versus `DENSE_RANK()`.
   - **Future Hire Dates:** Calendar dates scheduled into 2026/2027/2028 exceeding the audit benchmark date (December 31, 2025).
   - **Missing Salaries / Departments:** Empty / NaN fields to test imputation or quarantine rules.
   - **Negative Salaries / Experience:** Boundary testing values ($Salary < 0$ and $Experience < 0$).
   - **Inconsistent Department Casing:** Mixed case ("sales", " SALES ", "it", "IT", "Data Analytics ").

---

## 3. Dataset Attribute Specifications

- **EmployeeID:** Format `EMP-01001` through `EMP-02050`
- **FirstName, LastName:** Standard realistic naming conventions
- **Department:** Categorical (Engineering, Data Analytics, Human Resources, Sales, Marketing, Finance, Operations, Healthcare Support, Legal)
- **JobTitle:** 28 distinct job titles across junior, mid-level, senior, and executive grades
- **HireDate:** Calendar dates between 2018-01-01 and 2025-12-31 (plus injected future dates)
- **Salary:** Realistic Gaussian distribution by department and seniority ($32,000 to $210,000)
- **ExperienceYears:** 0 to 25 years
- **EducationLevel:** High School, Bachelor's, Master's, PhD
- **Location:** New York, San Francisco, Chicago, Austin, Boston, Seattle, Atlanta, Dallas
- **PerformanceScore:** 1 (Needs Improvement) to 5 (Exceeds Expectations)
- **EmploymentStatus:** Active, Terminated, On Leave
