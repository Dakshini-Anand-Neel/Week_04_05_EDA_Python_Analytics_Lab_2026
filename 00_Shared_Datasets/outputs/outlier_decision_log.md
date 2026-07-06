# Outlier Decision Log: Approximate Cost

**Observation:** The IQR method identified several high-cost values as outliers (values exceeding the upper fence). 

**Decision:** KEEP.

**Explanation:** In the context of the Zomato restaurant dataset, high `approx_cost` values are not data entry errors. They represent fine-dining, luxury restaurants or high-end hotel buffets. Removing or capping these would artificially erase the premium segment of the restaurant market from our analysis.
