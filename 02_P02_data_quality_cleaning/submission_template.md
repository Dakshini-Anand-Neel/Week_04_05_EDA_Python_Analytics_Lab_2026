# Submission Template - P02

Student ID: 2026CS001
Student Name: Dakshini Anand Neel
Department: Computer Engineering
Date: 4/7/2026 

## Files Submitted

- [x] Completed notebook
- [ ] Python script, if used
- [x] PDF or HTML report
- [x] Output folder

## Required Outputs

- [x] quality_audit.csv
- [x] cleaning_log.md
- [x] zomato_cleaned.csv

## Short Reflection

**1. What was the most important statistical idea in this practical?**
The most important statistical idea was data validation and type conversion. We cannot calculate reliable statistical measures (like the mean restaurant rating or average cost) if the underlying data is stored as text strings or if the dataset is artificially inflated by duplicate records.

**2. Which result surprised you?**
I was surprised to find that critical numerical fields like `rate` and `approx_cost(for two people)` were loaded as text strings containing characters like `/5` and commas. If I hadn't run the `df.info()` audit, any mathematical calculations applied to those columns would have failed.

**3. What mistake did you correct while coding?**
The initial starter code was configured to clean a retail dataset (looking for columns like `quantity` and `discount`). I had to correct the code to target the specific Zomato columns and add string-manipulation methods (`str.replace()`) to strip out the text characters before the `pd.to_numeric()` function could successfully run.

**4. What decision can be made from your conclusion?**
Based on the conclusion, a data engineering decision must be made to permanently implement these deduplication and type-conversion steps into the main data pipeline. This ensures that any downstream business decisions—such as identifying the most expensive dining neighborhoods—are based on accurate, mathematically valid numbers.

## Final Confirmation

[x] I confirm that all code cells were executed and all output files are included.