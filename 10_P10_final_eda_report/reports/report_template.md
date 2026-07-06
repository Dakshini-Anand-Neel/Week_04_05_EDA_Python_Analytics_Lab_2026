# Report Template - P10: Final EDA Story, Report and Recommendation

## 1. Objective
The objective of this exploratory data analysis (EDA) is to identify the operational and location-based factors that drive high customer ratings and popularity for restaurants on Zomato. By analyzing market saturation, service offerings, and pricing, this report aims to provide data-driven recommendations for executives planning to launch a new, high-value restaurant branch.

## 2. Dataset Used

- **Dataset file:** `zomato.csv`
- **Number of rows:** [Enter the first number from df.shape]
- **Number of columns:** [Enter the second number from df.shape]
- **Key columns:** `location`, `name`, `rate`, `votes`, `approx_cost(for two people)`, `online_order`, `book_table`

## 3. Method
1. **Data Cleaning:** Loaded the raw data using `pandas`. Cleaned messy text columns to perform numerical analysis (e.g., stripping the "/5" from ratings, removing commas from costs, and handling null/NEW values).
2. **Feature Engineering:** Created a "Service Tier" categorization by grouping restaurants based on whether they offered table booking, online ordering, both, or neither.
3. **Exploratory Analysis:** Aggregated the data by location and service tiers to find mean ratings, median costs, and total votes.
4. **Visualization:** Used `matplotlib` and `seaborn` to generate scatterplots (Market Gap), bar charts (Engagement ROI), and box plots (Pricing Power) to visually prove business hypotheses.

## 4. Code and Outputs

**Important Data Cleaning Code:**
```python
# Cleaning the rate and cost columns for mathematical analysis
work['rate'] = work['rate'].astype(str).str.replace('/5', '').str.strip()
work['rate'] = pd.to_numeric(work['rate'].replace(['NEW', '-'], np.nan), errors='coerce')

work['approx_cost(for two people)'] = work['approx_cost(for two people)'].astype(str).str.replace(',', '')
work['approx_cost(for two people)'] = pd.to_numeric(work['approx_cost(for two people)'], errors='coerce')