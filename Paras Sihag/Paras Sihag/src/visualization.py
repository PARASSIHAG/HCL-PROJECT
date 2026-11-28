"""
Visualization Engine.
Generates 12+ enterprise-grade, high-resolution charts in reports/charts/
adhering to professional corporate HR analytics theme:
(Navy, Slate, Teal, Coral, Gold, Charcoal).
Developer: Paras Sihag | ABES Engineering College
"""

import os
import tempfile
os.environ["MPLCONFIGDIR"] = tempfile.gettempdir()

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from src.config import CLEAN_CSV_PATH, CHARTS_DIR

# Professional Theme Configuration
PALETTE = ["#1B365D", "#008080", "#E06D53", "#4A777A", "#2B547E", "#E6A15C", "#8B5F65", "#3B7A57", "#6C5B7B"]
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Helvetica"]
plt.rcParams["axes.edgecolor"] = "#CCCCCC"
plt.rcParams["axes.linewidth"] = 0.8

def generate_all_charts(clean_path=CLEAN_CSV_PATH):
    """
    Generates all 12 mandatory analytical charts.
    """
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(clean_path)
    df["HireDate"] = pd.to_datetime(df["HireDate"])
    df["HireYear"] = df["HireDate"].dt.year
    df["HireMonth"] = df["HireDate"].dt.month
    df["HireYearMonth"] = df["HireDate"].dt.strftime("%Y-%m")

    # Helper function for salary bands
    def get_band(s):
        if s < 55000: return "Entry Level"
        if s < 80000: return "Lower Mid"
        if s < 110000: return "Upper Mid"
        if s < 150000: return "Senior"
        return "Executive"
    df["SalaryBand"] = df["Salary"].apply(get_band)

    chart_paths = []

    # -------------------------------------------------------------------------
    # Chart 1: Average Salary by Department
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6))
    dept_avg = df.groupby("Department")["Salary"].mean().sort_values(ascending=False).reset_index()
    bars = sns.barplot(data=dept_avg, x="Salary", y="Department", hue="Department", palette="Blues_r", legend=False, ax=ax)
    ax.set_title("Average Annual Salary by Department", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Average Base Salary ($)", fontsize=11)
    ax.set_ylabel("Department", fontsize=11)
    for p in bars.patches:
        width = p.get_width()
        ax.annotate(f"${width:,.0f}", (width, p.get_y() + p.get_height() / 2.),
                    ha="left", va="center", xytext=(6, 0), textcoords="offset points", fontsize=9, fontweight="bold")
    ax.set_xlim(0, dept_avg["Salary"].max() * 1.15)
    sns.despine(top=True, right=True)
    plt.tight_layout()
    c1 = CHARTS_DIR / "chart_01_avg_salary_by_dept.png"
    plt.savefig(c1, dpi=300)
    plt.close()
    chart_paths.append(c1)

    # -------------------------------------------------------------------------
    # Chart 2: Employee Count by Department
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6))
    dept_cnt = df["Department"].value_counts().reset_index()
    dept_cnt.columns = ["Department", "Headcount"]
    bars = sns.barplot(data=dept_cnt, x="Department", y="Headcount", hue="Department", palette="crest", legend=False, ax=ax)
    ax.set_title("Active Employee Headcount Distribution by Department", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Department", fontsize=11)
    ax.set_ylabel("Number of Employees", fontsize=11)
    plt.xticks(rotation=35, ha="right")
    for p in bars.patches:
        height = p.get_height()
        ax.annotate(f"{int(height)}", (p.get_x() + p.get_width() / 2., height),
                    ha="center", va="bottom", xytext=(0, 4), textcoords="offset points", fontsize=9, fontweight="bold")
    ax.set_ylim(0, dept_cnt["Headcount"].max() * 1.12)
    sns.despine(top=True, right=True)
    plt.tight_layout()
    c2 = CHARTS_DIR / "chart_02_employee_count_by_dept.png"
    plt.savefig(c2, dpi=300)
    plt.close()
    chart_paths.append(c2)

    # -------------------------------------------------------------------------
    # Chart 3: Monthly Hiring Trend
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(12, 5))
    monthly_hires = df.groupby("HireYearMonth")["EmployeeID"].count().reset_index()
    ax.plot(monthly_hires["HireYearMonth"], monthly_hires["EmployeeID"], color="#1B365D", marker="o", markersize=3, linewidth=1.5)
    ax.set_title("Monthly Recruitment Velocity (2018 - 2025)", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Year-Month", fontsize=11)
    ax.set_ylabel("Employees Onboarded", fontsize=11)
    ticks_idx = np.arange(0, len(monthly_hires), 6)
    ax.set_xticks(ticks_idx)
    ax.set_xticklabels(monthly_hires["HireYearMonth"].iloc[ticks_idx], rotation=45, ha="right")
    ax.grid(True, linestyle="--", alpha=0.5)
    sns.despine(top=True, right=True)
    plt.tight_layout()
    c3 = CHARTS_DIR / "chart_03_monthly_hiring_trend.png"
    plt.savefig(c3, dpi=300)
    plt.close()
    chart_paths.append(c3)

    # -------------------------------------------------------------------------
    # Chart 4: Yearly Hiring Trend
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 5))
    yearly = df["HireYear"].value_counts().sort_index().reset_index()
    yearly.columns = ["Year", "Hires"]
    bars = sns.barplot(data=yearly, x="Year", y="Hires", hue="Year", palette="Blues_r", legend=False, ax=ax)
    ax.set_title("Annual Organizational Hiring Trajectory (2018 - 2025)", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Calendar Year", fontsize=11)
    ax.set_ylabel("Total Hires", fontsize=11)
    for p in bars.patches:
        height = p.get_height()
        ax.annotate(f"{int(height)}", (p.get_x() + p.get_width() / 2., height),
                    ha="center", va="bottom", xytext=(0, 4), textcoords="offset points", fontsize=9, fontweight="bold")
    ax.set_ylim(0, yearly["Hires"].max() * 1.15)
    sns.despine(top=True, right=True)
    plt.tight_layout()
    c4 = CHARTS_DIR / "chart_04_yearly_hiring_trend.png"
    plt.savefig(c4, dpi=300)
    plt.close()
    chart_paths.append(c4)

    # -------------------------------------------------------------------------
    # Chart 5: Salary Distribution Histogram with KDE
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.histplot(df["Salary"], kde=True, color="#008080", bins=30, ax=ax, line_kws={"linewidth": 2})
    ax.axvline(df["Salary"].mean(), color="#E06D53", linestyle="--", linewidth=2, label=f"Mean: ${df['Salary'].mean():,.0f}")
    ax.axvline(df["Salary"].median(), color="#1B365D", linestyle=":", linewidth=2, label=f"Median: ${df['Salary'].median():,.0f}")
    ax.set_title("Enterprise Base Salary Distribution & Kernel Density Estimation", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Base Annual Salary ($)", fontsize=11)
    ax.set_ylabel("Employee Frequency", fontsize=11)
    ax.legend(frameon=True)
    sns.despine(top=True, right=True)
    plt.tight_layout()
    c5 = CHARTS_DIR / "chart_05_salary_distribution_hist.png"
    plt.savefig(c5, dpi=300)
    plt.close()
    chart_paths.append(c5)

    # -------------------------------------------------------------------------
    # Chart 6: Top 15 Job Titles by Average Salary
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(11, 7))
    top_jobs = df.groupby("JobTitle")["Salary"].mean().sort_values(ascending=False).head(15).reset_index()
    bars = sns.barplot(data=top_jobs, x="Salary", y="JobTitle", hue="JobTitle", palette="viridis", legend=False, ax=ax)
    ax.set_title("Top 15 Highest-Compensated Job Titles (Average Salary)", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Average Salary ($)", fontsize=11)
    ax.set_ylabel("Job Role", fontsize=11)
    for p in bars.patches:
        width = p.get_width()
        ax.annotate(f"${width:,.0f}", (width, p.get_y() + p.get_height() / 2.),
                    ha="left", va="center", xytext=(6, 0), textcoords="offset points", fontsize=8.5, fontweight="bold")
    ax.set_xlim(0, top_jobs["Salary"].max() * 1.15)
    sns.despine(top=True, right=True)
    plt.tight_layout()
    c6 = CHARTS_DIR / "chart_06_salary_by_job_title.png"
    plt.savefig(c6, dpi=300)
    plt.close()
    chart_paths.append(c6)

    # -------------------------------------------------------------------------
    # Chart 7: Salary vs Experience Scatter with Regression Trend
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.regplot(data=df, x="ExperienceYears", y="Salary",
                scatter_kws={"alpha": 0.45, "color": "#1B365D", "s": 30},
                line_kws={"color": "#E06D53", "linewidth": 2.5}, ax=ax)
    corr = df["ExperienceYears"].corr(df["Salary"])
    ax.set_title(f"Annual Salary vs. Industry Experience (Pearson r = {corr:.2f})", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Experience in Years", fontsize=11)
    ax.set_ylabel("Base Annual Salary ($)", fontsize=11)
    sns.despine(top=True, right=True)
    plt.tight_layout()
    c7 = CHARTS_DIR / "chart_07_salary_vs_experience_scatter.png"
    plt.savefig(c7, dpi=300)
    plt.close()
    chart_paths.append(c7)

    # -------------------------------------------------------------------------
    # Chart 8: Department Salary Expenditure Share (Donut Chart)
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(8, 8))
    dept_exp = df.groupby("Department")["Salary"].sum().sort_values(ascending=False)
    wedges, texts, autotexts = ax.pie(
        dept_exp, labels=dept_exp.index, autopct="%1.1f%%",
        startangle=140, colors=sns.color_palette("Blues_r", len(dept_exp)),
        pctdistance=0.8, textprops={"fontsize": 9}
    )
    centre_circle = plt.Circle((0,0), 0.60, fc='white')
    fig.gca().add_artist(centre_circle)
    ax.set_title("Departmental Share of Total Enterprise Payroll Budget", fontsize=14, fontweight="bold", pad=15)
    plt.tight_layout()
    c8 = CHARTS_DIR / "chart_08_dept_salary_expenditure_donut.png"
    plt.savefig(c8, dpi=300)
    plt.close()
    chart_paths.append(c8)

    # -------------------------------------------------------------------------
    # Chart 9: Salary Band Distribution
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 5))
    band_order = ["Entry Level", "Lower Mid", "Upper Mid", "Senior", "Executive"]
    band_counts = df["SalaryBand"].value_counts().reindex(band_order).reset_index()
    band_counts.columns = ["Band", "Count"]
    bars = sns.barplot(data=band_counts, x="Band", y="Count", hue="Band", palette="crest", legend=False, ax=ax)
    ax.set_title("Workforce Distribution Across Categorical Compensation Bands", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Salary Band Category", fontsize=11)
    ax.set_ylabel("Employee Count", fontsize=11)
    for p in bars.patches:
        height = p.get_height()
        ax.annotate(f"{int(height)}", (p.get_x() + p.get_width() / 2., height),
                    ha="center", va="bottom", xytext=(0, 4), textcoords="offset points", fontsize=9, fontweight="bold")
    ax.set_ylim(0, band_counts["Count"].max() * 1.15)
    sns.despine(top=True, right=True)
    plt.tight_layout()
    c9 = CHARTS_DIR / "chart_09_salary_band_distribution.png"
    plt.savefig(c9, dpi=300)
    plt.close()
    chart_paths.append(c9)

    # -------------------------------------------------------------------------
    # Chart 10: Department Hiring by Year Heatmap
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(11, 6))
    dept_year = pd.crosstab(df["Department"], df["HireYear"])
    sns.heatmap(dept_year, annot=True, fmt="d", cmap="YlGnBu", cbar_kws={'label': 'Hires Count'}, ax=ax)
    ax.set_title("Departmental Recruitment Heatmap by Year (2018 - 2025)", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Calendar Year", fontsize=11)
    ax.set_ylabel("Department", fontsize=11)
    plt.tight_layout()
    c10 = CHARTS_DIR / "chart_10_hiring_trend_by_department.png"
    plt.savefig(c10, dpi=300)
    plt.close()
    chart_paths.append(c10)

    # -------------------------------------------------------------------------
    # Chart 11: Top 10 Highest-Paid Employees Overall
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6))
    top10 = df.sort_values(by="Salary", ascending=False).head(10).copy()
    top10["DisplayLabel"] = top10["EmployeeID"] + " - " + top10["JobTitle"]
    bars = sns.barplot(data=top10, x="Salary", y="DisplayLabel", hue="DisplayLabel", palette="mako", legend=False, ax=ax)
    ax.set_title("Top 10 Highest-Paid Employees Across Enterprise", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Base Salary ($)", fontsize=11)
    ax.set_ylabel("Employee & Role", fontsize=11)
    for p in bars.patches:
        width = p.get_width()
        ax.annotate(f"${width:,.0f}", (width, p.get_y() + p.get_height() / 2.),
                    ha="left", va="center", xytext=(6, 0), textcoords="offset points", fontsize=8.5, fontweight="bold")
    ax.set_xlim(0, top10["Salary"].max() * 1.15)
    sns.despine(top=True, right=True)
    plt.tight_layout()
    c11 = CHARTS_DIR / "chart_11_top10_highest_paid_employees.png"
    plt.savefig(c11, dpi=300)
    plt.close()
    chart_paths.append(c11)

    # -------------------------------------------------------------------------
    # Chart 12: Department Salary Ranking Comparison (Avg Salary vs Budget Rank)
    # -------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6))
    dept_rank_df = df.groupby("Department").agg(
        AvgSalary=("Salary", "mean"),
        TotalPayroll=("Salary", "sum")
    ).reset_index()
    dept_rank_df["SalaryRank"] = dept_rank_df["AvgSalary"].rank(ascending=False).astype(int)
    dept_rank_df["BudgetRank"] = dept_rank_df["TotalPayroll"].rank(ascending=False).astype(int)
    dept_rank_df.sort_values(by="SalaryRank", inplace=True)

    x = np.arange(len(dept_rank_df))
    width = 0.35
    ax.bar(x - width/2, dept_rank_df["SalaryRank"], width, label="Avg Salary Rank (1=Highest)", color="#1B365D")
    ax.bar(x + width/2, dept_rank_df["BudgetRank"], width, label="Total Budget Rank (1=Highest)", color="#E06D53")
    ax.set_title("Department Rank Comparison: Average Wage vs Total Budget", fontsize=14, fontweight="bold", pad=15)
    ax.set_xticks(x)
    ax.set_xticklabels(dept_rank_df["Department"], rotation=35, ha="right")
    ax.set_ylabel("Rank Position", fontsize=11)
    ax.invert_yaxis()
    ax.legend(frameon=True)
    sns.despine(top=True, right=True)
    plt.tight_layout()
    c12 = CHARTS_DIR / "chart_12_dept_salary_ranking_comparison.png"
    plt.savefig(c12, dpi=300)
    plt.close()
    chart_paths.append(c12)

    print(f"[VISUALIZATION] Successfully rendered and saved {len(chart_paths)} charts to: {CHARTS_DIR}")
    return chart_paths

if __name__ == "__main__":
    generate_all_charts()
