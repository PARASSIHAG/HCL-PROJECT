"""
Configuration constants and paths for Experiment 11 HR Analytics.
Developer: Paras Sihag
Institution: ABES Engineering College
"""

import os
from pathlib import Path

# Base project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
CLEAN_DATA_DIR = DATA_DIR / "clean"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EXTERNAL_DATA_DIR = DATA_DIR / "external"
SAMPLE_DATA_DIR = DATA_DIR / "sample"

REPORTS_DIR = BASE_DIR / "reports"
CHARTS_DIR = REPORTS_DIR / "charts"
SQL_RESULTS_DIR = REPORTS_DIR / "sql_results"

SQL_DIR = BASE_DIR / "sql"
ORACLE_SQL_DIR = SQL_DIR / "oracle"
SQLITE_SQL_DIR = SQL_DIR / "sqlite_fallback"

EXCEL_DIR = BASE_DIR / "excel"
POWERBI_DIR = BASE_DIR / "powerbi"
DOCS_DIR = BASE_DIR / "docs"
APP_DIR = BASE_DIR / "app"
TESTS_DIR = BASE_DIR / "tests"

# File paths
RAW_CSV_PATH = RAW_DATA_DIR / "hr_salary_data_raw.csv"
CLEAN_CSV_PATH = CLEAN_DATA_DIR / "hr_salary_data_clean.csv"
SAMPLE_CSV_PATH = SAMPLE_DATA_DIR / "hr_salary_data_sample.csv"
REJECTED_RECORDS_PATH = REPORTS_DIR / "rejected_records.csv"
DATA_QUALITY_LOG_PATH = REPORTS_DIR / "data_quality_log.csv"
KPIS_JSON_PATH = REPORTS_DIR / "kpis.json"
TEST_RESULTS_PATH = REPORTS_DIR / "test_results.csv"
RECONCILIATION_REPORT_PATH = REPORTS_DIR / "reconciliation_report.csv"
SQLITE_DB_PATH = SQLITE_SQL_DIR / "hr_analytics.db"
EXCEL_WORKBOOK_PATH = EXCEL_DIR / "analysis_workbook.xlsx"
FINAL_REPORT_PDF_PATH = REPORTS_DIR / "Salary_and_Hiring_Trends_Final_Report.pdf"

# Audit benchmark anchor date
AUDIT_BENCHMARK_DATE = "2025-12-31"

# Random seed for reproducible generation
RANDOM_SEED = 42

# Standard Salary Bands
SALARY_BANDS = [
    {"band": "Entry Level", "min": 0, "max": 55000},
    {"band": "Lower Mid", "min": 55000, "max": 80000},
    {"band": "Upper Mid", "min": 80000, "max": 110000},
    {"band": "Senior", "min": 110000, "max": 150000},
    {"band": "Executive", "min": 150000, "max": 9999999},
]

# Canonical Department Names
DEPARTMENTS = [
    "Data Analytics",
    "Engineering",
    "Finance",
    "Healthcare Support",
    "Human Resources",
    "Legal",
    "Marketing",
    "Operations",
    "Sales"
]
