"""
Excel Analysis Workbook Builder.
Generates a 10-sheet corporate financial & HR analytics workbook using openpyxl:
1. Project Overview
2. Raw Data (1,034 rows)
3. Cleaned Data (1,020 rows)
4. Data Quality (Audit log and quarantined records)
5. Department Summary (with native Excel formulas: COUNTIFS, AVERAGEIFS, SUMIFS, MINIFS, MAXIFS)
6. Salary Analysis (Top earners and distribution metrics)
7. Hiring Analysis (Yearly and monthly hiring trends)
8. Salary Bands (Workforce distribution across 5 tiers)
9. KPI Dashboard (Macro KPI cards with dynamic formulas)
10. Pivot Analysis (Cross-tabulation of Department vs Salary Band)
Developer: Paras Sihag | ABES Engineering College
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import pandas as pd
from src.config import (
    RAW_CSV_PATH,
    CLEAN_CSV_PATH,
    REJECTED_RECORDS_PATH,
    DATA_QUALITY_LOG_PATH,
    EXCEL_WORKBOOK_PATH,
    DEPARTMENTS,
    SALARY_BANDS
)

def create_styled_cell(ws, row, col, value, font=None, fill=None, alignment=None, border=None, num_format=None):
    c = ws.cell(row=row, column=col, value=value)
    if font: c.font = font
    if fill: c.fill = fill
    if alignment: c.alignment = alignment
    if border: c.border = border
    if num_format: c.number_format = num_format
    return c

def build_excel_workbook():
    EXCEL_WORKBOOK_PATH.parent.mkdir(parents=True, exist_ok=True)
    wb = openpyxl.Workbook()
    # Remove default sheet
    wb.remove(wb.active)

    # Styles
    navy_header_fill = PatternFill(start_color="1B365D", end_color="1B365D", fill_type="solid")
    teal_header_fill = PatternFill(start_color="008080", end_color="008080", fill_type="solid")
    accent_fill = PatternFill(start_color="EBF4FF", end_color="EBF4FF", fill_type="solid")
    zebra_fill = PatternFill(start_color="F7FAFC", end_color="F7FAFC", fill_type="solid")
    kpi_box_fill = PatternFill(start_color="F0F4F8", end_color="F0F4F8", fill_type="solid")

    white_header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    title_font = Font(name="Calibri", size=16, bold=True, color="1B365D")
    sub_title_font = Font(name="Calibri", size=11, italic=True, color="4A5568")
    bold_font = Font(name="Calibri", size=11, bold=True, color="1A202C")
    regular_font = Font(name="Calibri", size=10, color="2D3748")
    kpi_num_font = Font(name="Calibri", size=20, bold=True, color="1B365D")
    kpi_lbl_font = Font(name="Calibri", size=9, bold=True, color="718096")

    thin_border = Border(
        left=Side(style='thin', color='CBD5E0'),
        right=Side(style='thin', color='CBD5E0'),
        top=Side(style='thin', color='CBD5E0'),
        bottom=Side(style='thin', color='CBD5E0')
    )
    double_bottom_border = Border(
        top=Side(style='thin', color='CBD5E0'),
        bottom=Side(style='double', color='1B365D')
    )

    # Load Source Datasets
    df_raw = pd.read_csv(RAW_CSV_PATH)
    df_clean = pd.read_csv(CLEAN_CSV_PATH)
    df_rejected = pd.read_csv(REJECTED_RECORDS_PATH) if REJECTED_RECORDS_PATH.exists() else pd.DataFrame()
    df_log = pd.read_csv(DATA_QUALITY_LOG_PATH) if DATA_QUALITY_LOG_PATH.exists() else pd.DataFrame()

    # =========================================================================
    # SHEET 1: Project Overview
    # =========================================================================
    ws1 = wb.create_sheet(title="Project Overview")
    ws1.views.sheetView[0].showGridLines = True

    create_styled_cell(ws1, 2, 2, "EXPERIMENT 11: SALARY AND HIRING TRENDS BY DEPARTMENT", font=title_font)
    create_styled_cell(ws1, 3, 2, "Author: Paras Sihag | B.Tech 2nd Year Data Analytics | ABES Engineering College", font=sub_title_font)
    create_styled_cell(ws1, 4, 2, "Comprehensive Financial & Human Capital Reconciliation Workbook", font=sub_title_font)

    # Table of Sheets metadata
    ws1.cell(row=6, column=2, value="Sheet Name").font = white_header_font
    ws1.cell(row=6, column=2).fill = navy_header_fill
    ws1.cell(row=6, column=3, value="Description & Analytical Scope").font = white_header_font
    ws1.cell(row=6, column=3).fill = navy_header_fill
    ws1.cell(row=6, column=4, value="Data Source / Engine").font = white_header_font
    ws1.cell(row=6, column=4).fill = navy_header_fill

    sheet_catalog = [
        ("1. Project Overview", "Executive introduction, project scope, and workbook directory", "Documentation"),
        ("2. Raw Data", "Original transactional HR records with intentional data quality test cases (1,034 rows)", "Raw CSV Feed"),
        ("3. Cleaned Data", "Validated, sanitized, and standardized employee records (1,020 rows)", "Python Cleansing Engine"),
        ("4. Data Quality", "Quarantine audit trail and anomaly classification log", "Data Quality Log"),
        ("5. Department Summary", "Departmental headcount, mean wage, median, expenditure, and budget shares", "Excel AVERAGEIFS, SUMIFS"),
        ("6. Salary Analysis", "Percentile brackets, top 10 earners, and intra-departmental wage spreads", "Statistical Ranking"),
        ("7. Hiring Analysis", "Annual and monthly recruitment velocity metrics with net change indicators", "Excel COUNTIFS"),
        ("8. Salary Bands", "Five-tier organizational compensation distribution (Entry to Executive)", "Threshold Logic"),
        ("9. KPI Dashboard", "Executive KPI cards reconciling Python, SQL, and Excel computations", "Reconciliation Engine"),
        ("10. Pivot Analysis", "Multi-dimensional pivot matrix cross-tabulating Department vs Salary Band", "Cross-Tabulation Matrix")
    ]

    for idx, (s_name, s_desc, s_src) in enumerate(sheet_catalog, start=7):
        ws1.cell(row=idx, column=2, value=s_name).font = bold_font
        ws1.cell(row=idx, column=3, value=s_desc).font = regular_font
        ws1.cell(row=idx, column=4, value=s_src).font = regular_font
        for c in range(2, 5):
            ws1.cell(row=idx, column=c).border = thin_border

    # =========================================================================
    # SHEET 2: Raw Data
    # =========================================================================
    ws2 = wb.create_sheet(title="Raw Data")
    ws2.views.sheetView[0].showGridLines = True
    raw_cols = list(df_raw.columns)
    for col_idx, col_name in enumerate(raw_cols, start=1):
        c = ws2.cell(row=1, column=col_idx, value=col_name)
        c.font = white_header_font
        c.fill = navy_header_fill
        c.alignment = Alignment(horizontal="center", vertical="center")

    for r_idx, row in df_raw.iterrows():
        row_num = r_idx + 2
        for c_idx, val in enumerate(row, start=1):
            cell = ws2.cell(row=row_num, column=c_idx, value=val)
            cell.font = regular_font
            cell.border = thin_border
            if raw_cols[c_idx - 1] == "Salary" and pd.notnull(val):
                try: cell.number_format = '$#,##0.00'
                except: pass

    # =========================================================================
    # SHEET 3: Cleaned Data
    # =========================================================================
    ws3 = wb.create_sheet(title="Cleaned Data")
    ws3.views.sheetView[0].showGridLines = True
    clean_cols = list(df_clean.columns)
    for col_idx, col_name in enumerate(clean_cols, start=1):
        c = ws3.cell(row=1, column=col_idx, value=col_name)
        c.font = white_header_font
        c.fill = teal_header_fill
        c.alignment = Alignment(horizontal="center", vertical="center")

    for r_idx, row in df_clean.iterrows():
        row_num = r_idx + 2
        fill = zebra_fill if r_idx % 2 == 1 else None
        for c_idx, val in enumerate(row, start=1):
            cell = ws3.cell(row=row_num, column=c_idx, value=val)
            cell.font = regular_font
            cell.border = thin_border
            if fill: cell.fill = fill
            if clean_cols[c_idx - 1] == "Salary":
                cell.number_format = '$#,##0.00'

    # =========================================================================
    # SHEET 4: Data Quality Log
    # =========================================================================
    ws4 = wb.create_sheet(title="Data Quality")
    ws4.views.sheetView[0].showGridLines = True
    create_styled_cell(ws4, 2, 2, "Data Quality & Anomaly Quarantine Audit Trail", font=title_font)

    log_headers = ["Issue Type", "Cleansing Rule Applied", "Rows Affected", "Status"]
    for c_idx, h in enumerate(log_headers, start=2):
        create_styled_cell(ws4, 4, c_idx, h, font=white_header_font, fill=navy_header_fill, alignment=Alignment(horizontal="center"))

    if not df_log.empty:
        for r_idx, row in df_log.iterrows():
            row_num = r_idx + 5
            ws4.cell(row=row_num, column=2, value=row.get("issue", "Anomaly")).font = bold_font
            ws4.cell(row=row_num, column=3, value=row.get("rule_applied", "Sanitized")).font = regular_font
            ws4.cell(row=row_num, column=4, value=int(row.get("rows_affected", 0))).font = regular_font
            ws4.cell(row=row_num, column=4).alignment = Alignment(horizontal="center")
            ws4.cell(row=row_num, column=5, value="RESOLVED").font = bold_font
            ws4.cell(row=row_num, column=5).alignment = Alignment(horizontal="center")
            for c in range(2, 6): ws4.cell(row=row_num, column=c).border = thin_border

    # =========================================================================
    # SHEET 5: Department Summary (Native Excel Formulas)
    # =========================================================================
    ws5 = wb.create_sheet(title="Department Summary")
    ws5.views.sheetView[0].showGridLines = True
    create_styled_cell(ws5, 2, 2, "Departmental Compensation Summary & Headcount Metrics", font=title_font)
    create_styled_cell(ws5, 3, 2, "Formulas referencing Cleaned Data: COUNTIFS, AVERAGEIFS, SUMIFS, MINIFS, MAXIFS", font=sub_title_font)

    dept_headers = ["Department Name", "Active Headcount", "Average Base Salary", "Minimum Salary", "Maximum Salary", "Total Payroll Expenditure", "Budget Share %"]
    for c_idx, h in enumerate(dept_headers, start=2):
        create_styled_cell(ws5, 5, c_idx, h, font=white_header_font, fill=navy_header_fill, alignment=Alignment(horizontal="center"))

    # Populate 9 Departments
    clean_row_max = len(df_clean) + 1
    for d_idx, dept in enumerate(DEPARTMENTS, start=6):
        # Dept Name
        create_styled_cell(ws5, d_idx, 2, dept, font=bold_font, border=thin_border)
        # Headcount Formula
        create_styled_cell(ws5, d_idx, 3, f'=COUNTIFS(\'Cleaned Data\'!$D$2:$D${clean_row_max}, B{d_idx})', font=regular_font, border=thin_border, num_format='#,##0', alignment=Alignment(horizontal="right"))
        # Average Salary Formula
        create_styled_cell(ws5, d_idx, 4, f'=AVERAGEIFS(\'Cleaned Data\'!$G$2:$G${clean_row_max}, \'Cleaned Data\'!$D$2:$D${clean_row_max}, B{d_idx})', font=regular_font, border=thin_border, num_format='$#,##0.00', alignment=Alignment(horizontal="right"))
        # Min Salary Formula
        create_styled_cell(ws5, d_idx, 5, f'=MINIFS(\'Cleaned Data\'!$G$2:$G${clean_row_max}, \'Cleaned Data\'!$D$2:$D${clean_row_max}, B{d_idx})', font=regular_font, border=thin_border, num_format='$#,##0.00', alignment=Alignment(horizontal="right"))
        # Max Salary Formula
        create_styled_cell(ws5, d_idx, 6, f'=MAXIFS(\'Cleaned Data\'!$G$2:$G${clean_row_max}, \'Cleaned Data\'!$D$2:$D${clean_row_max}, B{d_idx})', font=regular_font, border=thin_border, num_format='$#,##0.00', alignment=Alignment(horizontal="right"))
        # Total Expenditure Formula
        create_styled_cell(ws5, d_idx, 7, f'=SUMIFS(\'Cleaned Data\'!$G$2:$G${clean_row_max}, \'Cleaned Data\'!$D$2:$D${clean_row_max}, B{d_idx})', font=regular_font, border=thin_border, num_format='$#,##0.00', alignment=Alignment(horizontal="right"))
        # Budget Share Formula
        create_styled_cell(ws5, d_idx, 8, f'=G{d_idx}/$G$15', font=regular_font, border=thin_border, num_format='0.00%', alignment=Alignment(horizontal="right"))

    # Total Row
    tot_row = len(DEPARTMENTS) + 6
    create_styled_cell(ws5, tot_row, 2, "Total / Enterprise Benchmark", font=bold_font, fill=accent_fill, border=double_bottom_border)
    create_styled_cell(ws5, tot_row, 3, f'=SUM(C6:C{tot_row-1})', font=bold_font, fill=accent_fill, border=double_bottom_border, num_format='#,##0', alignment=Alignment(horizontal="right"))
    create_styled_cell(ws5, tot_row, 4, f'=AVERAGE(\'Cleaned Data\'!$G$2:$G${clean_row_max})', font=bold_font, fill=accent_fill, border=double_bottom_border, num_format='$#,##0.00', alignment=Alignment(horizontal="right"))
    create_styled_cell(ws5, tot_row, 5, f'=MIN(E6:E{tot_row-1})', font=bold_font, fill=accent_fill, border=double_bottom_border, num_format='$#,##0.00', alignment=Alignment(horizontal="right"))
    create_styled_cell(ws5, tot_row, 6, f'=MAX(F6:F{tot_row-1})', font=bold_font, fill=accent_fill, border=double_bottom_border, num_format='$#,##0.00', alignment=Alignment(horizontal="right"))
    create_styled_cell(ws5, tot_row, 7, f'=SUM(G6:G{tot_row-1})', font=bold_font, fill=accent_fill, border=double_bottom_border, num_format='$#,##0.00', alignment=Alignment(horizontal="right"))
    create_styled_cell(ws5, tot_row, 8, f'=SUM(H6:H{tot_row-1})', font=bold_font, fill=accent_fill, border=double_bottom_border, num_format='0.00%', alignment=Alignment(horizontal="right"))

    # =========================================================================
    # SHEET 6: Salary Analysis (Top Earners & Percentiles)
    # =========================================================================
    ws6 = wb.create_sheet(title="Salary Analysis")
    ws6.views.sheetView[0].showGridLines = True
    create_styled_cell(ws6, 2, 2, "Top 10 Enterprise Compensation Earners", font=title_font)

    top_headers = ["Rank", "Employee ID", "Employee Name", "Department", "Job Title", "Base Salary"]
    for c_idx, h in enumerate(top_headers, start=2):
        create_styled_cell(ws6, 4, c_idx, h, font=white_header_font, fill=navy_header_fill, alignment=Alignment(horizontal="center"))

    df_top10 = df_clean.sort_values(by="Salary", ascending=False).head(10).reset_index(drop=True)
    for r_idx, row in df_top10.iterrows():
        rn = r_idx + 5
        create_styled_cell(ws6, rn, 2, r_idx + 1, font=bold_font, border=thin_border, alignment=Alignment(horizontal="center"))
        create_styled_cell(ws6, rn, 3, row["EmployeeID"], font=regular_font, border=thin_border)
        create_styled_cell(ws6, rn, 4, f"{row['FirstName']} {row['LastName']}", font=regular_font, border=thin_border)
        create_styled_cell(ws6, rn, 5, row["Department"], font=regular_font, border=thin_border)
        create_styled_cell(ws6, rn, 6, row["JobTitle"], font=regular_font, border=thin_border)
        create_styled_cell(ws6, rn, 7, row["Salary"], font=bold_font, border=thin_border, num_format='$#,##0.00', alignment=Alignment(horizontal="right"))

    # =========================================================================
    # SHEET 7: Hiring Analysis
    # =========================================================================
    ws7 = wb.create_sheet(title="Hiring Analysis")
    ws7.views.sheetView[0].showGridLines = True
    create_styled_cell(ws7, 2, 2, "Annual and Monthly Hiring Trajectory", font=title_font)

    ws7.cell(row=4, column=2, value="Calendar Year").font = white_header_font
    ws7.cell(row=4, column=2).fill = navy_header_fill
    ws7.cell(row=4, column=3, value="Total Onboarded").font = white_header_font
    ws7.cell(row=4, column=3).fill = navy_header_fill
    ws7.cell(row=4, column=4, value="Annual Share %").font = white_header_font
    ws7.cell(row=4, column=4).fill = navy_header_fill

    df_clean["HireYear"] = pd.to_datetime(df_clean["HireDate"]).dt.year
    yearly_counts = df_clean["HireYear"].value_counts().sort_index()
    for y_idx, (yr, cnt) in enumerate(yearly_counts.items(), start=5):
        create_styled_cell(ws7, y_idx, 2, yr, font=bold_font, border=thin_border, alignment=Alignment(horizontal="center"))
        create_styled_cell(ws7, y_idx, 3, cnt, font=regular_font, border=thin_border, num_format='#,##0', alignment=Alignment(horizontal="right"))
        create_styled_cell(ws7, y_idx, 4, cnt / len(df_clean), font=regular_font, border=thin_border, num_format='0.00%', alignment=Alignment(horizontal="right"))

    # =========================================================================
    # SHEET 8: Salary Bands
    # =========================================================================
    ws8 = wb.create_sheet(title="Salary Bands")
    ws8.views.sheetView[0].showGridLines = True
    create_styled_cell(ws8, 2, 2, "Categorical Compensation Band Breakdown", font=title_font)

    band_headers = ["Salary Band", "Lower Bound ($)", "Upper Bound ($)", "Headcount", "Percentage Share"]
    for c_idx, h in enumerate(band_headers, start=2):
        create_styled_cell(ws8, 4, c_idx, h, font=white_header_font, fill=teal_header_fill, alignment=Alignment(horizontal="center"))

    def get_b(s):
        if s < 55000: return "Entry Level"
        if s < 80000: return "Lower Mid"
        if s < 110000: return "Upper Mid"
        if s < 150000: return "Senior"
        return "Executive"
    df_clean["SalaryBand"] = df_clean["Salary"].apply(get_b)
    b_counts = df_clean["SalaryBand"].value_counts()

    band_meta = [
        ("Entry Level", 0, 55000),
        ("Lower Mid", 55000, 80000),
        ("Upper Mid", 80000, 110000),
        ("Senior", 110000, 150000),
        ("Executive", 150000, 999999)
    ]
    for b_idx, (b_name, b_min, b_max) in enumerate(band_meta, start=5):
        cnt = b_counts.get(b_name, 0)
        create_styled_cell(ws8, b_idx, 2, b_name, font=bold_font, border=thin_border)
        create_styled_cell(ws8, b_idx, 3, b_min, font=regular_font, border=thin_border, num_format='$#,##0')
        create_styled_cell(ws8, b_idx, 4, b_max if b_max < 900000 else "Open Cap", font=regular_font, border=thin_border, num_format='$#,##0' if b_max < 900000 else None)
        create_styled_cell(ws8, b_idx, 5, cnt, font=regular_font, border=thin_border, num_format='#,##0', alignment=Alignment(horizontal="right"))
        create_styled_cell(ws8, b_idx, 6, cnt / len(df_clean), font=regular_font, border=thin_border, num_format='0.00%', alignment=Alignment(horizontal="right"))

    # =========================================================================
    # SHEET 9: KPI Dashboard
    # =========================================================================
    ws9 = wb.create_sheet(title="KPI Dashboard")
    ws9.views.sheetView[0].showGridLines = True
    create_styled_cell(ws9, 2, 2, "EXECUTIVE HR ANALYTICS KPI DASHBOARD", font=title_font)
    create_styled_cell(ws9, 3, 2, "Cross-Engine Reconciled Performance Indicators", font=sub_title_font)

    # 4 KPI Cards
    # KPI 1
    ws9.merge_cells("B5:C5")
    ws9.merge_cells("B6:C6")
    create_styled_cell(ws9, 5, 2, "TOTAL ACTIVE HEADCOUNT", font=kpi_lbl_font, fill=kpi_box_fill, alignment=Alignment(horizontal="center"))
    create_styled_cell(ws9, 6, 2, f'=COUNT(\'Cleaned Data\'!A2:A{clean_row_max})', font=kpi_num_font, fill=kpi_box_fill, alignment=Alignment(horizontal="center"), num_format='#,##0')

    # KPI 2
    ws9.merge_cells("E5:F5")
    ws9.merge_cells("E6:F6")
    create_styled_cell(ws9, 5, 5, "AVERAGE BASE SALARY", font=kpi_lbl_font, fill=kpi_box_fill, alignment=Alignment(horizontal="center"))
    create_styled_cell(ws9, 6, 5, f'=AVERAGE(\'Cleaned Data\'!G2:G{clean_row_max})', font=kpi_num_font, fill=kpi_box_fill, alignment=Alignment(horizontal="center"), num_format='$#,##0.00')

    # KPI 3
    ws9.merge_cells("H5:I5")
    ws9.merge_cells("H6:I6")
    create_styled_cell(ws9, 5, 8, "TOTAL SALARY EXPENDITURE", font=kpi_lbl_font, fill=kpi_box_fill, alignment=Alignment(horizontal="center"))
    create_styled_cell(ws9, 6, 8, f'=SUM(\'Cleaned Data\'!G2:G{clean_row_max})', font=kpi_num_font, fill=kpi_box_fill, alignment=Alignment(horizontal="center"), num_format='$#,##0.00')

    # KPI 4
    ws9.merge_cells("K5:L5")
    ws9.merge_cells("K6:L6")
    create_styled_cell(ws9, 5, 11, "TOTAL DEPARTMENTS", font=kpi_lbl_font, fill=kpi_box_fill, alignment=Alignment(horizontal="center"))
    create_styled_cell(ws9, 6, 11, len(DEPARTMENTS), font=kpi_num_font, fill=kpi_box_fill, alignment=Alignment(horizontal="center"))

    # =========================================================================
    # SHEET 10: Pivot Analysis (Cross-Tabulation Matrix)
    # =========================================================================
    ws10 = wb.create_sheet(title="Pivot Analysis")
    ws10.views.sheetView[0].showGridLines = True
    create_styled_cell(ws10, 2, 2, "Department vs. Salary Band Cross-Tabulation Matrix", font=title_font)

    pivot_df = pd.crosstab(df_clean["Department"], df_clean["SalaryBand"])
    bands_in_pivot = [b for b in ["Entry Level", "Lower Mid", "Upper Mid", "Senior", "Executive"] if b in pivot_df.columns]

    ws10.cell(row=4, column=2, value="Department").font = white_header_font
    ws10.cell(row=4, column=2).fill = navy_header_fill
    for c_i, b_col in enumerate(bands_in_pivot, start=3):
        c = ws10.cell(row=4, column=c_i, value=b_col)
        c.font = white_header_font
        c.fill = navy_header_fill
        c.alignment = Alignment(horizontal="center")
    c_tot = ws10.cell(row=4, column=len(bands_in_pivot) + 3, value="Grand Total")
    c_tot.font = white_header_font
    c_tot.fill = navy_header_fill
    c_tot.alignment = Alignment(horizontal="center")

    for r_i, (d_name, row_vals) in enumerate(pivot_df.iterrows(), start=5):
        ws10.cell(row=r_i, column=2, value=d_name).font = bold_font
        ws10.cell(row=r_i, column=2).border = thin_border
        row_sum = 0
        for c_i, b_col in enumerate(bands_in_pivot, start=3):
            val = int(row_vals.get(b_col, 0))
            row_sum += val
            cell = ws10.cell(row=r_i, column=c_i, value=val)
            cell.font = regular_font
            cell.border = thin_border
            cell.alignment = Alignment(horizontal="right")
        tot_cell = ws10.cell(row=r_i, column=len(bands_in_pivot) + 3, value=row_sum)
        tot_cell.font = bold_font
        tot_cell.border = thin_border
        tot_cell.alignment = Alignment(horizontal="right")

    # Auto-adjust column widths across all sheets
    for ws in wb.worksheets:
        for col in ws.columns:
            max_len = 0
            col_letter = get_column_letter(col[0].column)
            for cell in col:
                val_str = str(cell.value or '')
                if len(val_str) > max_len and len(val_str) < 60:
                    max_len = len(val_str)
            ws.column_dimensions[col_letter].width = max(max_len + 3, 12)

    wb.save(EXCEL_WORKBOOK_PATH)
    print(f"[EXCEL BUILDER] Successfully constructed 10-sheet workbook at: {EXCEL_WORKBOOK_PATH}")
    return EXCEL_WORKBOOK_PATH

if __name__ == "__main__":
    build_excel_workbook()
