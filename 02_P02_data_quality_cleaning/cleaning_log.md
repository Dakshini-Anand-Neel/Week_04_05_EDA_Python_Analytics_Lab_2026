# Cleaning Log - Zomato Dataset

* **Action:** Dropped duplicate rows.
* **Reason:** Exact duplicate entries inflate restaurant counts and skew statistical analysis.
* **Action:** Converted `approx_cost(for two people)` to numeric.
* **Reason:** Cost was stored as a text string with commas, preventing mathematical operations.
* **Action:** Converted `rate` to numeric.
* **Reason:** Ratings contained text characters like "/5", "NEW", and "-" which needed to be removed to calculate valid averages.