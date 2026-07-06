# Submission Template - P06

Student ID: 2026CS001
Student Name: Dakshini Anand Neel
Department: Computer Engineering
Date: 5/7/2026

## Files Submitted

* [x] Completed notebook
* [ ] Python script, if used
* [x] PDF or HTML report
* [x] Output folder

## Required Outputs

* [x] outlier_table.csv
* [x] outlier_decision_log.md
* [x] cost_boxplot.png *(Note: Replaced profit_boxplot.png for Zomato dataset)*

## Short Reflection

1. **What was the most important statistical idea in this practical?**
The most important idea was understanding that an "outlier" identified by a mathematical formula (like the IQR fences) is not automatically a data entry error. Context matters.
2. **Which result surprised you?**
I was surprised by how many restaurants fell above the upper IQR fence for `approx_cost(for two people)`. It highlighted just how skewed restaurant pricing can be towards the premium/luxury segment.
3. **What mistake did you correct while coding?**
While cleaning the `rate` column, my lambda function crashed with an `AttributeError` because it tried to split `NaN` (float) values. I corrected this by using pandas' native `.str` accessors (`.str.split()`), which safely ignore missing data.
4. **What decision can be made from your conclusion?**
Based on the analysis, the decision is to **keep** the extreme cost values rather than removing or capping them. These values accurately represent the fine-dining segment of the market, and removing them would falsely alter the reality of the Zomato ecosystem.

## Final Confirmation

I confirm that all code cells were executed and all output files are included.