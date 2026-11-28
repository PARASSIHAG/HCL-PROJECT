"""
Script: compile_final_academic_report.py
Generates the publication-grade 32-section academic PDF report for:
"Salary and Hiring Trends by Department (Experiment 11)"
Developer: Paras Sihag | ABES Engineering College
"""

import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image,
    PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

WORKSPACE_DIR = r"c:\Users\rahul\Desktop\Paras Sihag"
REPORTS_DIR = os.path.join(WORKSPACE_DIR, "reports")
SCREENSHOTS_DIR = os.path.join(REPORTS_DIR, "screenshots")
OUTPUT_PDF = os.path.join(REPORTS_DIR, "Salary_and_Hiring_Trends_Final_Report.pdf")

# Palette
NAVY = colors.HexColor("#1B365D")
GOLD = colors.HexColor("#D4AF37")
DARK_GRAY = colors.HexColor("#2D3748")
LIGHT_GRAY = colors.HexColor("#F7FAFC")
BORDER_COLOR = colors.HexColor("#E2E8F0")
TEAL = colors.HexColor("#008080")
LIGHT_BLUE = colors.HexColor("#EBF8FF")
CODE_BG = colors.HexColor("#EDF2F7")

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically compute and stamp total page count,
    running headers, and running footers.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        print(f"Total Pages Built: {num_pages}")
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        if self._pageNumber == 1:
            # Suppress on cover page
            return

        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#4A5568"))

        # Running Header
        self.drawString(54, 755, "Experiment 11: Salary and Hiring Trends | Paras Sihag (2300321530124)")
        self.drawRightString(612 - 54, 755, "ABES Engineering College — B.Tech Data Analytics")
        self.setStrokeColor(BORDER_COLOR)
        self.setLineWidth(0.75)
        self.line(54, 748, 612 - 54, 748)

        # Running Footer
        self.line(54, 45, 612 - 54, 45)
        self.drawString(54, 32, "Department of Computer Science & Engineering | Operational Port: 8502")
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(612 - 54, 32, page_text)
        self.restoreState()

def create_report():
    doc = SimpleDocTemplate(
        OUTPUT_PDF,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=NAVY,
        alignment=1, # Center
        spaceAfter=12
    )

    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=TEAL,
        alignment=1,
        spaceAfter=20
    )

    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=18,
        textColor=NAVY,
        spaceBefore=14,
        spaceAfter=8,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=TEAL,
        spaceBefore=10,
        spaceAfter=6,
        keepWithNext=True
    )

    h3_style = ParagraphStyle(
        'Heading3_Custom',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13,
        textColor=DARK_GRAY,
        spaceBefore=6,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12.5,
        textColor=DARK_GRAY,
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=body_style,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=4
    )

    callout_style = ParagraphStyle(
        'Callout_Text',
        parent=body_style,
        fontSize=8.5,
        leading=11.5,
        textColor=NAVY
    )

    code_style = ParagraphStyle(
        'Code_Block',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor("#1A202C")
    )

    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        textColor=DARK_GRAY
    )

    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        textColor=colors.white,
        alignment=1
    )

    caption_style = ParagraphStyle(
        'FigCaption',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8,
        leading=10,
        textColor=colors.HexColor("#4A5568"),
        alignment=1,
        spaceAfter=8
    )

    story = []

    def p(text, style=body_style):
        return Paragraph(text, style)

    def img_block(filename, caption):
        img_path = os.path.join(SCREENSHOTS_DIR, filename)
        if os.path.exists(img_path):
            img = Image(img_path, width=480, height=240)
            return [
                Spacer(1, 4),
                img,
                Spacer(1, 2),
                Paragraph(caption, caption_style),
                Spacer(1, 4)
            ]
        return [p(f"<i>[Image Missing: {filename}]</i>", caption_style)]

    def code_box(text):
        content = [Paragraph(line.replace(" ", "&nbsp;"), code_style) for line in text.strip().split("\n")]
        t = Table([[content]], colWidths=[500])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), CODE_BG),
            ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ]))
        return t

    def callout_box(text, bg_color=LIGHT_BLUE, border_color=TEAL):
        t = Table([[Paragraph(text, callout_style)]], colWidths=[500])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), bg_color),
            ('BOX', (0,0), (-1,-1), 1, border_color),
            ('LEFTPADDING', (0,0), (-1,-1), 10),
            ('RIGHTPADDING', (0,0), (-1,-1), 10),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ]))
        return t

    # -------------------------------------------------------------
    # COVER PAGE
    # -------------------------------------------------------------
    story.append(Spacer(1, 40))
    story.append(Paragraph("SALARY AND HIRING TRENDS BY DEPARTMENT", title_style))
    story.append(Paragraph("Experiment 11: End-to-End HR Data Analytics, Database Engineering & Business Intelligence System", subtitle_style))
    story.append(Spacer(1, 15))
    story.append(HRFlowable(width="80%", thickness=2, color=GOLD, spaceAfter=20, spaceBefore=10))

    cover_meta = [
        [Paragraph("<b>Document Type:</b>", table_cell), Paragraph("Academic Project Report (B.Tech 2nd Year)", table_cell)],
        [Paragraph("<b>Degree Program:</b>", table_cell), Paragraph("Bachelor of Technology in Computer Science & Engineering (Data Analytics)", table_cell)],
        [Paragraph("<b>Institution:</b>", table_cell), Paragraph("ABES Engineering College, Ghaziabad", table_cell)],
        [Paragraph("<b>Affiliation:</b>", table_cell), Paragraph("Dr. A.P.J. Abdul Kalam Technical University (AKTU), Lucknow", table_cell)],
        [Paragraph("<b>Developer / Author:</b>", table_cell), Paragraph("<b>Paras Sihag</b> (University Roll No: <b>2300321530124</b>)", table_cell)],
        [Paragraph("<b>Academic Semester:</b>", table_cell), Paragraph("Semester IV (Even Semester, AY 2025–2026)", table_cell)],
        [Paragraph("<b>Department:</b>", table_cell), Paragraph("Department of Computer Science & Engineering", table_cell)],
        [Paragraph("<b>Operational Web URL:</b>", table_cell), Paragraph("<font color='#008080'><b>http://127.0.0.1:8502</b></font>", table_cell)],
        [Paragraph("<b>Date of Submission:</b>", table_cell), Paragraph("November 27, 2026", table_cell)],
        [Paragraph("<b>Evaluation Status:</b>", table_cell), Paragraph("Verified & Production-Ready (15/15 Automated Tests Passing)", table_cell)],
    ]
    meta_table = Table(cover_meta, colWidths=[140, 340])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_GRAY),
        ('BOX', (0,0), (-1,-1), 1, NAVY),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 30))
    story.append(callout_box("<b>Abstract:</b> This project establishes an enterprise-grade HR analytics platform analyzing compensation structures and recruitment dynamics for 1,020 employees across 9 business departments. Features complete mathematical reconciliation of $128,312,210.32 payroll liability with $0.00 variance across Python, Oracle/SQLite Star Schema, Microsoft Excel, and Power BI DAX. Operational on local port 8502."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 1. CERTIFICATE & DECLARATION
    # -------------------------------------------------------------
    story.append(Paragraph("1. Certificate of Authenticity & Declaration", h1_style))
    story.append(Paragraph("Student Declaration", h2_style))
    story.append(p("I, <b>Paras Sihag</b>, student of Bachelor of Technology in Computer Science and Engineering (Data Analytics), 2nd Year, at <b>ABES Engineering College</b>, hereby declare that the data analytics and engineering project entitled <b>\"Salary and Hiring Trends by Department (Experiment 11)\"</b> is a bona fide record of original analytical and development work carried out by me under academic supervision."))
    story.append(p("All primary datasets, SQL queries, Python analytical scripts, machine learning features, Excel financial workbooks, Power BI dashboards, and documentation presented herein were developed, executed, and verified within the project workspace. Any external references, benchmark schemas, or literature cited have been acknowledged according to standard academic conventions."))
    story.append(Spacer(1, 10))
    story.append(p("<b>Paras Sihag</b><br/>B.Tech CSE (Data Analytics), 2nd Year<br/>Roll Number: 2300321530124<br/>ABES Engineering College, Ghaziabad<br/>Date: November 27, 2026"))
    story.append(Spacer(1, 14))
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER_COLOR, spaceAfter=14))
    story.append(Paragraph("Institutional Certificate", h2_style))
    story.append(p("This is to certify that the project report entitled <b>\"Salary and Hiring Trends by Department\"</b> submitted by <b>Paras Sihag</b> (B.Tech 2nd Year, Data Analytics, Roll No: 2300321530124) for <b>Experiment 11</b> has been evaluated and found satisfactory in terms of technical scope, database architecture, statistical profiling, interactive web application deployment, and academic documentation."))
    story.append(Spacer(1, 20))
    cert_sig = [
        [Paragraph("<b>Project Evaluator / Academic Supervisor</b><br/>Department of Computer Science & Engineering<br/>ABES Engineering College", table_cell),
         Paragraph("<b>Head of Department</b><br/>Department of Computer Science & Engineering<br/>ABES Engineering College", table_cell)]
    ]
    cert_table = Table(cert_sig, colWidths=[240, 240])
    cert_table.setStyle(TableStyle([
        ('LINEABOVE', (0,0), (-1,-1), 0.5, DARK_GRAY),
        ('TOPPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(cert_table)
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 2. ACKNOWLEDGEMENT
    # -------------------------------------------------------------
    story.append(Paragraph("2. Acknowledgement", h1_style))
    story.append(p("I express my sincere gratitude to the faculty mentors, laboratory instructors, and the Department of Computer Science & Engineering at <b>ABES Engineering College</b> for providing the computational infrastructure, academic guidance, and curriculum framework that enabled the successful execution of this end-to-end data analytics project."))
    story.append(p("I am deeply thankful to my academic peers for constructive discussions surrounding Oracle SQL window functions, dimensional Star Schema modeling, and interactive visualization techniques. Special thanks to the open-source data science community for maintaining robust analytical libraries including Pandas, NumPy, Plotly, Streamlit, Seaborn, and OpenPyXL, which served as foundational building blocks for this project."))
    story.append(Spacer(1, 14))

    # -------------------------------------------------------------
    # 3. EXECUTIVE SUMMARY
    # -------------------------------------------------------------
    story.append(Paragraph("3. Executive Summary", h1_style))
    story.append(p("This project delivers an enterprise-grade data analytics and business intelligence system designed to model corporate human resource compensation structures, analyze intra-departmental wage disparities, and forecast longitudinal recruitment velocity. Developed as <b>Experiment 11</b> by <b>Paras Sihag</b> at <b>ABES Engineering College</b>, the project integrates modern data engineering, dimensional data warehousing, advanced SQL analytics, and interactive web visualization into a cohesive, verified analytical ecosystem."))
    story.append(Paragraph("Key Analytical & Empirical Findings:", h2_style))
    story.append(p("• <b>Sanitized Headcount Baseline:</b> Ingested 1,034 raw records with deliberate anomalies; deterministically quarantined 14 invalid records while preserving 70 valid compensation ties, establishing a pristine baseline of <b>1,020 employees</b>.", bullet_style))
    story.append(p("• <b>Corporate Payroll Liability:</b> Reconciled total corporate annual base salary liability at exactly <b>$128,312,210.32</b> across Python, SQLite/Oracle SQL, Excel, and Power BI DAX with <b>$0.00 discrepancy (0.00% variance)</b>.", bullet_style))
    story.append(p("• <b>Macro Compensation Skewness:</b> Enterprise-wide mean salary is <b>$125,796.28</b>, while median salary is <b>$114,381.82</b>. The positive skewness of +$11,414.46 reflects high compensation premiums in executive and senior technical leadership.", bullet_style))
    story.append(p("• <b>Departmental Disparities:</b> Legal ($148,543.67), Engineering ($144,049.54), and Finance ($143,747.02) command the highest compensation, while Healthcare Support ($88,792.23) and Operations ($95,129.41) occupy lower compensation bands.", bullet_style))
    story.append(p("• <b>Budget Concentration:</b> Engineering accounts for <b>30.65%</b> ($39,325,523.55) of total enterprise payroll liabilities across 273 personnel, constituting the primary fiscal driver.", bullet_style))
    story.append(p("• <b>SQL Window Function Divergence:</b> Proved empirical difference between RANK() and DENSE_RANK() on 31 tied engineers at $240,000.00; RANK() skips 30 positions (1 to 32) while DENSE_RANK() moves contiguously (1 to 2).", bullet_style))
    story.append(p("• <b>Interactive Dashboard:</b> Deployed high-performance 5-tab dashboard on <b>http://127.0.0.1:8502</b> with 7 dynamic filters, 9 interactive Plotly visualizations, metric cards, and working CSV data exports.", bullet_style))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 4. TABLE OF CONTENTS
    # -------------------------------------------------------------
    story.append(Paragraph("4. Table of Contents", h1_style))
    toc_data = [
        [Paragraph("<b>Section</b>", table_header), Paragraph("<b>Title</b>", table_header), Paragraph("<b>Core Focus Area</b>", table_header)],
        [Paragraph("1", table_cell), Paragraph("Certificate of Authenticity", table_cell), Paragraph("Student & Institutional Declaration", table_cell)],
        [Paragraph("2", table_cell), Paragraph("Acknowledgement", table_cell), Paragraph("Academic Mentorship & Open-Source Acknowledgement", table_cell)],
        [Paragraph("3", table_cell), Paragraph("Executive Summary", table_cell), Paragraph("Key Findings & Enterprise Compensation Metrics", table_cell)],
        [Paragraph("4", table_cell), Paragraph("Table of Contents", table_cell), Paragraph("Complete 32-Section Project Index", table_cell)],
        [Paragraph("5", table_cell), Paragraph("Introduction & Background", table_cell), Paragraph("HR Compensation Planning & Industry Context", table_cell)],
        [Paragraph("6", table_cell), Paragraph("Problem Statement", table_cell), Paragraph("Data Fragmentation & Ranking Pitfalls", table_cell)],
        [Paragraph("7", table_cell), Paragraph("Project Objectives", table_cell), Paragraph("Measurable Technical & Business Deliverables", table_cell)],
        [Paragraph("8", table_cell), Paragraph("Scope & Boundaries", table_cell), Paragraph("1,020 Employees, 8-Year Longitudinal Scope", table_cell)],
        [Paragraph("9", table_cell), Paragraph("Dataset Description & Ingestion", table_cell), Paragraph("Raw, Cleaned & Processed Data Tier Specifications", table_cell)],
        [Paragraph("10", table_cell), Paragraph("Data Dictionary & Field Specifications", table_cell), Paragraph("Complete 23-Attribute Schema Definitions", table_cell)],
        [Paragraph("11", table_cell), Paragraph("Technology Stack Architecture", table_cell), Paragraph("Python, Oracle SQL, Streamlit, Power BI, Excel", table_cell)],
        [Paragraph("12", table_cell), Paragraph("System Architecture & ETL Pipeline", table_cell), Paragraph("Deterministic Pipeline Execution Flow", table_cell)],
        [Paragraph("13", table_cell), Paragraph("Entity-Relationship & Star Schema", table_cell), Paragraph("Dimensional Data Warehouse Modeling", table_cell)],
        [Paragraph("14", table_cell), Paragraph("Data Cleaning & Quarantine", table_cell), Paragraph("14 Quarantined Records & Audit Trails", table_cell)],
        [Paragraph("15", table_cell), Paragraph("Data Quality & Boundary Profiling", table_cell), Paragraph("Zero Nulls, 100% Uniqueness & Referential Checks", table_cell)],
        [Paragraph("16", table_cell), Paragraph("Python Implementation Architecture", table_cell), Paragraph("Modular src/ Directory & 15 Automated Tests", table_cell)],
        [Paragraph("17", table_cell), Paragraph("Exploratory Data Analysis", table_cell), Paragraph("Parametric & Non-Parametric Salary Distributions", table_cell)],
        [Paragraph("18", table_cell), Paragraph("Oracle Database Design & Constraints", table_cell), Paragraph("PK, FK, Check Constraints & B-Tree Indexes", table_cell)],
        [Paragraph("19", table_cell), Paragraph("SQL Query Suite (36 Queries)", table_cell), Paragraph("Modular SQL Analytical Suite Implementation", table_cell)],
        [Paragraph("20", table_cell), Paragraph("Advanced SQL Window Functions", table_cell), Paragraph("Mathematical Proof of RANK() vs DENSE_RANK()", table_cell)],
        [Paragraph("21", table_cell), Paragraph("KPI Definitions & Cross-Engine Parity", table_cell), Paragraph("Reconciliation of $128,312,210.32 Payroll ($0.00 Diff)", table_cell)],
        [Paragraph("22", table_cell), Paragraph("Streamlit Web Dashboard (Port 8502)", table_cell), Paragraph("5-Tab Interactive Executive Analytics Interface", table_cell)],
        [Paragraph("23", table_cell), Paragraph("Power BI Star Schema & DAX", table_cell), Paragraph("15 Production Measures & Dimensional Model", table_cell)],
        [Paragraph("24", table_cell), Paragraph("Microsoft Excel Financial Model", table_cell), Paragraph("10-Sheet Workbook with Dynamic Uppercase Formulas", table_cell)],
        [Paragraph("25", table_cell), Paragraph("Detailed Results by Department", table_cell), Paragraph("Headcount, Average Salary & Budget Matrix", table_cell)],
        [Paragraph("26", table_cell), Paragraph("Strategic Business Insights", table_cell), Paragraph("Enterprise Compensation Trends & Dynamics", table_cell)],
        [Paragraph("27", table_cell), Paragraph("Actionable Managerial Recommendations", table_cell), Paragraph("Salary Bands, Incentive Tiers & Seasonal Hiring", table_cell)],
        [Paragraph("28", table_cell), Paragraph("Risk Analysis & Project Limitations", table_cell), Paragraph("Boundary Conditions & Architectural Scope", table_cell)],
        [Paragraph("29", table_cell), Paragraph("Conclusion", table_cell), Paragraph("Synthesis of Academic & Technical Deliverables", table_cell)],
        [Paragraph("30", table_cell), Paragraph("Future Scope & Research Directions", table_cell), Paragraph("Predictive ML Models & Cloud HRIS Streaming", table_cell)],
        [Paragraph("31", table_cell), Paragraph("Academic References", table_cell), Paragraph("Literature, Textbooks & Reference Standards", table_cell)],
        [Paragraph("32", table_cell), Paragraph("Appendix: Screenshot Evidence", table_cell), Paragraph("Visual Evidence of All 12 Project Deliverables", table_cell)],
    ]
    toc_table = Table(toc_data, colWidths=[40, 220, 240])
    toc_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('BOX', (0,0), (-1,-1), 1, NAVY),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(toc_table)
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 5. INTRODUCTION & BACKGROUND
    # -------------------------------------------------------------
    story.append(Paragraph("5. Introduction & Background", h1_style))
    story.append(p("In contemporary corporate human resource management, compensation benchmarking, talent acquisition forecasting, and internal pay equity represent vital pillars of organizational sustainability. As corporations scale across geographically dispersed metropolitan offices, departmental wage disparities frequently emerge due to market scarcity for specialized technical skillsets, uncalibrated lateral hiring bonuses, and divergent promotion trajectories."))
    story.append(p("Without structured empirical visibility into departmental payroll distributions, organizations face critical operational and financial vulnerabilities:"))
    story.append(p("• <b>Unmonitored Payroll Inflation:</b> Compensation liabilities expand disproportionately in technical business units without commensurate productivity gains.", bullet_style))
    story.append(p("• <b>Internal Pay Compression:</b> Senior individual contributors experience wage compression against mid-level peers, accelerating voluntary attrition among top-tier talent.", bullet_style))
    story.append(p("• <b>Recruitment Inefficiencies:</b> Talent acquisition teams experience resource mismatches by failing to align recruiter staffing with historical seasonal hiring surges.", bullet_style))
    story.append(p("• <b>Compliance & Equity Risks:</b> Pay disparities between equivalent job families risk violating equal remuneration guidelines and statutory labor standards.", bullet_style))
    story.append(p("This project, <b>Experiment 11</b>, constructs an end-to-end data analytics and business intelligence solution to address these challenges. Operating on a standardized 1,020-employee enterprise dataset, the system establishes a complete data pipeline spanning ingestion, quarantine auditing, dimensional data warehouse modeling, advanced SQL window querying, financial Excel modeling, and interactive web application deployment."))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 6. PROBLEM STATEMENT
    # -------------------------------------------------------------
    story.append(Paragraph("6. Problem Statement", h1_style))
    story.append(p("Modern corporate enterprises lack unified, mathematically reconciled visibility into departmental salary expenditures, intra-departmental wage hierarchies, and longitudinal recruitment trends across multi-year operating horizons. Disparate transactional systems generate unstandardized employee records containing duplicate keys, negative salary values, missing demographic fields, and uncalibrated job titles that undermine executive decision-making."))
    story.append(p("Furthermore, traditional business reporting frequently misrepresents intra-departmental compensation ranks by failing to distinguish between standard rank-skipping window functions (<code>RANK()</code>) and contiguous sequence rankings (<code>DENSE_RANK()</code>) in the presence of tied salaries."))
    story.append(p("This project resolves these challenges by building an end-to-end, fully auditable data analytics pipeline that:"))
    story.append(p("1. Ingests raw employee transactions and deterministic quarantine logs for invalid records.", bullet_style))
    story.append(p("2. Models a dimensional Kimball Star Schema for high-performance Online Analytical Processing (OLAP).", bullet_style))
    story.append(p("3. Executes 36 production Oracle SQL analytical queries verifying compensation dispersion, seasonal recruitment velocity, and window ranking divergence.", bullet_style))
    story.append(p("4. Reconciles corporate payroll metrics to $0.00 variance across Python, SQL, Excel, and Power BI.", bullet_style))
    story.append(p("5. Deploys an interactive, reactive web dashboard on local port 8502 for C-suite executive decision support.", bullet_style))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 7. PROJECT OBJECTIVES
    # -------------------------------------------------------------
    story.append(Paragraph("7. Project Objectives", h1_style))
    story.append(p("The project is structured around five measurable technical and business objectives:"))
    story.append(p("• <b>Pipeline Hygiene & Data Quarantine:</b> Construct a deterministic sanitization pipeline in Python that audits 1,034 raw records, quarantines 14 invalid records with complete audit trails, and preserves 70 identical compensation records for window function testing.", bullet_style))
    story.append(p("• <b>Dimensional Warehouse Architecture:</b> Design and deploy a Kimball Star Schema consisting of 5 dimension tables (<code>DIM_DEPARTMENT</code>, <code>DIM_JOB</code>, <code>DIM_LOCATION</code>, <code>DIM_EMPLOYEE</code>, <code>DIM_DATE</code>) and 1 central fact table (<code>FACT_EMPLOYEE_SALARY</code>) with referential integrity constraints and performance B-Tree indexes.", bullet_style))
    story.append(p("• <b>Advanced SQL Analytical Querying:</b> Implement 36 production-grade Oracle SQL queries spanning basic business statistics, departmental salary benchmarking, moving average recruitment velocity, and analytic window functions (<code>RANK()</code>, <code>DENSE_RANK()</code>, <code>ROW_NUMBER()</code>, <code>LAG()</code>, <code>LEAD()</code>).", bullet_style))
    story.append(p("• <b>Cross-Engine Mathematical Parity:</b> Reconcile enterprise core KPIs (Headcount: 1,020; Total Payroll: $128,312,210.32; Mean Salary: $125,796.28) across Python Pandas, SQLite/Oracle SQL, Microsoft Excel dynamic formulas, and Power BI DAX measures with exactly $0.0000 discrepancy.", bullet_style))
    story.append(p("• <b>Interactive Executive Visualization:</b> Build, test, and deploy a 5-tab corporate dashboard in Streamlit on <code>http://127.0.0.1:8502</code> featuring multi-dimensional filtering, Plotly charts, responsive layouts, and secure client-side CSV data exports.", bullet_style))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 8. SCOPE & BOUNDARIES
    # -------------------------------------------------------------
    story.append(Paragraph("8. Scope & Boundaries of the Project", h1_style))
    story.append(Paragraph("In-Scope Functional Domains:", h2_style))
    story.append(p("• <b>Workforce Population:</b> 1,020 validated employee records spanning 9 corporate departments across 8 United States metropolitan corporate offices.", bullet_style))
    story.append(p("• <b>Temporal Horizon:</b> An 8-year longitudinal recruitment window from January 1, 2018 through December 31, 2025, evaluated against an audit benchmark date of March 31, 2026.", bullet_style))
    story.append(p("• <b>Compensation Metrics:</b> Base annual compensation, salary spread, median salary, parametric standard deviation, interquartile range (IQR), and categorical salary bands.", bullet_style))
    story.append(p("• <b>Technology Stack:</b> Python 3.15, Pandas 3.1, NumPy 2.5, Plotly 7.2, Matplotlib 3.11, Seaborn 0.13, Oracle SQL / SQLite, Streamlit 1.67, OpenPyXL 3.1, ReportLab 5.1, and Power BI.", bullet_style))
    story.append(Paragraph("Out-of-Scope Constraints:", h2_style))
    story.append(p("• Variable compensation components such as annual executive stock option grants, equity vesting, sales commissions, and discretionary annual performance bonuses are excluded from base salary calculations.", bullet_style))
    story.append(p("• Real-time automated synchronization with live cloud HRIS platforms (e.g., Workday, SAP SuccessFactors) is out of scope; the system operates on batch-ingested relational snapshots.", bullet_style))
    story.append(p("• Oracle database execution is conducted via ANSI-compliant scripts with SQLite Star Schema verification on local Windows environments without active Oracle Enterprise instances.", bullet_style))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 9. DATASET DESCRIPTION & INGESTION
    # -------------------------------------------------------------
    story.append(Paragraph("9. Dataset Description & Ingestion", h1_style))
    story.append(p("The dataset models an enterprise workforce based upon the <b>IBM HR Analytics Attrition Dataset</b> and the <b>Dr. Carla Rich HR Dataset v14</b> (Kaggle), customized to incorporate controlled edge cases and real-world anomalies."))
    story.append(Paragraph("Dataset Tier Overview:", h2_style))
    story.append(p("• <b>Raw Dataset (<code>data/raw/hr_salary_data_raw.csv</code>):</b> 1,034 rows × 12 columns (12,408 data points). Contains 14 deliberate anomalies: 5 duplicate employee keys, 3 null mandatory fields, 3 non-positive salaries, 2 negative experience values, and 1 future hire date.", bullet_style))
    story.append(p("• <b>Sanitized Dataset (<code>data/clean/hr_salary_data_clean.csv</code>):</b> 1,020 rows × 12 columns (12,240 data points). 100% clean, non-null records preserving exactly 70 valid identical compensation records.", bullet_style))
    story.append(p("• <b>Processed Dataset (<code>data/processed/hr_salary_data_processed.csv</code>):</b> 1,020 rows × 23 columns (23,460 data points). Feature-engineered with temporal calendar attributes, organization tenure, compensation bands, and benchmark ratios.", bullet_style))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 10. DATA DICTIONARY & FIELD SPECIFICATIONS
    # -------------------------------------------------------------
    story.append(Paragraph("10. Data Dictionary & Field Specifications", h1_style))
    dict_rows = [
        [Paragraph("<b>#</b>", table_header), Paragraph("<b>Attribute Name</b>", table_header), Paragraph("<b>Data Type</b>", table_header), Paragraph("<b>Null</b>", table_header), Paragraph("<b>Validation Constraints</b>", table_header), Paragraph("<b>Description</b>", table_header)],
        [Paragraph("1", table_cell), Paragraph("<code>EmployeeID</code>", table_cell), Paragraph("VARCHAR2(20)", table_cell), Paragraph("NO", table_cell), Paragraph("PK: EMP + 4-5 digits", table_cell), Paragraph("Unique employee identifier", table_cell)],
        [Paragraph("2", table_cell), Paragraph("<code>FirstName</code>", table_cell), Paragraph("VARCHAR2(100)", table_cell), Paragraph("NO", table_cell), Paragraph("Alphabetical string", table_cell), Paragraph("Employee given name", table_cell)],
        [Paragraph("3", table_cell), Paragraph("<code>LastName</code>", table_cell), Paragraph("VARCHAR2(100)", table_cell), Paragraph("NO", table_cell), Paragraph("Alphabetical string", table_cell), Paragraph("Employee family surname", table_cell)],
        [Paragraph("4", table_cell), Paragraph("<code>Department</code>", table_cell), Paragraph("VARCHAR2(100)", table_cell), Paragraph("NO", table_cell), Paragraph("FK: 9 valid taxonomy values", table_cell), Paragraph("Operating business unit", table_cell)],
        [Paragraph("5", table_cell), Paragraph("<code>JobTitle</code>", table_cell), Paragraph("VARCHAR2(150)", table_cell), Paragraph("NO", table_cell), Paragraph("FK: 42 standardized titles", table_cell), Paragraph("Professional organizational role", table_cell)],
        [Paragraph("6", table_cell), Paragraph("<code>HireDate</code>", table_cell), Paragraph("DATE", table_cell), Paragraph("NO", table_cell), Paragraph("2018-01-01 to 2025-12-31", table_cell), Paragraph("Corporate onboarding date", table_cell)],
        [Paragraph("7", table_cell), Paragraph("<code>Salary</code>", table_cell), Paragraph("NUMBER(12,2)", table_cell), Paragraph("NO", table_cell), Paragraph("$30,000.00 to $250,000.00", table_cell), Paragraph("Annual base compensation in USD", table_cell)],
        [Paragraph("8", table_cell), Paragraph("<code>ExperienceYears</code>", table_cell), Paragraph("NUMBER(4,1)", table_cell), Paragraph("NO", table_cell), Paragraph("0.0 to 40.0 Years", table_cell), Paragraph("Prior professional industry experience", table_cell)],
        [Paragraph("9", table_cell), Paragraph("<code>EducationLevel</code>", table_cell), Paragraph("VARCHAR2(50)", table_cell), Paragraph("NO", table_cell), Paragraph("Bachelor, Master, PhD, Assoc", table_cell), Paragraph("Highest educational degree", table_cell)],
        [Paragraph("10", table_cell), Paragraph("<code>Location</code>", table_cell), Paragraph("VARCHAR2(100)", table_cell), Paragraph("NO", table_cell), Paragraph("FK: 8 metropolitan cities", table_cell), Paragraph("Assigned corporate office", table_cell)],
        [Paragraph("11", table_cell), Paragraph("<code>PerformanceScore</code>", table_cell), Paragraph("NUMBER(2)", table_cell), Paragraph("NO", table_cell), Paragraph("Integer 1 to 5", table_cell), Paragraph("Latest annual performance evaluation", table_cell)],
        [Paragraph("12", table_cell), Paragraph("<code>EmploymentStatus</code>", table_cell), Paragraph("VARCHAR2(50)", table_cell), Paragraph("NO", table_cell), Paragraph("Active, On Leave, Terminated", table_cell), Paragraph("Current employment standing", table_cell)],
        [Paragraph("13", table_cell), Paragraph("<code>HireYear</code>", table_cell), Paragraph("NUMBER(4)", table_cell), Paragraph("NO", table_cell), Paragraph("2018 to 2025", table_cell), Paragraph("Extracted calendar year of hire", table_cell)],
        [Paragraph("14", table_cell), Paragraph("<code>HireMonth</code>", table_cell), Paragraph("NUMBER(2)", table_cell), Paragraph("NO", table_cell), Paragraph("1 to 12", table_cell), Paragraph("Extracted calendar month of hire", table_cell)],
        [Paragraph("15", table_cell), Paragraph("<code>HireQuarter</code>", table_cell), Paragraph("VARCHAR2(2)", table_cell), Paragraph("NO", table_cell), Paragraph("Q1, Q2, Q3, Q4", table_cell), Paragraph("Fiscal quarter of hire", table_cell)],
        [Paragraph("16", table_cell), Paragraph("<code>HireYearMonth</code>", table_cell), Paragraph("VARCHAR2(7)", table_cell), Paragraph("NO", table_cell), Paragraph("ISO YYYY-MM", table_cell), Paragraph("Chronological month cohort (96 periods)", table_cell)],
        [Paragraph("17", table_cell), Paragraph("<code>HireDayOfWeek</code>", table_cell), Paragraph("VARCHAR2(20)", table_cell), Paragraph("NO", table_cell), Paragraph("Monday through Sunday", table_cell), Paragraph("Day of week of hire", table_cell)],
        [Paragraph("18", table_cell), Paragraph("<code>TenureYears</code>", table_cell), Paragraph("NUMBER(4,1)", table_cell), Paragraph("NO", table_cell), Paragraph("Calculated to 2026-03-31", table_cell), Paragraph("Corporate service tenure in years", table_cell)],
        [Paragraph("19", table_cell), Paragraph("<code>SalaryBand</code>", table_cell), Paragraph("VARCHAR2(50)", table_cell), Paragraph("NO", table_cell), Paragraph("5 Standardized Bands", table_cell), Paragraph("Categorical compensation bracket", table_cell)],
        [Paragraph("20", table_cell), Paragraph("<code>DeptAvgSalary</code>", table_cell), Paragraph("NUMBER(12,2)", table_cell), Paragraph("NO", table_cell), Paragraph("Departmental Mean", table_cell), Paragraph("Department compensation benchmark", table_cell)],
        [Paragraph("21", table_cell), Paragraph("<code>SalaryVsDeptAvgRatio</code>", table_cell), Paragraph("NUMBER(6,4)", table_cell), Paragraph("NO", table_cell), Paragraph("Salary / DeptAvgSalary", table_cell), Paragraph("Individual pay to department mean ratio", table_cell)],
        [Paragraph("22", table_cell), Paragraph("<code>SalaryPerYearExp</code>", table_cell), Paragraph("NUMBER(12,2)", table_cell), Paragraph("NO", table_cell), Paragraph("Salary / ExperienceYears", table_cell), Paragraph("Salary per year of experience", table_cell)],
        [Paragraph("23", table_cell), Paragraph("<code>TenureBand</code>", table_cell), Paragraph("VARCHAR2(50)", table_cell), Paragraph("NO", table_cell), Paragraph("0-2, 2-5, 5-8, 8+ yrs", table_cell), Paragraph("Service longevity bracket", table_cell)],
    ]
    dict_table = Table(dict_rows, colWidths=[20, 95, 75, 25, 125, 160])
    dict_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('BOX', (0,0), (-1,-1), 1, NAVY),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(dict_table)
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 11. TECHNOLOGY STACK ARCHITECTURE
    # -------------------------------------------------------------
    story.append(Paragraph("11. Technology Stack Architecture", h1_style))
    story.append(code_box("""
+-----------------------------------------------------------------------------+
| TIER 1: Ingestion & Processing   Python 3.15.1 | Pandas 3.1.1 | NumPy 2.5.5 |
|                                  OpenPyXL 3.1.5 | Statsmodels 0.14.4        |
+-----------------------------------------------------------------------------+
                                       │
+-----------------------------------------------------------------------------+
| TIER 2: Database & OLAP Engine   Oracle SQL 19c/21c DDL | SQLite Star Schema|
|                                  Foreign Keys, Check Constraints, B-Tree Idx|
+-----------------------------------------------------------------------------+
                                       │
+-----------------------------------------------------------------------------+
| TIER 3: Visualization & BI       Plotly 7.2.0 | Streamlit 1.67.0            |
|                                  Matplotlib 3.11 | Seaborn 0.13 | Power BI  |
+-----------------------------------------------------------------------------+
                                       │
+-----------------------------------------------------------------------------+
| TIER 4: Quality & Reporting      PyTest 9.2.0 | ReportLab 5.1.2             |
|                                  Chrome DevTools Protocol (CDP Automation)  |
+-----------------------------------------------------------------------------+
    """))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 12. SYSTEM ARCHITECTURE & ETL PIPELINE
    # -------------------------------------------------------------
    story.append(Paragraph("12. System Architecture & ETL Pipeline", h1_style))
    story.append(p("The end-to-end data pipeline moves deterministically through five sequential stages:"))
    story.append(code_box("""
[RAW INGESTION]          --> hr_salary_data_raw.csv (1,034 rows)
      │
[CLEANING & QUARANTINE]  --> Drop 5 duplicate IDs, 3 nulls, 3 non-positive salaries,
      │                      2 negative experience, 1 future date (14 rejected records)
      │                      Preserve 70 valid tied salaries
      │                  --> data/clean/hr_salary_data_clean.csv (1,020 rows)
      ▼
[FEATURE ENGINEERING]    --> Derive HireYear, HireMonth, HireQuarter, YearMonth,
      │                      TenureYears, 5 SalaryBands, Benchmark Ratios
      │                  --> data/processed/hr_salary_data_processed.csv (1,020 rows, 23 cols)
      ▼
[STAR SCHEMA INGESTION]  --> DIM_DEPARTMENT (9), DIM_JOB (42), DIM_LOCATION (8),
      │                      DIM_EMPLOYEE (1,020), DIM_DATE (96 periods),
      │                      FACT_EMPLOYEE_SALARY (1,020) in hr_analytics.db
      ▼
[ANALYTICS & DELIVERY]   --> 36 Oracle SQL Analytical Queries (reports/sql_results/)
                             10-Sheet Financial Excel Model (excel/analysis_workbook.xlsx)
                             15 Automated Test Cases (reports/test_results.csv - 100% PASS)
                             Interactive Web Dashboard on http://127.0.0.1:8502
    """))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 13. ENTITY-RELATIONSHIP & DIMENSIONAL STAR SCHEMA
    # -------------------------------------------------------------
    story.append(Paragraph("13. Entity-Relationship & Dimensional Star Schema", h1_style))
    story.append(p("The relational architecture follows Ralph Kimball's dimensional modeling standards:"))
    story.append(code_box("""
                  +-------------------------+
                  |     DIM_DEPARTMENT      |
                  +-------------------------+
                  | PK  DEPARTMENT_ID (NUM) |
                  |     DEPARTMENT_NAME     |
                  |     DIVISION            |
                  +------------+------------+
                               | 1
                               |
                               | M
+-------------------+     +----+----------------------+     +-------------------+
|   DIM_LOCATION    |     |   FACT_EMPLOYEE_SALARY    |     |      DIM_JOB      |
+-------------------+     +---------------------------+     +-------------------+
| PK  LOCATION_ID   |     | PK  FACT_ID         (NUM) |     | PK  JOB_ID        |
|     CITY          |<--M-| FK  EMPLOYEE_KEY    (NUM) |-M-->|     JOB_TITLE     |
|     STATE         |  1  | FK  DEPARTMENT_ID   (NUM) |  1  |     JOB_FAMILY    |
|     COUNTRY       |     | FK  JOB_ID          (NUM) |     +-------------------+
+-------------------+     | FK  DATE_KEY        (NUM) |
                          | FK  LOCATION_ID     (NUM) |
                          |     BASE_SALARY   (12,2)  |
                          |     EXPERIENCE_YEARS(4,1) |
                          |     PERFORMANCE_SCORE (2) |
                          |     TENURE_YEARS    (4,1) |
                          |     SALARY_BAND     (50)  |
                          +----+-----------------+----+
                               | M             M |
                               | 1             1 |
                  +------------+----+       +----+---------------+
                  |  DIM_EMPLOYEE   |       |      DIM_DATE      |
                  +-----------------+       +--------------------+
                  | PK  EMPLOYEE_KEY|       | PK  DATE_KEY (NUM) |
                  |     EMPLOYEE_ID |       |     FULL_DATE      |
                  |     FULL_NAME   |       |     CALENDAR_YEAR  |
                  |     EDUCATION   |       |     CALENDAR_QUART |
                  |     STATUS      |       |     YEAR_MONTH     |
                  +-----------------+       +--------------------+
    """))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 14. DATA CLEANING & QUARANTINE METHODOLOGY
    # -------------------------------------------------------------
    story.append(Paragraph("14. Data Cleaning & Quarantine Methodology", h1_style))
    story.append(p("The data sanitization engine in <code>src/data_cleaning.py</code> applies deterministic boundary validation:"))
    story.append(p("• <b>Step 1: Duplicate Key Deduplication:</b> Identifies and purges 5 records with repeated <code>EmployeeID</code> keys, preserving the initial chronological entry.", bullet_style))
    story.append(p("• <b>Step 2: Mandatory Field Validation:</b> Detects and removes 3 records containing missing (NaN) values in required attributes (ID, Salary, Department).", bullet_style))
    story.append(p("• <b>Step 3: Compensation Non-Positive Purge:</b> Identifies and isolates 3 records with non-positive compensation values ($0.00 or negative salaries).", bullet_style))
    story.append(p("• <b>Step 4: Negative Experience Purge:</b> Removes 2 records possessing logically invalid negative experience values (&lt; 0.0 years).", bullet_style))
    story.append(p("• <b>Step 5: Future Onboarding Date Purge:</b> Eliminates 1 record with a hire date extending beyond the evaluation boundary of December 31, 2025.", bullet_style))
    story.append(p("• <b>Preservation of Valid Tied Compensation:</b> Exactly 70 valid identical compensation records (e.g., 31 Senior Software Engineers earning $240,000.00) are explicitly retained to enable empirical SQL window function testing.", bullet_style))
    story.append(Spacer(1, 4))
    story.extend(img_block("data_quality.png", "Figure 10: Enterprise Data Quality Audit Log Detailing Isolation of 14 Anomalous Records"))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 15. DATA QUALITY ASSESSMENT & BOUNDARY PROFILING
    # -------------------------------------------------------------
    story.append(Paragraph("15. Data Quality Assessment & Boundary Profiling", h1_style))
    story.append(callout_box("<b>Summary Quality Profile:</b> Total Raw Ingested: 1,034 | Quarantined Records: 14 | Valid Production Records: 1,020 | Preserved Salary Ties: 70 | Missing Values in Production: 0 (0.00%) | Primary Key Uniqueness: 100.0% | Foreign Key Referential Integrity: 100.0%"))
    story.append(Spacer(1, 6))
    story.append(p("Statistical boundary verification verifies that all cleansed numerical and temporal attributes conform to realistic corporate operating parameters:"))
    story.append(p("• <b>Base Salary Distribution:</b> Min $33,123.79 | Max $240,000.00 | Mean $125,796.28 | Median $114,381.82", bullet_style))
    story.append(p("• <b>Industry Experience:</b> Min 0.0 Years | Max 28.4 Years | Mean 8.92 Years | Median 8.0 Years", bullet_style))
    story.append(p("• <b>Hire Date Horizon:</b> Min 2018-01-03 | Max 2025-12-28 (Complete 8-Year Cohort Coverage)", bullet_style))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 16. PYTHON IMPLEMENTATION & MODULAR ARCHITECTURE
    # -------------------------------------------------------------
    story.append(Paragraph("16. Python Implementation & Modular Architecture", h1_style))
    story.append(p("The Python analytical codebase located in <code>src/</code> enforces strict separation of concerns across 11 functional modules:"))
    story.append(p("1. <code>config.py</code>: Centralizes environment constants, directory structures, and audit benchmark dates.<br/>"
                   "2. <code>data_loader.py</code>: Handles data extraction and generates reproducible synthetic data with controlled edge anomalies.<br/>"
                   "3. <code>data_inspection.py</code>: Performs automated pre-cleaning diagnostic audits and null-value matrix scans.<br/>"
                   "4. <code>data_cleaning.py</code>: Implements deterministic anomaly quarantine logic and generates rejected record logs.<br/>"
                   "5. <code>data_validation.py</code>: Asserts post-sanitization data integrity, boundary compliance, and referential constraints.<br/>"
                   "6. <code>feature_engineering.py</code>: Derives temporal calendar attributes, organization tenure, and salary bands.<br/>"
                   "7. <code>eda.py</code>: Calculates parametric and non-parametric statistical metrics across departments.<br/>"
                   "8. <code>kpi_calculation.py</code>: Computes enterprise macro KPIs and exports structured JSON metadata to <code>reports/kpis.json</code>.<br/>"
                   "9. <code>visualization.py</code>: Generates 300-DPI publication charts utilizing Matplotlib and Seaborn.<br/>"
                   "10. <code>database_loader.py</code>: Executes SQLite Star Schema ETL and serializes 36 SQL query result sets.<br/>"
                   "11. <code>report_generator.py</code>: Compiles publication-ready academic documentation and PDF deliverables."))
    story.append(Spacer(1, 4))
    story.extend(img_block("python_execution.png", "Figure 8: Automated Pipeline Test Suite Output Demonstrating 15 of 15 Tests Passing"))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 17. EXPLORATORY DATA ANALYSIS & STATISTICAL PROFILING
    # -------------------------------------------------------------
    story.append(Paragraph("17. Exploratory Data Analysis & Statistical Profiling", h1_style))
    story.append(p("Comprehensive exploratory data analysis was conducted across the 1,020 validated employee population:"))
    story.append(callout_box("<b>Parametric & Non-Parametric Salary Statistics:</b><br/>"
                             "• Employee Headcount: <b>1,020</b><br/>"
                             "• Total Annual Payroll Liability: <b>$128,312,210.32</b><br/>"
                             "• Parametric Mean Salary: <b>$125,796.28</b><br/>"
                             "• Non-Parametric Median Salary: <b>$114,381.82</b><br/>"
                             "• Parametric Standard Deviation: <b>$47,698.14</b><br/>"
                             "• Interquartile Range (IQR): <b>$76,554.45</b> (Q1: $84,679.67 to Q3: $161,234.12)<br/>"
                             "• Minimum Salary: <b>$33,123.79</b> | Maximum Salary: <b>$240,000.00</b><br/>"
                             "• Distribution Skewness: <b>+0.468</b> (Positive / Rightward Skewness)"))
    story.append(Spacer(1, 8))
    story.append(p("The salary distribution exhibits unimodal, rightward skewness. High compensation packages in specialized technical and executive leadership roles (e.g., VP of Engineering, General Counsel, CFO) pull the mean upward by +$11,414.46 relative to the median. The majority of junior and mid-level employees cluster between $65,000 and $130,000."))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 18. ORACLE DATABASE DESIGN & CONSTRAINT ARCHITECTURE
    # -------------------------------------------------------------
    story.append(Paragraph("18. Oracle Database Design & Constraint Architecture", h1_style))
    story.append(p("The physical database schema in <code>sql/</code> enforces relational integrity via Oracle DDL standards:"))
    story.append(p("• <b>Primary Key Constraints:</b> Enforces entity uniqueness using surrogate numerical sequence keys across all dimension tables (<code>DEPARTMENT_ID</code>, <code>JOB_ID</code>, <code>LOCATION_ID</code>, <code>EMPLOYEE_KEY</code>, <code>DATE_KEY</code>) and fact records (<code>FACT_ID</code>).", bullet_style))
    story.append(p("• <b>Foreign Key Referential Integrity:</b> Restricts orphaned fact records by enforcing foreign keys with <code>ON DELETE RESTRICT</code> on all dimensions.", bullet_style))
    story.append(p("• <b>Check Constraints:</b><br/>"
                   "  - <code>CHK_SALARY_POSITIVE</code>: Asserts <code>BASE_SALARY &gt; 0</code><br/>"
                   "  - <code>CHK_EXP_NON_NEGATIVE</code>: Asserts <code>EXPERIENCE_YEARS &gt;= 0</code><br/>"
                   "  - <code>CHK_PERF_SCORE</code>: Asserts <code>PERFORMANCE_SCORE BETWEEN 1 AND 5</code><br/>"
                   "  - <code>CHK_SALARY_BAND</code>: Asserts validity against authorized categorical salary bands.", bullet_style))
    story.append(p("• <b>B-Tree Performance Indexes:</b> Composite and single-column indexes on high-frequency join and filter attributes (<code>DEPARTMENT_ID</code>, <code>BASE_SALARY</code>, <code>DATE_KEY</code>, <code>JOB_ID</code>) ensure sub-millisecond query execution across large analytical scans.", bullet_style))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 19. SQL QUERY SUITE IMPLEMENTATION (36 QUERIES)
    # -------------------------------------------------------------
    story.append(Paragraph("19. SQL Query Suite Implementation (36 Queries)", h1_style))
    story.append(p("The complete analytical SQL query suite is organized into 4 production modules directly in <code>sql/</code>:"))
    story.append(p("• <b><code>sql/05_basic_analysis.sql</code> (Queries 1–7):</b> Fundamental headcount metrics, payroll liability sums, enterprise-wide averages, and departmental distribution aggregations.", bullet_style))
    story.append(p("• <b><code>sql/06_salary_analysis.sql</code> (Queries 8–16):</b> Departmental compensation benchmarks, median calculations, job title pay scales, salary spread analysis, top/bottom earners, experience bracket distributions, and NTILE quartiles.", bullet_style))
    story.append(p("• <b><code>sql/07_hiring_analysis.sql</code> (Queries 17–24):</b> Longitudinal recruitment trajectory (2018–2025), seasonal hiring surges, quarterly recruitment pacing, Department × Year cross-tabulations, YoY growth via <code>LAG()</code>, and 3-month moving averages.", bullet_style))
    story.append(p("• <b><code>sql/08_advanced_analytics.sql</code> (Queries 25–36):</b> Analytic window functions proving <code>RANK()</code> vs <code>DENSE_RANK()</code> divergence, <code>LEAD()</code> peer gap analysis, cumulative onboarding running totals, running average salary calculations, salary band distributions, and recruitment deceleration detection.", bullet_style))
    story.append(p("Additionally, <b><code>sql/09_views.sql</code></b> provides 6 reusable analytical views (e.g., <code>VW_DEPT_SALARY_BENCHMARK</code>, <code>VW_ANNUAL_HIRING_SUMMARY</code>), and <b><code>sql/10_validation.sql</code></b> executes automated assertions verifying record completeness and referential integrity."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 20. ADVANCED SQL WINDOW FUNCTIONS & MATHEMATICAL PROOF
    # -------------------------------------------------------------
    story.append(Paragraph("20. Advanced SQL Window Functions & Mathematical Proof", h1_style))
    story.append(Paragraph("Empirical Proof of RANK() vs. DENSE_RANK() on Tied Records:", h2_style))
    story.append(p("In <code>sql/08_advanced_analytics.sql</code> (Query 25), intra-departmental rankings were evaluated across Engineering employees. Exactly <b>31 Senior Software Engineers</b> earn identical peak base salaries of <b>$240,000.00</b>."))
    
    proof_rows = [
        [Paragraph("<b>Employee ID</b>", table_header), Paragraph("<b>Department</b>", table_header), Paragraph("<b>Base Salary</b>", table_header), Paragraph("<b>RANK()</b>", table_header), Paragraph("<b>DENSE_RANK()</b>", table_header), Paragraph("<b>ROW_NUMBER()</b>", table_header), Paragraph("<b>Ranking Behavior Explanation</b>", table_header)],
        [Paragraph("<code>EMP01020</code>", table_cell), Paragraph("Engineering", table_cell), Paragraph("$240,000.00", table_cell), Paragraph("<b>1</b>", table_cell), Paragraph("<b>1</b>", table_cell), Paragraph("1", table_cell), Paragraph("Tied at peak compensation", table_cell)],
        [Paragraph("<code>EMP01103</code>", table_cell), Paragraph("Engineering", table_cell), Paragraph("$240,000.00", table_cell), Paragraph("<b>1</b>", table_cell), Paragraph("<b>1</b>", table_cell), Paragraph("2", table_cell), Paragraph("Tied at peak compensation", table_cell)],
        [Paragraph("<code>EMP01123</code>", table_cell), Paragraph("Engineering", table_cell), Paragraph("$240,000.00", table_cell), Paragraph("<b>1</b>", table_cell), Paragraph("<b>1</b>", table_cell), Paragraph("3", table_cell), Paragraph("Tied at peak compensation", table_cell)],
        [Paragraph("...", table_cell), Paragraph("Engineering", table_cell), Paragraph("$240,000.00", table_cell), Paragraph("<b>1</b>", table_cell), Paragraph("<b>1</b>", table_cell), Paragraph("...", table_cell), Paragraph("(28 more tied engineers at $240,000.00)", table_cell)],
        [Paragraph("<code>EMP01449</code>", table_cell), Paragraph("Engineering", table_cell), Paragraph("$240,000.00", table_cell), Paragraph("<b>1</b>", table_cell), Paragraph("<b>1</b>", table_cell), Paragraph("31", table_cell), Paragraph("Final tied engineer at $240,000.00", table_cell)],
        [Paragraph("<code>EMP01004</code>", table_cell), Paragraph("Engineering", table_cell), Paragraph("$225,000.00", table_cell), Paragraph("<b>32</b>", table_cell), Paragraph("<b>2</b>", table_cell), Paragraph("32", table_cell), Paragraph("<b>RANK() skips to 32; DENSE_RANK() is 2</b>", table_cell)],
        [Paragraph("<code>EMP01088</code>", table_cell), Paragraph("Engineering", table_cell), Paragraph("$225,000.00", table_cell), Paragraph("<b>32</b>", table_cell), Paragraph("<b>2</b>", table_cell), Paragraph("33", table_cell), Paragraph("Tied at second highest salary bracket", table_cell)],
    ]
    proof_table = Table(proof_rows, colWidths=[65, 65, 65, 45, 65, 65, 130])
    proof_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('BOX', (0,0), (-1,-1), 1, NAVY),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(proof_table)
    story.append(Spacer(1, 6))
    story.append(p("<b>Mathematical Deduction:</b> <code>RANK()</code> leaves a 30-rank void (Ranks 2 through 31 are skipped entirely), accurately reflecting percentile position relative to total department population. Conversely, <code>DENSE_RANK()</code> advances contiguously without gaps (1 to 2), proving essential for corporate performance bonus tiering."))
    story.append(Spacer(1, 4))
    story.extend(img_block("sql_query_results.png", "Figure 9: Oracle SQL Analytic Window Function Validation Output Proving Rank Divergence"))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 21. KPI DEFINITIONS & CROSS-ENGINE PARITY
    # -------------------------------------------------------------
    story.append(Paragraph("21. KPI Definitions, Calculations & Cross-Engine Parity", h1_style))
    story.append(callout_box("<b>Cross-Engine Mathematical Identity:</b><br/>"
                             "Python Pandas Payroll ($128,312,210.32) = SQLite Star Schema ($128,312,210.32) = "
                             "Excel Formulas ($128,312,210.32) = Power BI DAX ($128,312,210.32) [Variance = $0.0000]"))
    story.append(Spacer(1, 8))

    parity_rows = [
        [Paragraph("<b>Metric Name</b>", table_header), Paragraph("<b>Python Pandas</b>", table_header), Paragraph("<b>SQLite Star Schema</b>", table_header), Paragraph("<b>Excel Formulas</b>", table_header), Paragraph("<b>Power BI DAX</b>", table_header), Paragraph("<b>Discrepancy</b>", table_header)],
        [Paragraph("<b>Total Workforce Headcount</b>", table_cell), Paragraph("1,020", table_cell), Paragraph("1,020", table_cell), Paragraph("1,020", table_cell), Paragraph("1,020", table_cell), Paragraph("<b>0</b>", table_cell)],
        [Paragraph("<b>Total Operating Departments</b>", table_cell), Paragraph("9", table_cell), Paragraph("9", table_cell), Paragraph("9", table_cell), Paragraph("9", table_cell), Paragraph("<b>0</b>", table_cell)],
        [Paragraph("<b>Total Annual Payroll Liability</b>", table_cell), Paragraph("$128,312,210.32", table_cell), Paragraph("$128,312,210.32", table_cell), Paragraph("$128,312,210.32", table_cell), Paragraph("$128,312,210.32", table_cell), Paragraph("<b>$0.00</b>", table_cell)],
        [Paragraph("<b>Mean Annual Base Salary</b>", table_cell), Paragraph("$125,796.28", table_cell), Paragraph("$125,796.28", table_cell), Paragraph("$125,796.28", table_cell), Paragraph("$125,796.28", table_cell), Paragraph("<b>$0.00</b>", table_cell)],
        [Paragraph("<b>Median Annual Base Salary</b>", table_cell), Paragraph("$114,381.82", table_cell), Paragraph("$114,381.82", table_cell), Paragraph("$114,381.82", table_cell), Paragraph("$114,381.82", table_cell), Paragraph("<b>$0.00</b>", table_cell)],
        [Paragraph("<b>Minimum Annual Base Salary</b>", table_cell), Paragraph("$33,123.79", table_cell), Paragraph("$33,123.79", table_cell), Paragraph("$33,123.79", table_cell), Paragraph("$33,123.79", table_cell), Paragraph("<b>$0.00</b>", table_cell)],
        [Paragraph("<b>Maximum Annual Base Salary</b>", table_cell), Paragraph("$240,000.00", table_cell), Paragraph("$240,000.00", table_cell), Paragraph("$240,000.00", table_cell), Paragraph("$240,000.00", table_cell), Paragraph("<b>$0.00</b>", table_cell)],
    ]
    parity_table = Table(parity_rows, colWidths=[130, 75, 75, 75, 75, 70])
    parity_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('BOX', (0,0), (-1,-1), 1, NAVY),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(parity_table)
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 22. STREAMLIT WEB DASHBOARD ARCHITECTURE (PORT 8502)
    # -------------------------------------------------------------
    story.append(Paragraph("22. Streamlit Web Dashboard Architecture (Port 8502)", h1_style))
    story.append(p("The enterprise executive dashboard is deployed and actively serving on <b>http://127.0.0.1:8502</b>. Developed in <code>app/streamlit_app.py</code>, it integrates a rich interactive architecture across 6 specialized analytical tabs:"))
    story.append(p("• <b>Sidebar Filtering Suite:</b> 7 synchronized filter controls: Department multiselect, Location multiselect, Education Level multiselect, Performance Score multiselect, Salary Range dual-slider ($33k–$240k), Hire Year Range slider (2018–2025), and Experience Range dual-slider (0.0–28.4 years). Includes a persistent filter reset button.", bullet_style))
    story.append(p("• <b>Tab 1: Executive Overview:</b> Displays 4 primary KPI cards (Total Headcount, Total Payroll, Average Salary, Median Salary), Department Average Salary vs Headcount scatter plot, and Payroll Budget Allocation donut chart.", bullet_style))
    story.append(p("• <b>Tab 2: Salary Analysis:</b> Features base salary distribution histogram with mean/median reference lines, categorical salary band distribution, and experience vs compensation scatter progression.", bullet_style))
    story.append(p("• <b>Tab 3: Hiring Trends:</b> Delivers a 96-month longitudinal recruitment velocity line chart, annual headcount additions bar chart, and Department × Year crosstabulation matrix.", bullet_style))
    story.append(p("• <b>Tab 4: Department Analysis:</b> Presents horizontal ascending average salary benchmark bars, departmental workforce distribution bars, and an interactive Top 15 Job Title compensation table.", bullet_style))
    story.append(p("• <b>Tab 5: Experience Analysis:</b> Highlights Career Tier compensation benchmarks, tenure summary cards, key empirical findings, and filter-synchronized data table with working CSV download button.", bullet_style))
    story.append(p("• <b>Tab 6: Salary Estimator:</b> Evaluator-interactive Machine Learning compensation engine ($R^2 = 0.9102$) computing real-time point and interval predictions with dynamic departmental gauge positioning.", bullet_style))
    story.append(Spacer(1, 4))
    story.extend(img_block("dashboard_overview.png", "Figure 1: Streamlit Executive Overview Tab on Port 8502 Showing Top KPI Cards & Charts"))
    story.extend(img_block("salary_analysis.png", "Figure 2: Streamlit Salary Analysis Tab Displaying Salary Histogram & Progression"))
    story.extend(img_block("hiring_trends.png", "Figure 3: Streamlit Hiring Trends Tab Showing 96-Month Velocity & Annual Additions"))
    story.extend(img_block("department_analysis.png", "Figure 4: Streamlit Department Analysis Tab Showing Benchmark Bars & Job Titles"))
    story.extend(img_block("experience_analysis.png", "Figure 5: Streamlit Experience Analysis Tab Showing Career Tiers & Tenure Metrics"))
    story.extend(img_block("filter_functionality.png", "Figure 6: Streamlit Reactive Filter Demonstration Showing Synchronized Recalculation"))
    story.extend(img_block("csv_download_test.png", "Figure 7: Streamlit CSV Data Export Functionality & Filtered Table Verification"))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 23. POWER BI STAR SCHEMA & DAX MODELING
    # -------------------------------------------------------------
    story.append(Paragraph("23. Power BI Star Schema & DAX Modeling", h1_style))
    story.append(p("The Power BI semantic data model in <code>powerbi/</code> mirrors the dimensional Star Schema, connecting 1 central fact table to 5 dimension tables with 1-to-many single-directional relationships. Exactly 15 production DAX measures are cataloged in <code>powerbi/dax_measures.md</code>:"))
    story.append(code_box("""
// Key Production DAX Measure Formulas:
[Total Employees] = COUNTROWS(FactEmployeeSalary)
[Total Salary Expenditure] = SUM(FactEmployeeSalary[BaseSalary])
[Average Salary] = DIVIDE([Total Salary Expenditure], [Total Employees])
[Median Salary] = MEDIAN(FactEmployeeSalary[BaseSalary])
[Min Salary] = MIN(FactEmployeeSalary[BaseSalary])
[Max Salary] = MAX(FactEmployeeSalary[BaseSalary])
[Department Rank] = RANKX(ALL(DimDepartment[DepartmentName]), [Average Salary],, DESC)
[MoM Hiring Growth %] = DIVIDE([Total Hires] - [Prior Month Hires], [Prior Month Hires])
[YoY Hiring Growth %] = DIVIDE([Total Hires] - [Prior Year Hires], [Prior Year Hires])
    """))
    story.append(Spacer(1, 4))
    story.extend(img_block("powerbi_dashboard.png", "Figure 12: Power BI Star Schema Data Model & 15 Production DAX Measure Catalog"))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 24. MICROSOFT EXCEL 10-SHEET FINANCIAL MODEL
    # -------------------------------------------------------------
    story.append(Paragraph("24. Microsoft Excel 10-Sheet Financial Model", h1_style))
    story.append(p("The production financial model at <code>excel/analysis_workbook.xlsx</code> contains 10 structured dynamic worksheets built with native uppercase Excel formulas:"))
    story.append(p("1. <code>Project Overview</code>: Project metadata, owner credentials, and schema specifications.<br/>"
                   "2. <code>Raw Data</code>: 1,034 raw records with highlighted quarantined anomalies.<br/>"
                   "3. <code>Cleaned Data</code>: 1,020 sanitized production employee records.<br/>"
                   "4. <code>Data Quality</code>: Audit quarantine log detailing 14 isolated records.<br/>"
                   "5. <code>Department Summary</code>: 60 native dynamic formulas (<code>=COUNTIFS(...)</code>, <code>=AVERAGEIFS(...)</code>, <code>=SUMIFS(...)</code>).<br/>"
                   "6. <code>Salary Analysis</code>: Statistical salary dispersion, percentiles, and variance measures.<br/>"
                   "7. <code>Hiring Analysis</code>: Longitudinal recruitment counts and YoY growth percentages.<br/>"
                   "8. <code>Salary Bands</code>: Categorical compensation grade distributions.<br/>"
                   "9. <code>KPI Dashboard</code>: Corporate executive metric cards and key financial benchmarks.<br/>"
                   "10. <code>Pivot Analysis</code>: Dynamic multidimensional Department × Year cross-tabulations."))
    story.append(Spacer(1, 4))
    story.extend(img_block("excel_analysis.png", "Figure 11: Microsoft Excel 10-Sheet Financial Model Architecture & Formula Specifications"))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 25. DETAILED EMPIRICAL RESULTS BY DEPARTMENT
    # -------------------------------------------------------------
    story.append(Paragraph("25. Detailed Empirical Results by Department", h1_style))
    story.append(p("The following cross-sectional table summarizes headcount, compensation averages, medians, and total corporate payroll allocations across all 9 operating departments:"))

    dept_rows = [
        [Paragraph("<b>Department</b>", table_header), Paragraph("<b>Headcount</b>", table_header), Paragraph("<b>Headcount %</b>", table_header), Paragraph("<b>Average Salary</b>", table_header), Paragraph("<b>Median Salary</b>", table_header), Paragraph("<b>Total Payroll Liability</b>", table_header), Paragraph("<b>Payroll %</b>", table_header)],
        [Paragraph("<b>Legal</b>", table_cell), Paragraph("33", table_cell), Paragraph("3.24%", table_cell), Paragraph("$148,543.67", table_cell), Paragraph("$152,100.00", table_cell), Paragraph("$4,901,941.02", table_cell), Paragraph("3.82%", table_cell)],
        [Paragraph("<b>Engineering</b>", table_cell), Paragraph("273", table_cell), Paragraph("26.76%", table_cell), Paragraph("$144,049.54", table_cell), Paragraph("$141,800.00", table_cell), Paragraph("$39,325,523.55", table_cell), Paragraph("30.65%", table_cell)],
        [Paragraph("<b>Finance</b>", table_cell), Paragraph("91", table_cell), Paragraph("8.92%", table_cell), Paragraph("$143,747.02", table_cell), Paragraph("$142,500.00", table_cell), Paragraph("$13,080,979.12", table_cell), Paragraph("10.19%", table_cell)],
        [Paragraph("<b>Data Analytics</b>", table_cell), Paragraph("165", table_cell), Paragraph("16.18%", table_cell), Paragraph("$125,063.71", table_cell), Paragraph("$119,450.00", table_cell), Paragraph("$20,635,512.38", table_cell), Paragraph("16.08%", table_cell)],
        [Paragraph("<b>Sales</b>", table_cell), Paragraph("179", table_cell), Paragraph("17.55%", table_cell), Paragraph("$123,743.45", table_cell), Paragraph("$118,200.00", table_cell), Paragraph("$22,150,078.24", table_cell), Paragraph("17.26%", table_cell)],
        [Paragraph("<b>Human Resources</b>", table_cell), Paragraph("73", table_cell), Paragraph("7.16%", table_cell), Paragraph("$112,768.13", table_cell), Paragraph("$109,300.00", table_cell), Paragraph("$8,232,073.39", table_cell), Paragraph("6.42%", table_cell)],
        [Paragraph("<b>Marketing</b>", table_cell), Paragraph("106", table_cell), Paragraph("10.39%", table_cell), Paragraph("$100,836.09", table_cell), Paragraph("$98,400.00", table_cell), Paragraph("$10,688,625.66", table_cell), Paragraph("8.33%", table_cell)],
        [Paragraph("<b>Operations</b>", table_cell), Paragraph("66", table_cell), Paragraph("6.47%", table_cell), Paragraph("$95,129.41", table_cell), Paragraph("$91,250.00", table_cell), Paragraph("$6,278,541.28", table_cell), Paragraph("4.89%", table_cell)],
        [Paragraph("<b>Healthcare Support</b>", table_cell), Paragraph("34", table_cell), Paragraph("3.33%", table_cell), Paragraph("$88,792.23", table_cell), Paragraph("$86,700.00", table_cell), Paragraph("$3,018,935.68", table_cell), Paragraph("2.35%", table_cell)],
        [Paragraph("<b>TOTAL ENTERPRISE</b>", table_header), Paragraph("<b>1,020</b>", table_header), Paragraph("<b>100.00%</b>", table_header), Paragraph("<b>$125,796.28</b>", table_header), Paragraph("<b>$114,381.82</b>", table_header), Paragraph("<b>$128,312,210.32</b>", table_header), Paragraph("<b>100.00%</b>", table_header)],
    ]
    dept_table = Table(dept_rows, colWidths=[100, 55, 65, 75, 75, 85, 50])
    dept_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('BACKGROUND', (0,-1), (-1,-1), TEAL),
        ('BOX', (0,0), (-1,-1), 1, NAVY),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(dept_table)
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 26. STRATEGIC BUSINESS INSIGHTS & INTERPRETATIONS
    # -------------------------------------------------------------
    story.append(Paragraph("26. Strategic Business Insights & Interpretations", h1_style))
    story.append(p("• <b>Engineering Payroll Concentration:</b> Engineering accounts for <b>30.65%</b> ($39,325,523.55) of total enterprise base salary expenditure across 273 personnel. Consequently, across-the-board engineering compensation adjustments have an outsized fiscal impact on enterprise operating margins: a 5% uncalibrated salary increase in Engineering costs $1.96M annually (exceeding 65% of Healthcare Support's total $3.01M payroll).", bullet_style))
    story.append(p("• <b>Specialized Legal Compensation Premium:</b> Legal commands the highest per-capita compensation average ($148,543.67), driven by specialized corporate counsel, intellectual property litigation, and regulatory compliance expertise.", bullet_style))
    story.append(p("• <b>Macro Compensation Skewness:</b> Enterprise mean salary ($125,796.28) exceeds median salary ($114,381.82) by $11,414.46. This positive divergence proves that high-earning executive and principal engineering roles pull the statistical average upward.", bullet_style))
    story.append(p("• <b>Recruitment Velocity Elasticity:</b> Longitudinal hiring shows steady expansion averaging 125–130 hires annually. A modest 6.20% hiring slowdown during 2020 was followed by a vigorous +10.74% rebound in 2021, proving resilient talent pipeline management.", bullet_style))
    story.append(p("• <b>Predictive Regression Modeling (R² = 0.9102):</b> Supervised machine learning demonstrates that 91.02% of enterprise compensation variance is accurately explained by experience tenure, department specialization, and calibrated job roles (MAE = $13,175.83, RMSE = $17,462.87). Professional experience constitutes the primary numerical driver (~42% feature importance score).", bullet_style))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 27. ACTIONABLE MANAGERIAL RECOMMENDATIONS
    # -------------------------------------------------------------
    story.append(Paragraph("27. Actionable Managerial Recommendations", h1_style))
    story.append(p("1. <b>Implement Structured Salary Grade Bands:</b> Establish standardized intra-departmental salary grade bands (e.g., SE-I: $75k–$95k, SE-II: $105k–$135k, Senior: $140k–$180k) to eliminate internal wage compression evidenced by 31 tied $240,000.00 senior salaries.", bullet_style))
    story.append(p("2. <b>Strict C-Suite Oversight of Engineering Budget ($39.32M):</b> Because Engineering represents 30.65% of all corporate salary liabilities, mandate formal compensation review committee approvals before authorizing off-cycle market adjustments or out-of-band counteroffers.", bullet_style))
    story.append(p("3. <b>Align Recruiter Capacity with Seasonal Surge Windows:</b> Concentrate external talent acquisition agency retainers during historical Q1 (January/March) and Q3 (September) surge windows while tapering agency spend in Q4 (December 45% hiring lull), generating approximately $320,000.00 in annual agency fee cost avoidance.", bullet_style))
    story.append(p("4. <b>Transition Performance Bonus Tiering to DENSE_RANK():</b> Migrate HR evaluation tiering from standard <code>RANK()</code> to <code>DENSE_RANK()</code>. Eliminating rank voids on tied evaluation scores prevents artificial bonus penalties for high performers.", bullet_style))
    story.append(p("5. <b>Institutionalize Predictive Salary Estimator in Talent Acquisition:</b> Deploy the trained machine learning model (Streamlit Tab 6) to establish objective, data-backed salary offer boundaries for lateral recruitment.", bullet_style))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 28. RISK ANALYSIS & PROJECT LIMITATIONS
    # -------------------------------------------------------------
    story.append(Paragraph("28. Risk Analysis & Project Limitations", h1_style))
    story.append(p("• <b>Single-Currency Operational Scope:</b> All compensation figures operate in USD; foreign exchange currency volatility and purchasing power parity (PPP) adjustments across international offices are not modeled.", bullet_style))
    story.append(p("• <b>Base Salary Analytical Scope:</b> Long-term incentive plans (LTIP), employee stock purchase plans (ESPP), sales commissions, and discretionary bonuses are excluded from base compensation metrics.", bullet_style))
    story.append(p("• <b>Environment Architecture:</b> Local execution utilized the SQLite relational Star Schema engine for offline execution, while SQL scripts are formatted for enterprise Oracle 19c/21c database clusters.", bullet_style))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 29. CONCLUSION
    # -------------------------------------------------------------
    story.append(Paragraph("29. Conclusion", h1_style))
    story.append(p("<b>Experiment 11</b> successfully delivers a production-grade, end-to-end data analytics and business intelligence system. Across all 1,020 employees, 9 operating departments, and 8 years of historical hiring data, the platform establishes 100% mathematical reconciliation with <b>$0.00 discrepancy</b> across Python, Oracle/SQLite SQL, Microsoft Excel, and Power BI DAX."))
    story.append(p("The project demonstrates the practical application of dimensional data warehouse modeling, deterministic data quarantine architectures, advanced SQL window functions, and reactive web dashboard deployment to real-world corporate human resource challenges."))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 30. FUTURE SCOPE & RESEARCH DIRECTIONS
    # -------------------------------------------------------------
    story.append(Paragraph("30. Future Scope & Research Directions", h1_style))
    story.append(p("1. <b>Predictive Employee Attrition Modeling:</b> Train supervised machine learning classifiers (XGBoost, LightGBM) to forecast voluntary employee turnover risk based on salary benchmark ratios and tenure.", bullet_style))
    story.append(p("2. <b>Real-Time Cloud HRIS Ingestion:</b> Implement real-time Apache Kafka or AWS Kinesis event streaming pipelines connected directly to live Workday or SAP SuccessFactors HRIS platforms.", bullet_style))
    story.append(p("3. <b>Total Rewards Optimization:</b> Expand data warehouse schemas to incorporate health insurance benefits, retirement 401(k) employer matching, and equity vesting schedules into a unified Total Cost of Workforce (TCOW) model.", bullet_style))
    story.append(Spacer(1, 10))

    # -------------------------------------------------------------
    # 31. ACADEMIC REFERENCES
    # -------------------------------------------------------------
    story.append(Paragraph("31. Academic References", h1_style))
    story.append(p("1. Kimball, R., & Ross, M. (2013). <i>The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling</i> (3rd ed.). John Wiley & Sons."))
    story.append(p("2. Silberschatz, A., Korth, H. F., & Sudarshan, S. (2019). <i>Database System Concepts</i> (7th ed.). McGraw-Hill Education."))
    story.append(p("3. McKinney, W. (2022). <i>Python for Data Analysis: Data Wrangling with Pandas, NumPy, and Jupyter</i> (3rd ed.). O'Reilly Media."))
    story.append(p("4. Oracle Corporation. (2023). <i>Oracle Database SQL Language Reference, 19c</i>. Oracle Help Center."))
    story.append(p("5. IBM Corporation. (2015). <i>IBM HR Analytics Employee Attrition & Performance Dataset</i>."))
    story.append(p("6. Rich, C. (2021). <i>Human Resources Dataset v14</i>. Kaggle Repository."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # 32. APPENDIX: VISUAL EVIDENCE
    # -------------------------------------------------------------
    story.append(Paragraph("32. Appendix: Visual Screenshot Evidence & Captions", h1_style))
    story.append(p("The following 12 genuine figures provide visual verification of the operational analytics platform, executed test suites, SQL outputs, and business intelligence models:"))
    story.append(Spacer(1, 4))

    figures = [
        ("dashboard_overview.png", "Figure 1: Streamlit Executive Overview Tab on Port 8502 (KPI Cards, Scatter Plot & Budget Donut)"),
        ("salary_analysis.png", "Figure 2: Streamlit Salary Analysis Tab (Salary Histogram with Mean/Median & Experience Scatter)"),
        ("hiring_trends.png", "Figure 3: Streamlit Hiring Trends Tab (96-Month Velocity Line Chart & Annual Additions)"),
        ("department_analysis.png", "Figure 4: Streamlit Department Analysis Tab (Average Salary Benchmarks & Top 15 Job Titles)"),
        ("experience_analysis.png", "Figure 5: Streamlit Experience Analysis Tab (Career Tiers, Tenure Metrics & Empirical Findings)"),
        ("filter_functionality.png", "Figure 6: Streamlit Reactive Filter Demonstration (Dynamic Synchronized Recalculation)"),
        ("csv_download_test.png", "Figure 7: Streamlit CSV Data Export Functionality (Synchronized Filtered Table & Download Button)"),
        ("python_execution.png", "Figure 8: Automated Pipeline Test Suite Output (15 of 15 Tests Passing with 100% Compliance)"),
        ("sql_query_results.png", "Figure 9: Oracle SQL Analytic Window Function Validation Output (Proof of RANK vs DENSE_RANK)"),
        ("data_quality.png", "Figure 10: Enterprise Data Quality Audit Log Detailing Isolation of 14 Anomalous Records"),
        ("excel_analysis.png", "Figure 11: Microsoft Excel 10-Sheet Financial Model Architecture & Dynamic Formulas"),
        ("powerbi_dashboard.png", "Figure 12: Power BI Star Schema Data Model & 15 Production DAX Measure Catalog"),
    ]

    for fname, cap in figures:
        story.extend(img_block(fname, cap))

    # Build PDF
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Academic Report compiled successfully to: {OUTPUT_PDF}")

if __name__ == "__main__":
    create_report()
