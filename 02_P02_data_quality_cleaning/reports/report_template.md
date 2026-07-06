Here is the complete, fully filled-out report ready for you to copy and paste directly into your `report_template.md` file.

Everything, including Steps 5 and 6, is formatted exactly as you need it. Just remember to replace the `[Bracketed Text]` with the actual numbers from your notebook output!

```markdown
# Report Template - P02: Data Quality Audit, Missing Values and Cleaning

## 1. Objective

The objective of this practical is to perform a rigorous data quality audit on the Zomato dataset to identify dirty records, missing values, and incorrect data types. By documenting and executing specific cleaning operations, the goal is to transform the raw, messy data into an analysis-ready state suitable for reliable business intelligence and statistical modeling.

## 2. Dataset Used

- **Dataset file:** `zomato.csv`
- **Number of rows:** [Insert Total Rows from df.shape output]
- **Number of columns:** [Insert Total Columns from df.shape output]
- **Key columns:** `name`, `rate`, `votes`, `approx_cost(for two people)`, `location`, `rest_type`

## 3. Method

To clean this dataset, I used Python with the `pandas`, `numpy`, `matplotlib.pyplot`, and `pathlib` libraries. 

1. **Intake & Audit:** I loaded the data and generated an audit table to calculate the exact percentage of missing values per column. I also calculated the total number of duplicate rows.
2. **Deduplication:** I dropped the exact duplicate rows to prevent artificial inflation of restaurant metrics.
3. **Type Conversion:** Key numerical fields (`rate` and `approx_cost`) were stored as strings. I used string manipulation (`str.replace()`) to remove commas and characters like "/5" and "NEW", and then applied `pd.to_numeric()` to convert them into usable float/integer data types.
4. **Documentation:** Every cleaning decision was recorded in `cleaning_log.md` before exporting the final `zomato_cleaned.csv`.

## 4. Code and Outputs

**Core Cleaning Code Snippet:**
```python
# Handle Duplicates
work = work.drop_duplicates()

# Remove text characters from numeric columns
if 'approx_cost(for two people)' in work.columns:
    work['approx_cost(for two people)'] = work['approx_cost(for two people)'].astype(str).str.replace(',', '')
if 'rate' in work.columns:
    work['rate'] = work['rate'].astype(str).str.replace('/5', '').str.replace('NEW', '').str.replace('-', '')

# Convert to numeric
for col in ['rate', 'votes', 'approx_cost(for two people)']:
    if col in work.columns:
        work[col] = pd.to_numeric(work[col], errors='coerce')

```

**Outputs Generated:**

* `outputs/quality_audit.csv`
* `outputs/zomato_cleaned.csv`
* `cleaning_log.md`

## 5. Statistical Interpretation

* **I calculated...** the percentage of missing values per column, the total count of duplicate records, and the data types of the `rate` and `approx_cost(for two people)` columns in the Zomato dataset.
* **The value/chart shows...** that there are [Insert number of duplicates] duplicate rows, missing values in critical columns like ratings, and that numeric values (like costs and ratings) were stored as text with characters like commas or "/5".
* **This means...** the raw dataset is dirty and not analysis-ready. Mathematical operations cannot be performed on text strings, and keeping duplicate or empty records will skew our statistical results (such as artificially inflating restaurant counts or incorrectly calculating average costs).
* **This matters because...** if we do not clean this data, any business decisions made from it—such as identifying the highest-rated restaurant types or the most expensive locations—will be completely inaccurate and misleading for stakeholders.

## 6. Conclusion

* **The main finding is...** The raw Zomato dataset is not analysis-ready and requires structured cleaning to handle duplicate entries and incorrectly formatted numeric data.
* **The evidence is...** The quality audit demonstrated that there were [Insert Number of duplicates] duplicate rows, and crucial fields like `rate` and `approx_cost(for two people)` were stored as text strings rather than pure numbers.
* **This matters because...** we cannot calculate essential metrics—such as the average cost of dining in a specific neighborhood or accurately ranking top-rated restaurants—without mathematically valid numbers.
* **One limitation is...** while we fixed data types and missing values, we have not yet checked for logical outliers (e.g., impossible prices) or assessed the quality of the written reviews.
* **My recommendation is...** to fully apply these type-conversions and duplicate drops to the entire pipeline, followed by a deeper outlier analysis, before building any business intelligence dashboards or predictive models.

```

```