import json
from pathlib import Path

nb_path = Path("notebooks/06_final_analysis.ipynb")
with open(nb_path, "r", encoding="utf-8") as f:
    nb = json.load(f)

for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        src = "".join(cell["source"])
        # Fix raw broken print newlines
        src = src.replace('print("\n--- Missing Value Count per Column ---")', 'print("\\n--- Missing Value Count per Column ---")')
        src = src.replace('print(f"\nDuplicate Employee ID Count: {dup_count}")', 'print(f"\\nDuplicate Employee ID Count: {dup_count}")')
        # Fix Seaborn 'Teal' invalid palette
        src = src.replace("palette='Teal'", "palette='crest', hue='Department', legend=False")
        src = src.replace("palette='Blues_r'", "palette='crest', hue='Department', legend=False")
        # Ensure %matplotlib inline and get_ipython are handled safely
        safe_ipython_block = """try:
    get_ipython().run_line_magic('matplotlib', 'inline')
except Exception:
    pass

try:
    is_colab = 'google.colab' in str(get_ipython())
except Exception:
    is_colab = False

if is_colab:
    print("Running in Google Colab environment.")
    DATA_PATH = "hr_salary_data_raw.csv"
else:
    BASE_DIR = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
    DATA_PATH = BASE_DIR / "data" / "raw" / "hr_salary_data_raw.csv"
    CLEAN_PATH = BASE_DIR / "data" / "clean" / "hr_salary_data_clean.csv"
"""
        if "if 'google.colab'" in src or "get_ipython()" in src:
            # Replace the environment detection block
            import re
            pattern = re.compile(r"try:.*?CLEAN_PATH = .*?hr_salary_data_clean\.csv\"", re.DOTALL)
            if pattern.search(src):
                src = pattern.sub(safe_ipython_block.strip(), src)
            else:
                pattern2 = re.compile(r"if 'google\.colab'.*?CLEAN_PATH = .*?hr_salary_data_clean\.csv\"", re.DOTALL)
                src = pattern2.sub(safe_ipython_block.strip(), src)

        # Split back to lines
        cell["source"] = [line + "\n" for line in src.splitlines()]

with open(nb_path, "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=2)

print("Notebook 06 successfully updated with safe Colab/Jupyter detection!")
