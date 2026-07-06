# Report Template - P09: Hypothesis Testing for Business Questions

## 1. Objective

The objective of this practical is to evaluate whether online ordering status has a statistically significant impact on restaurant ratings. By applying hypothesis testing, we determine if the observed differences in customer ratings between restaurants that offer online ordering and those that do not are meaningful or merely the result of random variation.

## 2. Dataset Used

* **Dataset file:** `zomato.csv`
* **Number of rows:** [Insert the number of rows from your `len(df)` output]
* **Number of columns:** 2 (Subset used: `rate`, `online_order`)
* **Key columns:** `rate` (cleaned numeric ratings) and `online_order` (categorical status).

## 3. Method

1. **Data Loading:** Loaded only the `rate` and `online_order` columns to prevent memory overflow, ensuring the system could process the dataset.
2. **Data Cleaning:** Transformed the `rate` column from a string format (e.g., "4.1/5") into a clean float, and dropped all rows containing missing values (`NaN`).
3. **Statistical Testing:** Conducted an independent two-sample t-test (Welch’s t-test) using `scipy.stats` to compare the means of the two groups.
4. **Visualization:** Generated a boxplot using `seaborn` to compare the distribution and means of the two groups.

## 4. Code and Outputs

**Core Analysis Code:**

```python
# T-Test Calculation
t_stat, p_value = stats.ttest_ind(online_yes, online_no, equal_var=False)

# Boxplot generation
sns.boxplot(data=test_data, x='online_order', y='rate', hue='online_order', legend=False)

```

**Outputs Saved:**

* `region_profit_comparison.csv` *(Summary statistics of ratings by group)*
* `online_order_ratings_boxplot.png` *(Visual comparison of ratings)*

## 5. Statistical Interpretation

* **I calculated** the mean ratings for both groups and performed a Welch’s t-test to check for statistical significance.
* **The value/chart shows** that restaurants with online ordering have a mean rating of **3.72**, while those without have a mean rating of **3.66**, resulting in a p-value of **6.0874e-42**.
* **This means** the p-value is significantly lower than the standard alpha threshold of 0.05, allowing us to reject the null hypothesis. The difference is not due to random chance.
* **This matters because** it confirms a measurable, statistically significant relationship between digital accessibility and higher customer ratings, providing actionable data for restaurant owners.

## 6. Conclusion

* **The main finding is** that restaurants accepting online orders receive significantly higher ratings than those that do not.
* **The evidence is** the p-value of **6.0874e-42** and a positive t-statistic, confirming the reliability of the difference in means.
* **This matters because** it demonstrates that digital delivery integration is strongly linked to how customers perceive and rank restaurant quality on the Zomato platform.
* **One limitation is** that we have identified correlation, not causation; popular, high-quality restaurants might simply be more likely to afford online delivery infrastructure.
* **My recommendation is** to implement online ordering as a priority for restaurants aiming to improve their platform ratings, while also monitoring for other factors like menu quality and location.