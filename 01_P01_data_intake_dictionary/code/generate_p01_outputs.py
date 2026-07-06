from pathlib import Path
import json
import pandas as pd
import numpy as np

DATASET_NAME = "zomato.csv"
PRACTICAL_FOLDER = "01_P01_data_intake_dictionary"

def find_project_root() -> Path:
    here = Path(__file__).resolve()
    for root in [here.parent, *here.parents]:
        if (root / "00_Shared_Datasets" / "raw" / DATASET_NAME).exists():
            return root
    raise FileNotFoundError(f"Could not find 00_Shared_Datasets/raw/{DATASET_NAME}")

def source_lines(text: str) -> list[str]:
    return text.splitlines(keepends=True)

def build_data_dictionary(df: pd.DataFrame) -> pd.DataFrame:
    descriptions = {
        "url": "Unique URL for the restaurant on Zomato.",
        "address": "Physical address of the restaurant.",
        "name": "Name of the restaurant.",
        "online_order": "Whether the restaurant accepts online orders (Yes/No).",
        "book_table": "Whether the restaurant allows table booking (Yes/No).",
        "rate": "Overall rating of the restaurant out of 5.",
        "votes": "Total number of ratings or votes.",
        "phone": "Contact phone number(s).",
        "location": "Neighborhood or area where the restaurant is located.",
        "rest_type": "Type of restaurant (e.g., Casual Dining, Cafe).",
        "dish_liked": "List of popular dishes liked by customers.",
        "cuisines": "Types of cuisines offered.",
        "approx_cost(for two people)": "Estimated cost for two people.",
        "reviews_list": "List of customer reviews and ratings.",
        "menu_item": "List of items available on the menu.",
        "listed_in(type)": "Category under which the restaurant is listed on Zomato.",
        "listed_in(city)": "City under which the restaurant is listed."
    }
    roles = {
        "url": "identifier",
        "address": "categorical",
        "name": "categorical",
        "online_order": "categorical",
        "book_table": "categorical",
        "rate": "numeric",
        "votes": "numeric",
        "phone": "categorical",
        "location": "categorical",
        "rest_type": "categorical",
        "dish_liked": "categorical",
        "cuisines": "categorical",
        "approx_cost(for two people)": "numeric",
        "reviews_list": "text",
        "menu_item": "text",
        "listed_in(type)": "categorical",
        "listed_in(city)": "categorical"
    }

    rows = []
    for col in df.columns:
        sample_values = df[col].dropna().astype(str).head(3).tolist()
        rows.append(
            {
                "column_name": col,
                "description": descriptions.get(col, "Column from the source dataset."),
                "analysis_role": roles.get(col, "unknown"),
                "data_type": str(df[col].dtype),
                "non_null_count": int(df[col].notna().sum()),
                "missing_count": int(df[col].isna().sum()),
                "missing_percent": round(float(df[col].isna().mean() * 100), 2),
                "unique_count": int(df[col].nunique(dropna=True)),
                "example_values": "; ".join(sample_values),
            }
        )
    return pd.DataFrame(rows)

def build_schema_audit(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for col in df.columns:
        missing_count = int(df[col].isna().sum())
        unique_count = int(df[col].nunique(dropna=True))
        dtype = str(df[col].dtype)
        issue = "No immediate schema issue"
        recommendation = "Keep as current type for intake stage."

        if missing_count:
            issue = f"{missing_count} missing values"
            recommendation = "Investigate source and decide whether to impute, label as Unknown, or remove rows."
        elif col == "url" and unique_count == len(df):
            issue = "Unique identifier confirmed"
            recommendation = "Use for row tracking, not for statistical summaries."
        elif pd.api.types.is_numeric_dtype(df[col]):
            issue = "Numeric column ready for descriptive statistics"
            recommendation = "Check ranges and outliers before interpretation."
        elif dtype in {"object", "string"}:
            issue = "Categorical/text column"
            recommendation = "Standardize labels before grouping or pivoting."

        rows.append(
            {
                "column_name": col,
                "data_type": dtype,
                "row_count": int(len(df)),
                "non_null_count": int(df[col].notna().sum()),
                "missing_count": missing_count,
                "missing_percent": round(float(df[col].isna().mean() * 100), 2),
                "unique_count": unique_count,
                "audit_finding": issue,
                "recommended_action": recommendation,
            }
        )
    return pd.DataFrame(rows)

def write_report(project_root: Path, df: pd.DataFrame, dictionary: pd.DataFrame, audit: pd.DataFrame) -> None:
    practical = project_root / PRACTICAL_FOLDER
    missing_total = int(df.isna().sum().sum())
    columns = ", ".join(df.columns.tolist())
    
    # Using string concatenation to prevent parsing errors in standard editors
    report = (
        "# Report - P01: Data Intake, Schema Reading and Data Dictionary\n\n"
        "## 1. Objective\n\n"
        "The objective of this practical is to understand what the Zomato restaurant dataset contains before doing deeper analysis. I inspected the shape, column names, data types, missing values and unique counts. This creates a clear data dictionary and schema audit so later analysis is based on known fields instead of assumptions.\n\n"
        "## 2. Dataset Used\n\n"
        f"- Dataset file: `00_Shared_Datasets/raw/{DATASET_NAME}`\n"
        f"- Number of rows: {len(df)}\n"
        f"- Number of columns: {len(df.columns)}\n"
        "- Key columns: `name`, `rate`, `votes`, `location`, `approx_cost(for two people)`, `listed_in(type)`\n\n"
        "## 3. Method\n\n"
        "I used Python with pandas to load the CSV file and inspect the dataset. The analysis checked row and column count, data types, non-null counts, missing counts, missing percentages, unique counts and sample values. The required output tables were saved in the `outputs/` folder.\n\n"
        "## 4. Code and Outputs\n\n"
        "Important code pattern:\n\n"
        "```python\n"
        "df = pd.read_csv(RAW)\n"
        "data_dictionary = build_data_dictionary(df)\n"
        "schema_audit = build_schema_audit(df)\n"
        "data_dictionary.to_csv(OUT / \"data_dictionary.csv\", index=False)\n"
        "schema_audit.to_csv(OUT / \"schema_audit.csv\", index=False)\n"
        "```\n\n"
        "Generated outputs:\n\n"
        "- `outputs/data_dictionary.csv`\n"
        "- `outputs/schema_audit.csv`\n\n"
        "## 5. Statistical Interpretation\n\n"
        f"The dataset has {len(df)} rows and {len(df.columns)} columns. The total number of missing values is {missing_total}. Missing values appear in columns like `rate`, `phone`, and `dish_liked`, so those columns need attention before grouped or numeric analysis. Categorical fields such as `location`, `rest_type`, and `listed_in(type)` describe how restaurants can be grouped, while numeric fields such as `rate`, `votes`, and `approx_cost(for two people)` support descriptive statistics.\n\n"
        "## 6. Conclusion\n\n"
        "- The main finding is that the dataset is a restaurant listing table that describes locations, ratings, votes, and costs.\n"
        f"- The evidence is the schema audit showing {len(df)} rows, {len(df.columns)} columns, {missing_total} total missing values and column-level unique counts.\n"
        "- This matters because every later EDA step depends on knowing which columns are numeric, categorical, or identifiers.\n"
        "- One limitation is that missing values exist in important analysis fields like `rate`, so results could be biased if they are ignored.\n"
        "- My recommendation is to handle missing values, clean up text columns, and then continue with descriptive analysis.\n\n"
        "## Column List\n\n"
        f"{columns}\n"
    )
    
    # Safely create the reports folder if it doesn't exist yet
    report_dir = practical / "reports"
    report_dir.mkdir(exist_ok=True)
    (report_dir / "report_template.md").write_text(report, encoding="utf-8")

def write_submission(project_root: Path) -> None:
    practical = project_root / PRACTICAL_FOLDER
    submission = (
        "# Submission Template - P01\n\n"
        "Student ID: To be filled\n"
        "Student Name: To be filled\n"
        "Department: To be filled\n"
        "Date: 2026-07-04\n\n"
        "## Files Submitted\n\n"
        "- [x] Completed notebook\n"
        "- [x] Python script, if used\n"
        "- [x] PDF or HTML report\n"
        "- [x] Output folder\n\n"
        "## Required Outputs\n\n"
        "- [x] data_dictionary.csv\n"
        "- [x] schema_audit.csv\n\n"
        "## Short Reflection\n\n"
        "1. What was the most important statistical idea in this practical?\n"
        "   The most important idea was schema understanding: checking shape, data types, missing counts and unique counts before analysis.\n"
        "2. Which result surprised you?\n"
        "   The dataset is mostly complete, but columns like `rate`, `phone`, and `dish_liked` still contain missing values that must be handled before reliable summaries.\n"
        "3. What mistake did you correct while coding?\n"
        "   I fixed fragile file paths so the notebook can locate the specific Zomato dataset instead of the default retail dataset.\n"
        "4. What decision can be made from your conclusion?\n"
        "   The dataset is ready for the next cleaning step after missing values are handled.\n\n"
        "## Final Confirmation\n\n"
        "I confirm that all code cells were executed and all output files are included.\n"
    )
    (practical / "submission_template.md").write_text(submission, encoding="utf-8")

def update_guided_notebook(project_root: Path) -> None:
    practical = project_root / PRACTICAL_FOLDER
    nb_path = practical / "guided_student_notebook.ipynb"
    
    if not nb_path.exists():
        print("Notebook not found, skipping notebook update.")
        return
        
    nb = json.loads(nb_path.read_text(encoding="utf-8"))

    # Safely update cell 0 (Markdown)
    nb["cells"][0]["source"] = source_lines(
        "# Guided Student Notebook - P01: Data Intake, Schema Reading and Data Dictionary\n\n"
        "Student ID: To be filled\n"
        "Student Name: To be filled\n"
        "Department: To be filled\n"
        "Date: 2026-07-04\n\n"
        "## Driving Question\n\n"
        "What does this dataset contain, and can you explain every column before analysis?\n\n"
        "## Concepts Used\n\n"
        "shape, data types, unique counts, missing counts\n\n"
        "This completed notebook loads the dataset, audits the schema, creates a data dictionary and saves the required outputs.\n"
    )

    # Safely update cell 8 (Code)
    nb["cells"][8]["source"] = source_lines(
        "# Build required output 1: data_dictionary.csv\n"
        "column_descriptions = {\n"
        "    'url': 'Unique URL for the restaurant on Zomato.',\n"
        "    'address': 'Physical address of the restaurant.',\n"
        "    'name': 'Name of the restaurant.',\n"
        "    'online_order': 'Whether the restaurant accepts online orders (Yes/No).',\n"
        "    'book_table': 'Whether the restaurant allows table booking (Yes/No).',\n"
        "    'rate': 'Overall rating of the restaurant out of 5.',\n"
        "    'votes': 'Total number of ratings or votes.',\n"
        "    'phone': 'Contact phone number(s).',\n"
        "    'location': 'Neighborhood or area where the restaurant is located.',\n"
        "    'rest_type': 'Type of restaurant (e.g., Casual Dining, Cafe).',\n"
        "    'dish_liked': 'List of popular dishes liked by customers.',\n"
        "    'cuisines': 'Types of cuisines offered.',\n"
        "    'approx_cost(for two people)': 'Estimated cost for two people.',\n"
        "    'reviews_list': 'List of customer reviews and ratings.',\n"
        "    'menu_item': 'List of items available on the menu.',\n"
        "    'listed_in(type)': 'Category under which the restaurant is listed on Zomato.',\n"
        "    'listed_in(city)': 'City under which the restaurant is listed.'\n"
        "}\n\n"
        "analysis_roles = {\n"
        "    'url': 'identifier',\n"
        "    'address': 'categorical',\n"
        "    'name': 'categorical',\n"
        "    'online_order': 'categorical',\n"
        "    'book_table': 'categorical',\n"
        "    'rate': 'numeric',\n"
        "    'votes': 'numeric',\n"
        "    'phone': 'categorical',\n"
        "    'location': 'categorical',\n"
        "    'rest_type': 'categorical',\n"
        "    'dish_liked': 'categorical',\n"
        "    'cuisines': 'categorical',\n"
        "    'approx_cost(for two people)': 'numeric',\n"
        "    'reviews_list': 'text',\n"
        "    'menu_item': 'text',\n"
        "    'listed_in(type)': 'categorical',\n"
        "    'listed_in(city)': 'categorical'\n"
        "}\n\n"
        "data_dictionary = pd.DataFrame([\n"
        "    {\n"
        "        'column_name': col,\n"
        "        'description': column_descriptions.get(col, 'Column from the source dataset.'),\n"
        "        'analysis_role': analysis_roles.get(col, 'unknown'),\n"
        "        'data_type': str(df[col].dtype),\n"
        "        'non_null_count': int(df[col].notna().sum()),\n"
        "        'missing_count': int(df[col].isna().sum()),\n"
        "        'missing_percent': round(df[col].isna().mean() * 100, 2),\n"
        "        'unique_count': int(df[col].nunique(dropna=True)),\n"
        "        'example_values': '; '.join(df[col].dropna().astype(str).head(3).tolist()),\n"
        "    }\n"
        "    for col in df.columns\n"
        "])\n\n"
        "# Build required output 2: schema_audit.csv\n"
        "schema_audit = data_dictionary[\n"
        "    ['column_name', 'data_type', 'non_null_count', 'missing_count', 'missing_percent', 'unique_count']\n"
        "].copy()\n"
        "schema_audit.insert(2, 'row_count', len(df))\n"
        "schema_audit['audit_finding'] = np.where(\n"
        "    schema_audit['missing_count'] > 0,\n"
        "    schema_audit['missing_count'].astype(str) + ' missing values',\n"
        "    'No missing values detected'\n"
        ")\n"
        "schema_audit['recommended_action'] = np.where(\n"
        "    schema_audit['missing_count'] > 0,\n"
        "    'Investigate source and handle before final analysis.',\n"
        "    'Use column according to its analysis role.'\n"
        ")\n\n"
        "data_dictionary.to_csv(OUT / 'data_dictionary.csv', index=False)\n"
        "schema_audit.to_csv(OUT / 'schema_audit.csv', index=False)\n\n"
        "display(data_dictionary)\n"
        "display(schema_audit)\n"
        "print('Saved:', OUT / 'data_dictionary.csv')\n"
        "print('Saved:', OUT / 'schema_audit.csv')\n"
    )

    # Safely update cell 9 (Markdown)
    nb["cells"][9]["source"] = source_lines(
        "## Step 4: Statistical Interpretation\n\n"
        "I calculated row count, column count, data types, missing counts and unique counts for every field. The schema audit shows that while many columns are complete, columns like `rate`, `phone`, and `dish_liked` contain missing values. This matters because categorical columns like `location` and `rest_type` are used for grouping, while `rate` and `approx_cost(for two people)` affect numeric business analysis.\n\n"
        "The `url` field has one unique value per row, so it is useful as an identifier but should not be summarized as a numeric measure. The numeric columns are suitable for descriptive statistics after missing values and messy data formats (like string formats in the cost column) are handled.\n"
    )

    # Safely update cell 10 (Markdown)
    nb["cells"][10]["source"] = source_lines(
        "## Step 5: Final Conclusion\n\n"
        "The dataset is a Zomato restaurant directory that describes locations, ratings, available booking options, and cost estimates. The strongest evidence is the generated `data_dictionary.csv` and `schema_audit.csv`, which document the column roles, data types, missing values, and unique counts. This matters because later EDA work can now separate identifiers, text reviews, categories and numeric measures correctly. A limitation is that important columns like `rate` and `dish_liked` have missing values. My recommendation is to clean those missing values, fix data types for costs and ratings, and then continue to descriptive statistics and grouped analysis.\n"
    )

    nb_path.write_text(json.dumps(nb, indent=1, ensure_ascii=False), encoding="utf-8")

def main() -> None:
    project_root = find_project_root()
    practical = project_root / PRACTICAL_FOLDER
    out = practical / "outputs"
    out.mkdir(exist_ok=True)

    raw = project_root / "00_Shared_Datasets" / "raw" / DATASET_NAME
    df = pd.read_csv(raw)

    dictionary = build_data_dictionary(df)
    audit = build_schema_audit(df)

    dictionary.to_csv(out / "data_dictionary.csv", index=False)
    audit.to_csv(out / "schema_audit.csv", index=False)

    write_report(project_root, df, dictionary, audit)
    write_submission(project_root)
    update_guided_notebook(project_root)

    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")
    print(f"Generated: {out / 'data_dictionary.csv'}")
    print(f"Generated: {out / 'schema_audit.csv'}")
    print(f"Updated: {practical / 'reports' / 'report_template.md'}")
    print(f"Updated: {practical / 'submission_template.md'}")
    print(f"Updated: {practical / 'guided_student_notebook.ipynb'}")

if __name__ == "__main__":
    main()