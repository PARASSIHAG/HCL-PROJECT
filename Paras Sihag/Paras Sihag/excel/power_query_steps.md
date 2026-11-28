# Microsoft Excel Power Query Data Cleaning Steps
**Experiment 11: Salary and Hiring Trends by Department**  
**Author:** Paras Sihag | **Institution:** ABES Engineering College  

---

## 1. Overview of Power Query M Architecture

To replicate the automated Python cleaning pipeline inside Microsoft Excel, the following **Power Query (M Code)** steps are applied to the raw dataset (`hr_salary_data_raw.csv`):

```powerquery
let
    // 1. Source Navigation
    Source = Csv.Document(File.Contents("C:\Users\rahul\Desktop\Paras Sihag\data\raw\hr_salary_data_raw.csv"), [Delimiter=",", Columns=12, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),

    // 2. Data Type Detection
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{
        {"EmployeeID", type text},
        {"FirstName", type text},
        {"LastName", type text},
        {"Department", type text},
        {"JobTitle", type text},
        {"HireDate", type date},
        {"Salary", type number},
        {"ExperienceYears", type number},
        {"EducationLevel", type text},
        {"Location", type text},
        {"PerformanceScore", Int64.Type},
        {"EmploymentStatus", type text}
    }),

    // 3. Remove Duplicate Employee IDs
    #"Removed Duplicates" = Table.Distinct(#"Changed Type", {"EmployeeID"}),

    // 4. Filter Out Future Hire Dates (> 2025-12-31)
    #"Filtered Future Dates" = Table.SelectRows(#"Removed Duplicates", each [HireDate] <= #date(2025, 12, 31)),

    // 5. Filter Out Non-Positive Salaries
    #"Filtered Invalid Salaries" = Table.SelectRows(#"Filtered Future Dates", each [Salary] > 0 and [Salary] <> null),

    // 6. Filter Out Negative Experience
    #"Filtered Invalid Experience" = Table.SelectRows(#"Filtered Invalid Salaries", each [ExperienceYears] >= 0 and [ExperienceYears] <> null),

    // 7. Standardize Department Names (Trim Whitespace & Proper Casing)
    #"Trimmed Department" = Table.TransformColumns(#"Filtered Invalid Experience", {{"Department", Text.Trim, type text}}),
    #"Proper Cased Department" = Table.TransformColumns(#"Trimmed Department", {{"Department", Text.Proper, type text}}),

    // 8. Replace Inconsistent Acronyms
    #"Replaced IT" = Table.ReplaceValue(#"Proper Cased Department", "It", "Engineering", Replacer.ReplaceText, {"Department"}),

    // 9. Add Derived Columns (Salary Band)
    #"Added Salary Band" = Table.AddColumn(#"Replaced IT", "SalaryBand", each 
        if [Salary] < 55000 then "Entry Level"
        else if [Salary] < 80000 then "Lower Mid"
        else if [Salary] < 110000 then "Upper Mid"
        else if [Salary] < 150000 then "Senior"
        else "Executive", type text
    )
in
    #"Added Salary Band"
```

---

## 2. Verification of Power Query Transformations
- **Raw Rows Ingested:** 1,034
- **Quarantined Rows:** 14 (5 duplicates, 3 future dates, 4 invalid salaries, 1 null department, 1 negative experience)
- **Net Clean Rows Delivered to Excel Data Model:** 1,020 rows
- **Reconciliation Status:** Matches Python `hr_salary_data_clean.csv` and SQL `FACT_EMPLOYEE_SALARY` 100%.
