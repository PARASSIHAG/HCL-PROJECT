import openpyxl
import json
from pathlib import Path

# Audit Excel
excel_path = Path("excel/analysis_workbook.xlsx")
wb = openpyxl.load_workbook(excel_path, data_only=False)
print("="*60)
print("EXCEL WORKBOOK AUDIT")
print("="*60)
print(f"Total Sheets: {len(wb.sheetnames)}")
for name in wb.sheetnames:
    ws = wb[name]
    formula_count = sum(1 for row in ws.iter_rows(values_only=True) for cell in row if str(cell).startswith('='))
    print(f"Sheet: {name:<25} | Rows: {ws.max_row:<5} | Cols: {ws.max_column:<3} | Formulas: {formula_count}")

# Audit Notebooks
print("\n"+"="*60)
print("JUPYTER NOTEBOOKS AUDIT")
print("="*60)
nb_dir = Path("notebooks")
notebooks = sorted(list(nb_dir.glob("*.ipynb")))
print(f"Found {len(notebooks)} notebooks in {nb_dir}:")
for nb in notebooks:
    with open(nb, "r", encoding="utf-8") as f:
        nb_json = json.load(f)
    cells = nb_json.get("cells", [])
    code_cells = sum(1 for c in cells if c.get("cell_type") == "code")
    md_cells = sum(1 for c in cells if c.get("cell_type") == "markdown")
    print(f"{nb.name:<32} | Total: {len(cells):<3} | Code: {code_cells:<3} | Markdown: {md_cells:<3}")

# Audit Power BI
print("\n"+"="*60)
print("POWER BI DELIVERABLES AUDIT")
print("="*60)
pbi_dir = Path("powerbi")
for p in sorted(pbi_dir.glob("*.md")):
    with open(p, "r", encoding="utf-8") as f:
        content = f.read()
    print(f"{p.name:<25} | Size: {len(content):<6} chars | Lines: {len(content.splitlines())}")

shots = list((pbi_dir / "screenshots").glob("*.png"))
print(f"Power BI chart captures: {len(shots)} PNG files.")
