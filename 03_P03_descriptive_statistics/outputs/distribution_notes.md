# Distribution Notes: Zomato Dataset

## Driving Question
What is normal, high, low, and unusual in the numeric columns?

### 1. Restaurant Ratings (`rate`)
* **Normal:** The typical restaurant rating sits around the median value of **[Insert 50% for rate]**.
* **Typical Spread (IQR):** The middle 50% of restaurants score tightly between **[Insert 25% for rate]** and **[Insert 75% for rate]**.
* **Unusual:** Ratings falling far below the 25th percentile or approaching a perfect 5.0 are unusual outliers representing exceptionally poor or highly-rated venues.

### 2. Customer Votes (`votes`)
* **Normal / Low:** A normal restaurant actually has a relatively low number of votes, with a median of only **[Insert 50% for votes]**. 
* **Unusual / High:** The average (mean) is heavily skewed upwards by a small number of extremely popular/viral restaurants that have thousands of votes. These extreme high values (seen as dots on the boxplot) are highly unusual compared to the typical restaurant.

### 3. Approximate Cost for Two (`approx_cost`)
* **Normal:** The typical dining cost is around **[Insert 50% for cost]** rupees.
* **Typical Spread (IQR):** The middle 50% of restaurants charge between **[Insert 25% for cost]** and **[Insert 75% for cost]**.
* **Unusual / High:** Luxury dining venues with costs stretching into several thousands of rupees appear as extreme outliers.

## Summary Conclusion
The Zomato dataset is heavily right-skewed by massive outliers in both the `votes` and `approx_cost` columns. Therefore, the **median** and **IQR** are much safer, more accurate indicators of a "normal" restaurant than the mean average.