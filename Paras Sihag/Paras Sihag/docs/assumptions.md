# Project Assumptions and Constraints
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  

---

## 1. Domain and Business Assumptions

1. **Currency Consistency:** All compensation figures (Annual Base Salary) are denominated in standard United States Dollars (USD, $) or uniform domestic currency units. No currency conversion adjustments are required.
2. **Employment Basis:** The primary dataset reflects Full-Time Equivalent (FTE) permanent and contractual staff. Salary values represent gross base annual compensation excluding discretionary performance bonuses, stock options, and overtime allowances unless explicitly noted.
3. **Audit Timestamp / Current Date Anchor:** For temporal validation (detecting future hire dates), the benchmark audit anchor date is defined as **December 31, 2025**. Any hire date recorded after this boundary represents future prospective scheduling and is flagged as an anomaly.
4. **Active Employee Roster:** The primary fact table models active payroll liabilities. Terminated or separated staff records, where present, are flagged with `EmploymentStatus = 'Terminated'` and analyzed in retention breakdowns.
5. **Departmental Taxonomy:** Corporate departments are modeled into nine primary functional business units:
   - Data Analytics
   - Engineering
   - Finance
   - Healthcare Support
   - Human Resources
   - Legal
   - Marketing
   - Operations
   - Sales
6. **Salary Banding Rule:**
   - **Entry Level:** $\$30,000 \le \text{Salary} < \$55,000$
   - **Lower Mid:** $\$55,000 \le \text{Salary} < \$80,000$
   - **Upper Mid:** $\$80,000 \le \text{Salary} < \$110,000$
   - **Senior:** $\$110,000 \le \text{Salary} < \$150,000$
   - **Executive:** $\text{Salary} \ge \$150,000$

---

## 2. Technical and Architectural Assumptions

1. **Database Fallback:** While Oracle SQL 19c/21c DDL and DML scripts represent the primary enterprise deliverable, an automatic SQLite 3 local engine is integrated to ensure full autonomous execution and verification in sandboxed runtime environments.
2. **Window Function Equivalence:** SQLite 3.25+ natively supports the SQL standard window functions `RANK()`, `DENSE_RANK()`, `ROW_NUMBER()`, and `LAG()`, enabling 100% functional equivalence with Oracle SQL analytical specifications.
3. **Data Quality Isolation:** Data cleansing operations strictly adhere to an audit trail protocol: no raw record is silently dropped; all rejected or transformed records are written to `reports/rejected_records.csv` and documented in `reports/data_quality_log.csv`.
4. **Tied Salary Integrity:** Real-world compensation tiers feature wage parity for identical roles. These ties are deliberately safeguarded to provide rigorous empirical validation of `RANK()` vs `DENSE_RANK()`.
