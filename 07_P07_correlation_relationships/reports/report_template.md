# Report Template - P07: Correlation, Covariance and Relationship Mapping

## 1. Objective

The objective of this practical is to identify which numerical variables in the Zomato dataset move together by calculating their correlation coefficients. Additionally, it aims to map out these relationships visually to identify business patterns—such as the link between a restaurant's price and its customer rating—while actively identifying potentially misleading correlations caused by confounding variables.

## 2. Dataset Used

* **Dataset file:** `zomato.csv`
* **Number of rows:** [Insert the first number from your `df.shape` output]
* **Number of columns:** [Insert the second number from your `df.shape` output]
* **Key columns:** `rate` (cleaned to float), `votes` (numeric), and `approx_cost(for two people)` (cleaned to float).

## 3. Method

1. **Data Cleaning:** Used `pandas` and `numpy` to isolate pure numeric values from messy text strings. This involved splitting the `rate` column to remove the "/5" suffix and using string replacement to remove commas from the `approx_cost` column. Missing values or unrated entries (like "NEW") were coerced into `NaN`.
2. **Statistical Calculation:** Used the `df.corr()` function in pandas to generate a Pearson correlation matrix for the cleaned numerical columns.
3. **Visualization:** Utilized `seaborn` and `matplotlib.pyplot` to generate a color-coded correlation heatmap and an overlapping scatter plot to visually verify the mathematical relationships.
4. **File Management:** Used the `pathlib` library to systematically save all outputs to a designated `outputs/` directory.

## 4. Code and Outputs

**Core Cleaning Code:**

```python
# Clean 'rate'
work['rate'] = work['rate'].apply(lambda x: str(x).split('/')[0] if pd.notnull(x) else np.nan)
work['rate'] = pd.to_numeric(work['rate'], errors='coerce')

# Clean 'approx_cost'
cost_col = [c for c in work.columns if 'approx_cost' in c.lower()][0]
work[cost_col] = work[cost_col].astype(str).str.replace(',', '')
work[cost_col] = pd.to_numeric(work[cost_col], errors='coerce')

```

**Generated Outputs (Saved in `outputs/`):**

* `correlation_matrix.csv`
* `correlation_heatmap.png` *(Heatmap showing relationships between rate, votes, and cost)*
* `cost_vs_rating_scatter.png` *(Scatter plot visually confirming the cost vs. rating trend)*

## 5. Statistical Interpretation

* **I calculated** the correlation matrix and generated a scatter plot for the cleaned numeric variables in the Zomato dataset, specifically analyzing the relationship between restaurant rating, number of votes, and the approximate cost for two people.
* **The value/chart shows** a positive correlation coefficient between the cleaned approximate cost and restaurant ratings, which is also visually supported by the upward trend in the scatter plot. Additionally, there is a positive correlation between ratings and the total number of votes.
* **This means** that as the price of a meal increases, the restaurant's overall rating generally tends to be higher. Similarly, higher-rated restaurants systemically accumulate a larger volume of user votes compared to lower-rated establishments.
* **This matters because** it helps business owners understand market expectations and platform dynamics. It suggests customers do not automatically punish expensive restaurants with bad reviews; rather, they likely reward the higher quality of food and service that typically accompanies a higher price tag. Furthermore, it highlights a "rich get richer" dynamic where highly-rated restaurants gain more visibility and trust, drawing in more customers who leave more votes.

## 6. Conclusion

* **The main finding is** that higher-priced restaurants generally maintain higher customer ratings on the Zomato platform.
* **The evidence is** the positive correlation coefficient between the cleaned cost and rating columns in the correlation matrix, supported by the general upward trend in the scatter plot.
* **This matters because** stakeholders and prospective restaurant owners can use this to gauge market positioning; aiming for a higher price point may align with better customer perceptions, provided the quality matches the price.
* **One limitation is** that correlation is not causation. We did not factor in critical confounding variables like restaurant location (`listed_in(city)`) or cuisine type, which heavily influence both operating costs and customer satisfaction.
* **My recommendation is** to conduct further scatter plot analysis grouped by restaurant type (e.g., Casual Dining vs. Fine Dining) to see if this correlation holds true across all specific business models, rather than just the dataset as a whole.