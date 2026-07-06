# Submission Template - P09

Student ID: 2026CS001
Student Name: Dakshini Anand Neel
Department: Computer Engineering
Date: 5/7/2026

## Files Submitted

- [x] Completed notebook
- [ ] Python script, if used
- [x] PDF or HTML report
- [x] Output folder

## Required Outputs

- [x] hypothesis_test_summary.md
- [x] region_profit_comparison.csv

## Short Reflection

1. What was the most important statistical idea in this practical?
Understanding the p-value. It tells us the probability of seeing a difference this large purely by random chance if there was actually no real difference.

2. Which result surprised you?
I was surprised by how low the p-value was. It indicates the relationship between online ordering and high ratings is mathematically undeniable in this dataset.

3. What mistake did you correct while coding?
I had to adapt the "region/profit" prompt to fit the Zomato dataset, isolating the `online_order` and `rate` columns and using `scipy.stats.ttest_ind` to handle the unequal variances between the two groups.

4. What decision can be made from your conclusion?
Zomato account managers should aggressively pitch online ordering enrollment to low-rated, offline-only restaurants as a potential mechanism to boost their platform score.

## Final Confirmation

I confirm that all code cells were executed and all output files are included.