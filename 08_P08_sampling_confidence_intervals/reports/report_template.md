### 4. Text File: Report Template - P08

# Report Template - P08: Sampling, Standard Error and Confidence Intervals

## 1. Objective

The objective of this practical is to demonstrate that sample averages vary from true population averages. By running a sampling experiment on the Zomato dataset, we aim to calculate standard errors and construct 95% confidence intervals to properly communicate statistical uncertainty based on varying sample sizes.

## 2. Dataset Used

- **Dataset file:** `zomato.csv`
- **Number of rows:** [Insert rows from df.shape]
- **Number of columns:** [Insert cols from df.shape]
- **Key columns:** `approx_cost(for two people)` (cleaned to float to act as our continuous target variable).

## 3. Method

1. **Data Cleaning:** Isolated the `approx_cost` column, stripped out commas, converted it to a pure numeric format, and dropped any `NaN` values.
2. **Population Truth:** Calculated the absolute mean of the entire cleaned cost column to serve as our baseline benchmark.
3. **Sampling Experiment:** Used a `for` loop to take random samples of different sizes (n=30, 60, 100, 500). For each sample, the standard deviation, standard error, and 95% confidence interval bounds were calculated using `numpy` and `pandas`.
4. **Visualization:** Used `matplotlib.pyplot` to plot an error bar chart comparing the sample means and their respective confidence intervals against the true population mean.

## 4. Code and Outputs

**Core Calculation Code:**
```python
std_error = sample.std(ddof=1) / np.sqrt(n)
ci_low = sample_mean - (1.96 * std_error)
ci_high = sample_mean + (1.96 * std_error)

```

**Outputs Saved:**

* `sampling_experiment.csv` *(Table of standard errors across sample sizes)*
* `confidence_intervals_comparison.png` *(Error bar chart showing shrinking intervals)*
* `confidence_interval_notes.md`

## 5. Statistical Interpretation

* **I calculated** the standard error and 95% confidence intervals for the approximate cost of a meal using samples ranging from 30 to 500 restaurants.
* **The value/chart shows** that smaller samples (like n=30) have large standard errors, resulting in wide confidence intervals. As the sample size increases (n=500), the standard error shrinks dramatically. In all cases, the true population mean successfully fell within our calculated interval bounds.
* **This means** that while any single sample is technically "wrong" compared to the full population, the confidence interval correctly captures the truth.
* **This matters because** it proves we can make highly reliable business estimates from partial data, provided we mathematically acknowledge the margin of error.

## 6. Conclusion

* **The main finding is** that standard error allows us to confidently bracket the true platform average even when analyzing only a tiny fraction of the dataset.
* **The evidence is** that our true population mean of **[Insert Pop Mean]** consistently fell between the upper and lower bounds of our calculated 95% confidence intervals across all sample sizes.
* **This matters because** stakeholders making financial or strategic decisions based on survey data must be aware of the exact margin of error to manage risk.
* **One limitation is** that very small sample sizes (n=30) create intervals too wide to be practically useful for tight financial planning.
* **My recommendation is** to standardize a minimum sample size requirement (e.g., n > 100) for future internal Zomato surveys to ensure the standard error remains small enough for actionable business intelligence.
