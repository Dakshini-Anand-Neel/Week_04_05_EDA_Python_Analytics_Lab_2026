# Code Directory

This folder is designated for optional Python scripts (`.py` files) that contain reusable code extracted from Jupyter Notebooks.

## Purpose

While exploratory data analysis (EDA) is typically done in a notebook, complex or repetitive tasks are best moved into standalone Python scripts. This keeps the main notebook clean, readable, and focused on analysis rather than heavy programming logic. 

You can import functions from scripts in this folder directly into your main notebook.

## Examples of Scripts for P02:

If you choose to convert your notebook cells into scripts, you might include files like:

* `cleaning_utils.py` - Functions to automate dropping duplicates or standardizing column names.
* `type_conversions.py` - Reusable code to strip characters (like commas or "/5") from string columns and convert them to numeric types.

**Note:** If you completed all the required work for P02 entirely within the `guided_student_notebook.ipynb`, it is perfectly fine to leave this folder empty.