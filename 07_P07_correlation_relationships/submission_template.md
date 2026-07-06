# Submission Template - P07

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

- [x] correlation_matrix.csv
- [x] correlation_heatmap.png
- [x] relationship_notes.md

## Short Reflection

1. What was the most important statistical idea in this practical?
Understanding that correlation does not equal causation, especially when looking at the relationship between restaurant prices, votes, and ratings.

2. Which result surprised you?
I was surprised to see how much "dirty" data (like "/5" in ratings or commas in prices) affects our ability to run simple statistical calculations.

3. What mistake did you correct while coding?
I had to write custom functions to clean the Zomato data—specifically handling missing values (`NaN`) and stripping out text characters so the `.corr()` function would work.

4. What decision can be made from your conclusion?
Stakeholders should not blindly raise prices to improve their image; they must investigate the underlying factors (service, location, food quality) that actually drive those higher ratings.

## Final Confirmation

I confirm that all code cells were executed and all output files are included.