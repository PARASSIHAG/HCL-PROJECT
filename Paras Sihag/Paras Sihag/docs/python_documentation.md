# Python Pipeline & Architecture Documentation
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  

---

## 1. Modular Package Architecture (`src/`)

The software codebase is structured into cohesive, single-responsibility modules:

```
src/
├── __init__.py               # Package initializer
├── config.py                 # Paths, constants, thresholds, audit dates
├── data_loader.py            # Raw data generation & edge-case injection
├── data_inspection.py        # Profiling, null audit, schema inspection
├── data_cleaning.py          # Anomaly quarantine & data standardization
├── data_validation.py        # Deterministic verification assertions
├── feature_engineering.py    # Temporal parsing, tenure, salary bands, ranks
├── eda.py                    # Univariate and multivariate statistical summaries
├── salary_analysis.py        # Departmental & job title wage computations
├── hiring_analysis.py        # Monthly & yearly recruitment velocity analysis
├── ranking_analysis.py       # Algorithmic ranking comparison (RANK vs DENSE_RANK)
├── kpi_calculation.py        # Centralized KPI calculation & JSON export
├── visualization.py          # Matplotlib/Seaborn charting pipeline
├── database_loader.py        # Relational Star Schema SQLite/Oracle runner
└── report_generator.py       # Automated PDF academic report compiler
```

---

## 2. Module Specifications and Workflows

### 2.1 `config.py`
- Defines project directory roots (`BASE_DIR`, `DATA_DIR`, `REPORTS_DIR`, `SQL_DIR`).
- Sets the audit anchor date: `AUDIT_BENCHMARK_DATE = '2025-12-31'`.
- Configures categorical salary band bounds and canonical department lists.

### 2.2 `data_loader.py`
- Uses deterministic seed (`seed=42`) to create 1,020 baseline records.
- Injects 14 documented test anomalies (5 duplicate IDs, 3 future hire dates, 2 null salaries, 1 null department, 2 non-positive salaries, 1 negative experience, plus mixed casing).
- Exports raw data to `data/raw/hr_salary_data_raw.csv`.

### 2.3 `data_cleaning.py`
- Implements deterministic quarantine rules.
- Isolates rejected records to `reports/rejected_records.csv`.
- Logs all operations to `reports/data_quality_log.csv`.
- Preserves salary ties while standardizing department names and trimming strings.
- Produces clean dataset at `data/clean/hr_salary_data_clean.csv`.

### 2.4 `feature_engineering.py`
- Decomposes `HireDate` into `HireYear`, `HireMonth`, `HireMonthName`, `HireQuarter`, `HireYearMonth`.
- Calculates company `TenureYears` relative to the audit benchmark date.
- Categorizes compensation into `SalaryBand` using corporate thresholds.
- Computes `DeptSalaryRank` (`RANK()`), `DeptSalaryDenseRank` (`DENSE_RANK()`), and `DeptSalaryRowNumber` (`ROW_NUMBER()`).
- Saves processed dataset to `data/processed/hr_salary_data_processed.csv`.
