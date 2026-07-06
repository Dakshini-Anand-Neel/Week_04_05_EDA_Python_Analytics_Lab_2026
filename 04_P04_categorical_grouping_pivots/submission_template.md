# Submission Template - P04

Student ID: 2026CS001
Student Name: Daskhini Anand Neel
Department: Computer Engineering
Date: 4/7/2026

## Files Submitted

- [x] Completed notebook
- [ ] Python script, if used
- [x] PDF or HTML report
- [x] Output folder

## Required Outputs

- [x] pivot_region.csv
- [x] pivot_category.csv
- [x] pivot_channel.csv

## Short Reflection

1. **What was the most important statistical idea in this practical?**
   The most important idea was using grouping (`groupby`) and pivot tables to aggregate massive amounts of raw data into readable, comparative metrics (like average rating or total votes). It allowed me to see the "big picture" trends across different categories rather than just looking at individual restaurants.

2. **Which result surprised you?**
   I was surprised by the sheer dominance of online ordering. Seeing the pie chart reveal exactly how much more customer engagement (votes) comes from online-enabled restaurants versus offline ones was a stark reminder of how critical digital channels are for visibility.

3. **What mistake did you correct while coding?**
   I ran into a `TypeError` because the `rate` column contained string characters (like "4.1/5" and "NEW") which prevented the `mean` aggregation from working. I also encountered a `NameError` because my Jupyter cells were running out of order. I corrected this by cleaning the strings into a `work` dataframe first, and combining my pivot table definitions and chart plotting into the same cell to ensure they executed in the correct sequence.

4. **What decision can be made from your conclusion?**
   The business development team should make it a primary goal to transition offline-only restaurants to the online ordering network, as the data proves this channel is essential for driving customer interaction and overall platform engagement. 

## Final Confirmation

[x] I confirm that all code cells were executed and all output files are included.