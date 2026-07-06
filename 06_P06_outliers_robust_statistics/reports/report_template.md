# Report Template - P06: Outlier Detection and Robust Statistics

## 1. Objective

The objective of this practical is to identify extreme values (outliers) within the Zomato dataset using robust statistical methods, specifically focusing on the approximate cost for two people. By calculating statistical fences, we aim to isolate these anomalies and make an informed, context-aware decision on whether to remove, cap, or keep them to ensure they do not falsely skew our business analysis.

## 2. Dataset Used

* **Dataset file:** `zomato.csv`
* **Number of rows:** *(Note: Check your specific dataframe output for exact numbers, typically around 51,717 for the raw dataset, but less after dropping NaNs)*
* **Number of columns:** *(Note: Check your specific dataframe output, typically 17)*
* **Key columns:** `rate`, `votes`, `approx_cost(for two people)`, `location`, `online_order`

## 3. Method

1. **Data Loading & Pre-cleaning:** Loaded the dataset using `pandas`. Before analysis, I cleaned the numeric-looking columns that contained string artifacts. I used pandas `.str.split()` to remove the "/5" from the `rate` column and `.str.replace()` to remove commas from the `approx_cost` column, converting them safely to numeric formats.
2. **Outlier Detection:** Applied the Interquartile Range (IQR) method to the `approx_cost(for two people)` column. I calculated Q1 (25th percentile) and Q3 (75th percentile) to find the IQR, then established the lower and upper fences.
3. **Visualization & Export:** Extracted all rows exceeding the upper fence into a separate dataframe and exported it to `outlier_table.csv`. Visualized the distribution using a boxplot generated with `seaborn` and `matplotlib`.

## 4. Code and Outputs

**Core Outlier Detection Code Used:**

```python
# Calculate IQR for Cost
cost_col = 'approx_cost(for two people)'
cost = work[cost_col].dropna()

q1 = cost.quantile(0.25)
q3 = cost.quantile(0.75)
iqr = q3 - q1

lower_fence = q1 - 1.5 * iqr
upper_fence = q3 + 1.5 * iqr

# Create the outlier table
outliers = work[(work[cost_col] < lower_fence) | (work[cost_col] > upper_fence)]

```

**Generated Outputs (Saved in `outputs/` folder):**

* `outlier_table.csv`
* `cost_boxplot.png` *(Please refer to attached image in final submission)*
* `outlier_decision_log.md`

## 5. Statistical Interpretation

The IQR calculations generated an upper fence for the `approx_cost(for two people)`. The boxplot and the resulting outlier table show a significant number of data points lying far above this upper fence. Mathematically, these are classified as extreme outliers. However, contextually, these values are not data-entry errors. They represent the high-end, luxury dining segment of the restaurant industry (e.g., fine dining, premium hotel buffets).

## 6. Conclusion

* **The main finding is...** that the Zomato dataset contains mathematically extreme high-cost outliers, but these represent legitimate luxury restaurants rather than invalid data.
* **The evidence is...** the `outlier_table.csv` which groups these high values, combined with our domain knowledge that a meal for two in a premium tier can easily exceed the calculated IQR upper fence.
* **This matters because...** automatically dropping these outliers based purely on a mathematical formula would erase the entire fine-dining segment from our dataset, leading to a biased and incomplete market analysis.
* **One limitation is...** the IQR method assumes a somewhat normal distribution, whereas restaurant pricing is heavily right-skewed. The standard 1.5 multiplier may be too aggressive for this specific industry's economics.
* **My recommendation is...** to **KEEP** these outliers in the dataset. Moving forward, if we want to analyze the "average" restaurant experience, we should segment the data into tiers (e.g., Budget, Mid-Range, Luxury) rather than forcing all restaurants into a single statistical bucket.