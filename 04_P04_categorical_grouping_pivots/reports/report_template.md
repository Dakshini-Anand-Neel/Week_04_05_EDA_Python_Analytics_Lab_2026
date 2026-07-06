# Report Template - P04: Categorical Analysis, Grouping and Pivot Tables

## 1. Objective

The objective of this practical is to analyze how restaurant ratings and customer engagement (measured by total votes) change across different regions, restaurant categories, and delivery channels. By using grouping and pivot tables, we aim to uncover trends that can inform platform marketing and business development strategies.

## 2. Dataset Used

- **Dataset file:** `zomato.csv`
- **Number of rows:** [Insert the number from your `df.shape` output in Step 1]
- **Number of columns:** [Insert the number from your `df.shape` output in Step 1]
- **Key columns:** `location` (Region), `listed_in(type)` (Category), `online_order` (Channel), `rate` (Metric), `votes` (Metric).

## 3. Method

1. **Data Cleaning:** Used `pandas` and `numpy` to clean text artifacts from quantitative columns (e.g., stripping `/5` and `NEW` from the `rate` column and removing commas from the cost column) before converting them to numeric data types.
2. **Aggregation:** Used `pandas.groupby()` to summarize total votes and average ratings by restaurant category.
3. **Pivot Tables:** Created pivot tables (`pd.pivot_table()`) to cross-tabulate average ratings and total votes against regions (locations) and channels (online ordering).
4. **Visualization:** Utilized `matplotlib.pyplot` to generate pie and bar charts to visually represent the grouped data for easier interpretation.

## 4. Code and Outputs

**Key Data Cleaning Snippet:**
```python
# Clean and convert 'rate'
work['rate'] = work['rate'].astype(str).str.replace('/5', '', regex=False).str.strip()
work['rate'] = work['rate'].replace(['NEW', '-', 'nan'], np.nan)
work['rate'] = pd.to_numeric(work['rate'], errors='coerce')