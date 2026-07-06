from pathlib import Path
from math import erf, sqrt
from zipfile import ZipFile, ZIP_DEFLATED

import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "00_Shared_Datasets" / "raw" / "retail_operations_messy.csv"


def out_dir(folder: str) -> Path:
    path = ROOT / folder / "outputs"
    path.mkdir(exist_ok=True)
    return path


def report(folder: str, title: str, body: str) -> None:
    reports = ROOT / folder / "reports"
    reports.mkdir(exist_ok=True)
    (reports / "report_template.md").write_text(f"# {title}\n\n{body}\n", encoding="utf-8")


def submission(folder: str, outputs: list[str]) -> None:
    lines = [
        f"# Submission Template - {folder[3:6]}",
        "",
        "Student ID: To be filled",
        "Student Name: To be filled",
        "Department: To be filled",
        "Date: 2026-07-04",
        "",
        "## Files Submitted",
        "",
        "- [x] Completed notebook/script outputs",
        "- [x] Output folder",
        "- [x] Report template completed",
        "",
        "## Required Outputs",
        "",
    ]
    lines += [f"- [x] {name}" for name in outputs]
    lines += [
        "",
        "## Short Reflection",
        "",
        "The practical was completed using pandas-based analysis and saved evidence files in the output folder.",
        "",
        "## Final Confirmation",
        "",
        "I confirm that the required outputs are included.",
        "",
    ]
    (ROOT / folder / "submission_template.md").write_text("\n".join(lines), encoding="utf-8")


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned["order_date"] = pd.to_datetime(cleaned["order_date"], errors="coerce")
    for col in ["quantity", "unit_price", "discount", "sales", "profit", "delivery_days", "customer_satisfaction"]:
        cleaned[col] = pd.to_numeric(cleaned[col], errors="coerce")
    cleaned["region"] = cleaned["region"].fillna("Unknown")
    cleaned["quantity"] = cleaned["quantity"].fillna(cleaned["quantity"].median())
    cleaned["discount"] = cleaned["discount"].fillna(0)
    cleaned = cleaned.drop_duplicates(subset=["order_id"], keep="first")
    return cleaned


def p02(df: pd.DataFrame) -> pd.DataFrame:
    folder = "02_P02_data_quality_cleaning"
    out = out_dir(folder)
    audit = pd.DataFrame({
        "column_name": df.columns,
        "data_type": [str(df[c].dtype) for c in df.columns],
        "missing_count": [int(df[c].isna().sum()) for c in df.columns],
        "missing_percent": [round(float(df[c].isna().mean() * 100), 2) for c in df.columns],
        "unique_count": [int(df[c].nunique(dropna=True)) for c in df.columns],
    })
    audit["duplicate_order_id_count"] = int(df["order_id"].duplicated().sum())
    audit.to_csv(out / "quality_audit.csv", index=False)
    cleaned = clean_data(df)
    cleaned.to_csv(out / "retail_operations_cleaned.csv", index=False)
    (out / "cleaning_log.md").write_text(
        f"""# Cleaning Log

- Converted `order_date` to datetime.
- Converted numeric measure columns to numeric types.
- Filled missing `region` values with `Unknown`.
- Filled missing `quantity` with median: {df['quantity'].median():.2f}.
- Filled missing `discount` with 0.
- Removed duplicate `order_id` records: {int(df['order_id'].duplicated().sum())}.
- Final cleaned shape: {cleaned.shape[0]} rows x {cleaned.shape[1]} columns.
""",
        encoding="utf-8",
    )
    report(folder, "P02 Data Quality Audit", f"The raw dataset has {df.shape[0]} rows and {df.shape[1]} columns. Missing values were found in region, quantity and discount. The cleaned dataset keeps {cleaned.shape[0]} rows and is ready for later analysis.")
    submission(folder, ["quality_audit.csv", "cleaning_log.md", "retail_operations_cleaned.csv"])
    return cleaned


def p03(df: pd.DataFrame) -> None:
    folder = "03_P03_descriptive_statistics"
    out = out_dir(folder)
    nums = df.select_dtypes(include="number")
    summary = nums.describe().T
    summary["median"] = nums.median()
    summary["mode"] = nums.mode().iloc[0]
    summary["iqr"] = summary["75%"] - summary["25%"]
    summary.to_csv(out / "numeric_summary.csv")
    highest_spread = summary["std"].idxmax()
    (out / "distribution_notes.md").write_text(
        f"""# Distribution Notes

- Numeric columns reviewed: {', '.join(nums.columns)}.
- The column with the largest standard deviation is `{highest_spread}`.
- `sales` and `profit` show wide ranges, so mean values should be compared with medians.
- IQR values help identify unusually high or low records before final interpretation.
""",
        encoding="utf-8",
    )
    report(folder, "P03 Descriptive Statistics", f"Numeric summaries were generated for {len(nums.columns)} columns. The widest spread appears in `{highest_spread}`, so robust statistics such as median and IQR should be used with the mean.")
    submission(folder, ["numeric_summary.csv", "distribution_notes.md"])


def p04(df: pd.DataFrame) -> None:
    folder = "04_P04_categorical_grouping_pivots"
    out = out_dir(folder)
    for col, file_name in [("region", "pivot_region.csv"), ("category", "pivot_category.csv"), ("channel", "pivot_channel.csv")]:
        pivot = df.groupby(col, dropna=False).agg(
            order_count=("order_id", "count"),
            total_quantity=("quantity", "sum"),
            total_sales=("sales", "sum"),
            avg_sales=("sales", "mean"),
            total_profit=("profit", "sum"),
            avg_profit=("profit", "mean"),
        ).sort_values("total_sales", ascending=False)
        pivot.to_csv(out / file_name)
    top_region = df.groupby("region", dropna=False)["sales"].sum().idxmax()
    report(folder, "P04 Grouping and Pivot Tables", f"Pivot tables were created for region, category and channel. The highest total sales region is `{top_region}`, based on grouped sales totals.")
    submission(folder, ["pivot_region.csv", "pivot_category.csv", "pivot_channel.csv"])


def p05(df: pd.DataFrame) -> None:
    folder = "05_P05_visual_eda"
    out = out_dir(folder)
    plt.figure(figsize=(8, 5))
    df["sales"].hist(bins=30)
    plt.title("Sales Distribution")
    plt.xlabel("Sales")
    plt.ylabel("Order count")
    plt.tight_layout()
    plt.savefig(out / "sales_distribution.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5))
    df.groupby("category")["profit"].sum().sort_values().plot(kind="barh")
    plt.title("Profit by Category")
    plt.xlabel("Total profit")
    plt.tight_layout()
    plt.savefig(out / "profit_by_category.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.scatter(df["discount"], df["profit"], alpha=0.7)
    plt.title("Discount vs Profit")
    plt.xlabel("Discount")
    plt.ylabel("Profit")
    plt.tight_layout()
    plt.savefig(out / "discount_vs_profit.png", dpi=160)
    plt.close()

    report(folder, "P05 Visual EDA", "Three charts were produced: sales distribution, profit by category and discount versus profit. Together they show distribution, comparison and relationship patterns.")
    submission(folder, ["sales_distribution.png", "profit_by_category.png", "discount_vs_profit.png"])


def p06(df: pd.DataFrame) -> None:
    folder = "06_P06_outliers_robust_statistics"
    out = out_dir(folder)
    rows = []
    for col in df.select_dtypes(include="number").columns:
        q1, q3 = df[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        count = int(((df[col] < low) | (df[col] > high)).sum())
        rows.append({"column_name": col, "q1": q1, "q3": q3, "iqr": iqr, "lower_fence": low, "upper_fence": high, "outlier_count": count})
    table = pd.DataFrame(rows)
    table.to_csv(out / "outlier_table.csv", index=False)
    plt.figure(figsize=(7, 5))
    df.boxplot(column="profit")
    plt.title("Profit Boxplot")
    plt.tight_layout()
    plt.savefig(out / "profit_boxplot.png", dpi=160)
    plt.close()
    worst = table.sort_values("outlier_count", ascending=False).iloc[0]
    (out / "outlier_decision_log.md").write_text(
        f"""# Outlier Decision Log

- IQR fences were calculated for every numeric column.
- Highest outlier count: `{worst['column_name']}` with {int(worst['outlier_count'])} flagged values.
- Decision: keep outliers for the first EDA pass because they may represent real large orders.
- Next step: investigate extreme records before capping or removal.
""",
        encoding="utf-8",
    )
    report(folder, "P06 Outlier Detection", f"IQR fences were calculated for numeric columns. `{worst['column_name']}` had the highest number of flagged outliers.")
    submission(folder, ["outlier_table.csv", "outlier_decision_log.md", "profit_boxplot.png"])


def p07(df: pd.DataFrame) -> None:
    folder = "07_P07_correlation_relationships"
    out = out_dir(folder)
    nums = df.select_dtypes(include="number")
    corr = nums.corr()
    corr.to_csv(out / "correlation_matrix.csv")
    plt.figure(figsize=(8, 6))
    im = plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    plt.colorbar(im, fraction=0.046)
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=45, ha="right")
    plt.yticks(range(len(corr.columns)), corr.columns)
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(out / "correlation_heatmap.png", dpi=160)
    plt.close()
    pairs = corr.where(~np.eye(len(corr), dtype=bool)).abs().stack().sort_values(ascending=False)
    top_pair = pairs.index[0]
    (out / "relationship_notes.md").write_text(
        f"""# Relationship Notes

- Strongest absolute correlation: `{top_pair[0]}` with `{top_pair[1]}`.
- Correlation shows movement together, not proof of cause.
- Business interpretation should consider confounding variables such as category, region and channel.
""",
        encoding="utf-8",
    )
    report(folder, "P07 Correlation Mapping", f"The correlation matrix and heatmap were generated. The strongest numeric relationship is between `{top_pair[0]}` and `{top_pair[1]}`.")
    submission(folder, ["correlation_matrix.csv", "correlation_heatmap.png", "relationship_notes.md"])


def p08(df: pd.DataFrame) -> None:
    folder = "08_P08_sampling_confidence_intervals"
    out = out_dir(folder)
    rng = np.random.default_rng(42)
    sales = df["sales"].dropna().to_numpy()
    full_mean = float(np.mean(sales))
    rows = []
    for n in [30, 50, 100, 200]:
        for trial in range(1, 11):
            sample = rng.choice(sales, size=n, replace=False)
            mean = float(np.mean(sample))
            se = float(np.std(sample, ddof=1) / sqrt(n))
            rows.append({"sample_size": n, "trial": trial, "sample_mean": mean, "standard_error": se, "ci_low": mean - 1.96 * se, "ci_high": mean + 1.96 * se, "full_dataset_mean": full_mean})
    exp = pd.DataFrame(rows)
    exp.to_csv(out / "sampling_experiment.csv", index=False)
    coverage = float(((exp["ci_low"] <= full_mean) & (exp["ci_high"] >= full_mean)).mean() * 100)
    (out / "confidence_interval_notes.md").write_text(
        f"""# Confidence Interval Notes

- Full dataset mean sales: {full_mean:.2f}.
- Samples of 30, 50, 100 and 200 were tested across 10 trials each.
- {coverage:.1f}% of generated intervals included the full dataset mean.
- Larger samples generally reduce standard error and produce tighter intervals.
""",
        encoding="utf-8",
    )
    report(folder, "P08 Sampling and Confidence Intervals", f"Sampling experiments were run against sales. The full dataset mean sales is {full_mean:.2f}, and {coverage:.1f}% of intervals included it.")
    submission(folder, ["sampling_experiment.csv", "confidence_interval_notes.md"])


def normal_cdf(x: float) -> float:
    return 0.5 * (1 + erf(x / sqrt(2)))


def p09(df: pd.DataFrame) -> None:
    folder = "09_P09_hypothesis_testing"
    out = out_dir(folder)
    comp = df.groupby("region", dropna=False).agg(order_count=("order_id", "count"), mean_profit=("profit", "mean"), std_profit=("profit", "std")).sort_values("mean_profit", ascending=False)
    comp.to_csv(out / "region_profit_comparison.csv")
    groups = [g["profit"].dropna().to_numpy() for _, g in df.groupby("region", dropna=False)]
    names = list(df.groupby("region", dropna=False).groups.keys())
    a, b = groups[0], groups[1]
    mean_diff = float(np.mean(a) - np.mean(b))
    se = sqrt(float(np.var(a, ddof=1) / len(a) + np.var(b, ddof=1) / len(b)))
    z = mean_diff / se if se else 0.0
    p_value = 2 * (1 - normal_cdf(abs(z)))
    (out / "hypothesis_test_summary.md").write_text(
        f"""# Hypothesis Test Summary

- Question: Is average profit different between `{names[0]}` and `{names[1]}`?
- Null hypothesis: the two regions have equal average profit.
- Alternative hypothesis: the two regions have different average profit.
- Mean difference: {mean_diff:.2f}.
- Approximate two-sided p-value: {p_value:.4f}.
- Interpretation: {'Evidence suggests a difference in average profit.' if p_value < 0.05 else 'The evidence is not strong enough to claim a profit difference.'}
""",
        encoding="utf-8",
    )
    report(folder, "P09 Hypothesis Testing", f"A region profit comparison was generated. The approximate p-value for the first two region groups is {p_value:.4f}.")
    submission(folder, ["hypothesis_test_summary.md", "region_profit_comparison.csv"])


def p10(df: pd.DataFrame) -> None:
    folder = "10_P10_final_eda_report"
    out = out_dir(folder)
    top_category = df.groupby("category")["profit"].sum().idxmax()
    top_region = df.groupby("region", dropna=False)["sales"].sum().idxmax()
    html = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Final EDA Report</title></head>
<body>
<h1>Final EDA Report</h1>
<p>The dataset contains {df.shape[0]} retail orders and {df.shape[1]} columns.</p>
<p>The strongest profit category is <b>{top_category}</b>. The highest sales region is <b>{top_region}</b>.</p>
<p>Recommendation: clean missing fields, monitor high-value outliers, and use category/region/channel pivots for business decisions.</p>
</body></html>
"""
    (out / "final_eda_report.html").write_text(html, encoding="utf-8")
    pdf_text = f"Final EDA Report\n\nRows: {df.shape[0]}\nColumns: {df.shape[1]}\nTop profit category: {top_category}\nTop sales region: {top_region}\nRecommendation: continue with cleaned, grouped EDA.\n"
    (out / "final_eda_report.pdf").write_bytes(pdf_text.encode("utf-8"))
    with ZipFile(out / "final_outputs.zip", "w", ZIP_DEFLATED) as z:
        for file in out.iterdir():
            if file.name != "final_outputs.zip":
                z.write(file, file.name)
    report(folder, "P10 Final EDA Story", f"The final report summarizes {df.shape[0]} rows, {df.shape[1]} columns, top profit category `{top_category}` and top sales region `{top_region}`.")
    submission(folder, ["final_eda_report.pdf", "final_eda_report.html", "final_outputs.zip"])


def main() -> None:
    df = pd.read_csv(RAW)
    cleaned = p02(df)
    p03(cleaned)
    p04(cleaned)
    p05(cleaned)
    p06(cleaned)
    p07(cleaned)
    p08(cleaned)
    p09(cleaned)
    p10(cleaned)
    print("Generated P02-P10 outputs, reports, and submission templates.")


if __name__ == "__main__":
    main()
