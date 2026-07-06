# Report Template - P03: Descriptive Statistics and Distribution Reading

## 1. Objective

The objective of this practical is to analyze the numeric columns within the Zomato dataset to determine what constitutes normal, high, low, and unusual values. By calculating descriptive statistics (such as the median and IQR) and generating boxplots, we aim to understand the spread and skewness of restaurant ratings, votes, and pricing, ensuring business decisions are not misled by extreme outliers.

## 2. Dataset Used

- **Dataset file:** `zomato.csv`
- **Number of rows:** **[Insert the first number from your df.shape output]**
- **Number of columns:** **[Insert the second number from your df.shape output]**
- **Key columns:** `rate`, `votes`, and the approximate cost column.

## 3. Method

1. **Data Loading & Cleaning:** I used the `pandas` library to load the dataset. Because several numeric columns contained text (like "/5" in ratings and commas in costs), I used string manipulation to clean these characters before converting them to numeric data types using `pd.to_numeric`.
2. **Statistical Analysis:** I calculated the mean, standard deviation, and percentiles (25%, 50%/median, 75%) for the cleaned numeric columns. I then calculated the Interquartile Range (IQR) by subtracting the 25th percentile from the 75th percentile to find the middle 50% spread.
3. **Visualization:** I used the `matplotlib` library to generate boxplots for each numeric column to visually inspect the median, IQR, and extreme outliers.

## 4. Code and Outputs

**Core Cleaning and Analysis Code:**
```python
# Cleaning text from Zomato columns
work['rate'] = work['rate'].astype(str).str.split('/').str[0].str.strip()
work[cost_cols[0]] = work[cost_cols[0]].astype(str).str.replace(',', '')

for col in ['rate', 'votes'] + cost_cols:
    work[col] = pd.to_numeric(work[col], errors='coerce')

# Calculating IQR
summary = work[numeric_cols].describe().T
summary['iqr'] = summary['75%'] - summary['25%']
summary.to_csv(OUT / 'numeric_summary.csv', index=False)
```

**Outputs Generated:**
* `numeric_summary.csv` (Contains the statistical summary table)
* `distribution_boxplots.png` (Contains the boxplots showing data spread and outliers)

## 5. Statistical Interpretation

- **I calculated...** the mean, median (50%), standard deviation, and Interquartile Range (IQR) for the numeric columns (`rate`, `votes`, and approximate cost), alongside generating boxplots to visualize their spread.
- **The value/chart shows...** that the median for votes is **[Insert 50% value for votes]**, while the mean is much higher at **[Insert mean for votes]**. The boxplots clearly show a compressed box at the bottom with a massive number of outlier dots stretching far above it. Meanwhile, the middle 50% of ratings (the IQR) sits tightly between **[Insert 25% for rate]** and **[Insert 75% for rate]**.
- **This means...** that the Zomato data is highly skewed. A "normal" or typical restaurant has a relatively low number of votes and moderate pricing (represented by the median), but a small handful of extremely viral, popular, or expensive restaurants (the outliers) are dragging the overall average (mean) way up.
- **This matters because...** if a business owner or analyst relies purely on the "average" (mean) to understand the market, they will drastically overestimate how much a typical restaurant costs and how many votes it should get. Using the median and the IQR provides a much safer, realistic baseline for making business decisions.

## 6. Conclusion

- **The main finding is...** that the Zomato dataset exhibits a highly skewed distribution, particularly regarding restaurant popularity (votes) and pricing.
- **The evidence is...** the massive gap between the mean and median for the `votes` column in our summary table, alongside boxplots that visually confirm hundreds of extreme outliers far above the typical Interquartile Range (IQR).
- **This matters because...** it indicates that the "average" (mean) Zomato metrics are heavily distorted by a small percentage of extremely viral or expensive luxury dining venues, and do not represent a normal restaurant.
- **One limitation is...** that since we coerced unrated ("NEW" or "-") restaurants into missing values (NaN) during cleaning, our distribution analysis entirely excludes brand-new businesses and only reflects established ones.
- **My recommendation is...** that when planning new business ventures or evaluating competitors, stakeholders should strictly benchmark against median values and the middle 50% (IQR) to set realistic expectations, rather than aiming for skewed means.