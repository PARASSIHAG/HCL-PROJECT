# Oracle SQL & Database Architecture Documentation
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  
**Target Engines:** Oracle Database 19c/21c & SQLite 3.25+ Fallback  

---

## 1. Schema Architecture Overview

The database implementation utilizes a dual architecture:
1. **Relational Staging (`STG_HR_EMPLOYEES`):** Receives cleaned CSV transactional feeds without complex key relationships.
2. **Kimball Star Schema:** Formed by the central fact table `FACT_EMPLOYEE_SALARY` and five conformed dimension tables:
   - `DIM_DEPARTMENT`: Functional business unit taxonomy.
   - `DIM_JOB`: Job roles, families, and compensation band mapping.
   - `DIM_LOCATION`: Corporate metropolitan locations.
   - `DIM_EMPLOYEE`: Employee demographic attributes and employment status.
   - `DIM_DATE`: Calendar time dimension enabling chronological month-over-month analysis.

---

## 2. Window Functions & Mathematical Distinction

A primary academic requirement of Experiment 11 is comparing **`RANK()`**, **`DENSE_RANK()`**, and **`ROW_NUMBER()`** when evaluated over departmental partitions with tied compensation figures.

### 2.1 Theoretical Formulations
- **`ROW_NUMBER() OVER (PARTITION BY Department ORDER BY Salary DESC)`**:  
  Assigns a strictly sequential integer ($1, 2, 3, \dots, N$) to each row within the partition. Even if two employees have identical salaries, each receives a unique number based on internal tie-breaking.
- **`RANK() OVER (PARTITION BY Department ORDER BY Salary DESC)`**:  
  Assigns identical rank values to rows with identical salaries. However, for subsequent rows, it **skips** ranks corresponding to the count of tied records.  
  *Example:* If 31 employees share the top salary ($240,000.00), all 31 receive Rank 1. The next employee receives **Rank 32**. Ranks 2 through 31 are skipped.
- **`DENSE_RANK() OVER (PARTITION BY Department ORDER BY Salary DESC)`**:  
  Assigns identical rank values to tied salaries **without skipping** any subsequent ranks.  
  *Example:* The 31 tied employees receive Rank 1. The next employee receives **Rank 2**.

### 2.2 Empirical Demonstration from Dataset (`query_16.csv`)

| Employee ID | Department | Base Salary ($) | RANK() | DENSE_RANK() | ROW_NUMBER() | Analytical Comparison |
|:---|:---|:---:|:---:|:---:|:---:|:---|
| `EMP-01020` | Engineering | 240,000.00 | **1** | **1** | 1 | Identical (Tied Top Salary) |
| `EMP-01103` | Engineering | 240,000.00 | **1** | **1** | 2 | Identical (Tied Top Salary) |
| $\dots$ | Engineering | 240,000.00 | **1** | **1** | $\dots$ | (31 Total Employees at $240,000.00) |
| `EMP-01991` | Engineering | 240,000.00 | **1** | **1** | 31 | Identical (Tied Top Salary) |
| `EMP-01126` | Engineering | 236,860.96 | **32** | **2** | 32 | **RANK Divergence: Skipped 30 Ranks!** |
| `EMP-01547` | Engineering | 235,424.12 | **33** | **3** | 33 | DENSE_RANK remains contiguous |

---

## 3. Catalog of 17 Analytical Business Queries

1. **`query_01_avg_salary_dept`:** Computes headcount and mean salary per department descending.
2. **`query_02_min_salary_dept`:** Identifies minimum compensation boundary per department.
3. **`query_03_max_salary_dept`:** Identifies ceiling executive compensation per department.
4. **`query_04_employee_count_dept`:** Calculates departmental headcount and workforce percentage share.
5. **`query_05_total_salary_dept`:** Computes cumulative departmental payroll expenditure liability.
6. **`query_06_salary_rank`:** Evaluates intra-departmental salary hierarchies using `RANK()`.
7. **`query_07_salary_dense_rank`:** Evaluates intra-departmental salary hierarchies using `DENSE_RANK()`.
8. **`query_08_highest_paid_per_dept`:** Extracts the top compensation earner(s) in each department using `DENSE_RANK() = 1`.
9. **`query_09_top10_highest_paid`:** Extracts the global top 10 earners across the enterprise.
10. **`query_10_monthly_hiring_trend`:** Tracks onboarding volume across all 96 chronological months (2018–2025).
11. **`query_11_yearly_hiring_trend`:** Evaluates annual headcount additions and historical growth.
12. **`query_12_mom_hiring_lag`:** Calculates Month-over-Month (MoM) hiring change and percentage growth using `LAG()`.
13. **`query_13_salary_bands`:** Segments employees into 5 categorical bands using SQL `CASE`.
14. **`query_14_avg_salary_job_title`:** Benchmarks compensation across all 47 individual job titles.
15. **`query_15_experience_comparison`:** Assesses salary return across five progressive experience brackets.
16. **`query_16_rank_vs_dense_rank_ties`:** Directly tests and proves rank divergence caused by salary ties.
17. **`query_17_department_ranking`:** Simultaneously ranks departments by average salary and total expenditure.
