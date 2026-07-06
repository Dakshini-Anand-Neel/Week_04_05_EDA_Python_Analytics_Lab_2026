# Report - P01: Data Intake, Schema Reading and Data Dictionary

## 1. Objective

The objective of this practical is to understand what the Zomato restaurant dataset contains before doing deeper analysis. I inspected the shape, column names, data types, missing values and unique counts. This creates a clear data dictionary and schema audit so later analysis is based on known fields instead of assumptions.

## 2. Dataset Used

- Dataset file: `00_Shared_Datasets/raw/zomato.csv`
- Number of rows: 51717
- Number of columns: 17
- Key columns: `name`, `rate`, `votes`, `location`, `approx_cost(for two people)`, `listed_in(type)`

## 3. Method

I used Python with pandas to load the CSV file and inspect the dataset. The analysis checked row and column count, data types, non-null counts, missing counts, missing percentages, unique counts and sample values. The required output tables were saved in the `outputs/` folder.

## 4. Code and Outputs

Important code pattern:

```python
df = pd.read_csv(RAW)
data_dictionary = build_data_dictionary(df)
schema_audit = build_schema_audit(df)
data_dictionary.to_csv(OUT / "data_dictionary.csv", index=False)
schema_audit.to_csv(OUT / "schema_audit.csv", index=False)
```

Generated outputs:

- `outputs/data_dictionary.csv`
- `outputs/schema_audit.csv`

## 5. Statistical Interpretation

The dataset has 51717 rows and 17 columns. The total number of missing values is 37700. Missing values appear in columns like `rate`, `phone`, and `dish_liked`, so those columns need attention before grouped or numeric analysis. Categorical fields such as `location`, `rest_type`, and `listed_in(type)` describe how restaurants can be grouped, while numeric fields such as `rate`, `votes`, and `approx_cost(for two people)` support descriptive statistics.

## 6. Conclusion

- The main finding is that the dataset is a restaurant listing table that describes locations, ratings, votes, and costs.
- The evidence is the schema audit showing 51717 rows, 17 columns, 37700 total missing values and column-level unique counts.
- This matters because every later EDA step depends on knowing which columns are numeric, categorical, or identifiers.
- One limitation is that missing values exist in important analysis fields like `rate`, so results could be biased if they are ignored.
- My recommendation is to handle missing values, clean up text columns, and then continue with descriptive analysis.

## Column List

url, address, name, online_order, book_table, rate, votes, phone, location, rest_type, dish_liked, cuisines, approx_cost(for two people), reviews_list, menu_item, listed_in(type), listed_in(city)
