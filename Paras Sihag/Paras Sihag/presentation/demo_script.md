# Project Demonstration & Presentation Guide
**Experiment 11: Salary and Hiring Trends by Department**  
**Presenter:** Paras Sihag | **Institution:** ABES Engineering College  

---

## 1. Demonstration Sequence (5-Minute Workflow)

1. **Step 1: Pipeline Execution & Test Validation (Terminal)**
   - Run `python scripts/run_pipeline.py`.
   - Show clean execution logs: Ingestion $\to$ Cleansing $\to$ Feature Engineering $\to$ Database Loading $\to$ Chart Rendering $\to$ Test Suite (15/15 PASS).
2. **Step 2: Database & SQL Window Ranking Proof (SQLite / SQL Results)**
   - Open `reports/sql_results/query_16_rank_vs_dense_rank_ties.csv`.
   - Point out rows 0–30 tied at $240k (Rank 1), then row 31 jumping to Rank 32 in `RANK()` while `DENSE_RANK()` shows Rank 2.
3. **Step 3: Interactive Streamlit Dashboard (`streamlit run app/streamlit_app.py`)**
   - Demonstrate sidebar multi-filtering by Department, Salary Band, and Year.
   - Show dynamic recalculation of the 4 KPI cards and charts without page reload.
   - Demonstrate downloading filtered CSV data.
4. **Step 4: Excel Financial Workbook (`excel/analysis_workbook.xlsx`)**
   - Walk through the 10 sheets.
   - Show native formulas in `Department Summary` (`COUNTIFS`, `AVERAGEIFS`, `SUMIFS`).
   - Demonstrate that total payroll matches Python and SQL identically.
5. **Step 5: Power BI Executive Dashboard & Academic Report**
   - Present the 4-page Power BI layout specifications and DAX repository.
   - Open `reports/final_report.pdf` showing executive summary, charts, and audit sign-off.
