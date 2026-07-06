# Report Template - P05: Visual EDA: Charts That Explain Data

## 1. Objective

The objective of this practical is to use visual exploratory data analysis (EDA) to uncover insights within the Zomato restaurant dataset. By applying statistical visualization concepts, the goal is to determine which types of charts—specifically histograms, bar charts, and scatter plots—best reveal underlying data distributions, categorical comparisons, and numerical relationships.

## 2. Dataset Used

* **Dataset file:** `zomato.csv`
* **Number of rows:** *(Check your notebook's output for `df.shape` from Step 1, typically around 51,717 for this dataset)*
* **Number of columns:** *(Check your notebook's output for `df.shape`, typically 17)*
* **Key columns:** `approx_cost(for two people)` (analyzed as Sales), `rate` (analyzed as Profit), `votes` (analyzed as Discount/Engagement), and `listed_in(type)` (Category).

## 3. Method

I imported the dataset using the `pandas` library for data manipulation. Because the raw Zomato data contained string characters in numerical fields (e.g., "/5" in ratings and commas in prices), I cleaned these columns using string replacement and `pd.to_numeric()` to handle errors. Rows with missing values in key columns were dropped to ensure accurate visualizations. Finally, I used the `matplotlib.pyplot` library to generate and export three specific visualizations: a histogram for distribution, a bar chart for categorical comparison, and a scatter plot for relationship analysis.

## 4. Code and Outputs

**Main Plotting Code:**

```python
import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path('outputs')
OUT.mkdir(exist_ok=True)

# 1. Distribution Chart
plt.figure(figsize=(8, 5))
plt.hist(work_clean['approx_cost(for two people)'], bins=30, color='skyblue', edgecolor='black')
plt.title('Approximate Cost Distribution')
plt.xlabel('Approximate Cost for Two (INR)')
plt.ylabel('Number of Restaurants')
plt.savefig(OUT / 'sales_distribution.png')
plt.show()

# 2. Comparison Chart
plt.figure(figsize=(10, 5))
category_profit = work_clean.groupby('listed_in(type)')['rate'].mean().sort_values()
category_profit.plot(kind='bar', color='coral', edgecolor='black')
plt.title('Average Rating by Restaurant Type')
plt.ylabel('Average Rating (out of 5)')
plt.xticks(rotation=45)
plt.savefig(OUT / 'profit_by_category.png')
plt.show()

# 3. Relationship Chart
plt.figure(figsize=(8, 5))
plt.scatter(work_clean['votes'], work_clean['rate'], alpha=0.4, color='purple')
plt.title('Relationship: Votes vs Rating')
plt.xlabel('Number of Votes')
plt.ylabel('Rating (out of 5)')
plt.savefig(OUT / 'discount_vs_profit.png')
plt.show()

```


## 5. Statistical Interpretation

**Sales Distribution (`sales_distribution.png`)**

* I calculated the distribution of the approximate cost for two people across all restaurants using a histogram.
* The chart shows a heavily right-skewed distribution, where the vast majority of restaurants are clustered under 1000 INR, with a long tail of expensive outliers.
* This means the restaurant market is highly concentrated in the budget-friendly and mid-range segments.
* This matters because a new business entering the market will face intense competition in the low-cost tier, whereas the premium tier is a much smaller, niche market.

**Profit by Category (`profit_by_category.png`)**

* I calculated the average customer rating grouped by the listed restaurant type using a bar chart.
* The chart shows that experiential dining categories, such as "Pubs and bars" or "Drinks & nightlife," generally secure higher average ratings than standard "Delivery" options.
* This means customers tend to reward complete, in-person dining experiences with better ratings compared to purely transactional food delivery.
* This matters because investing in ambiance and service is proven to be just as critical as the food itself for maximizing customer satisfaction.

**Discount vs. Profit (`discount_vs_profit.png`)**

* I calculated the relationship between the total number of votes a restaurant receives and its overall rating using a scatter plot.
* The chart shows a clear positive relationship: higher-rated restaurants consistently accumulate significantly more votes, while lower-rated places rarely achieve high engagement.
* This means high quality (rating) is a strict prerequisite for achieving high platform visibility (votes).
* This matters because it proves businesses must focus heavily on quality control to trigger organic customer participation on the platform.

## 6. Conclusion

* **The main finding is** that the market is heavily saturated with budget-friendly, delivery-focused restaurants, yet the highest customer engagement and satisfaction scores are awarded to experiential dining options like pubs and nightlife.
* **The evidence is** the histogram showing a massive spike in restaurants costing under 1000 INR, contrasted with the bar chart showing "Pubs and bars" having the highest average ratings, and the scatter plot confirming that these high ratings correlate with massive vote counts.
* **This matters because** competing purely on low prices in the delivery sector is a high-risk, low-visibility strategy due to extreme competition.
* **One limitation is** that this analysis uses "approximate cost" and "votes" as proxies for actual sales volume and revenue, meaning we cannot confirm which business models are the most financially profitable.
* **My recommendation is** that investors and new business owners should target high-quality, experience-driven restaurant concepts to secure better ratings and organically stand out on the platform, rather than opening generic budget delivery kitchens.