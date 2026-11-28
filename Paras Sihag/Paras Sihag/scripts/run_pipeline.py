"""
Master Execution Pipeline for Experiment 11.
Executes end-to-end data analytics workflow:
1. Data generation & inspection
2. Cleaning & feature engineering
3. Database loading & SQL query execution
4. KPI calculation & visualization
5. Test suite execution
6. Report generation
Developer: Paras Sihag | ABES Engineering College
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.data_loader import generate_raw_hr_dataset
from src.data_cleaning import clean_hr_dataset
from src.feature_engineering import engineer_features
from src.database_loader import build_database_and_execute_queries
from src.kpi_calculation import compute_all_kpis
from src.visualization import generate_all_charts
from tests.test_pipeline import run_all_tests
from src.report_generator import build_pdf_report
from scripts.build_excel_workbook import build_excel_workbook

def run_pipeline():
    print("=" * 70)
    print("STARTING END-TO-END HR ANALYTICS MASTER PIPELINE")
    print("Project: Salary and Hiring Trends by Department (Experiment 11)")
    print("Author:  Paras Sihag | ABES Engineering College")
    print("=" * 70)

    # 1. Ingestion / Data Loading
    print("\n[PHASE 1/7] Ingesting and Generating Raw Dataset...")
    generate_raw_hr_dataset()

    # 2. Cleaning & Quarantine
    print("\n[PHASE 2/7] Executing Data Cleaning and Anomaly Isolation...")
    clean_hr_dataset()

    # 3. Feature Engineering
    print("\n[PHASE 3/7] Generating Temporal Features and Salary Bands...")
    engineer_features()

    # 4. Database Loading & SQL Window Analytics
    print("\n[PHASE 4/7] Loading Relational Star Schema & Running SQL Queries...")
    build_database_and_execute_queries()

    # 5. KPIs & Visualizations
    print("\n[PHASE 5/7] Computing KPIs & Rendering 12 Analytical Charts...")
    compute_all_kpis()
    generate_all_charts()

    # 6. Excel Workbook Construction
    print("\n[PHASE 6/7] Building 10-Sheet Financial Excel Workbook...")
    build_excel_workbook()

    # 7. Quality Assurance & PDF Compilation
    print("\n[PHASE 7/7] Executing Test Suite & Compiling Academic Report...")
    test_success = run_all_tests()
    build_pdf_report()

    print("\n" + "=" * 70)
    if test_success:
        print("MASTER PIPELINE COMPLETED SUCCESSFULLY (100% TESTS PASSED)")
    else:
        print("MASTER PIPELINE COMPLETED WITH TEST WARNINGS")
    print("=" * 70)
    return test_success

if __name__ == "__main__":
    success = run_pipeline()
    sys.exit(0 if success else 1)
