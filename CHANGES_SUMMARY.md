# Changes Summary — Marketing Campaign Dataset

## Source dataset
- Original file: `marketing_campaign(1).csv`
- Original shape: 2240 rows × 29 columns
- Original missing values: 24 (all in `Income`)
- Original exact duplicate rows: 0

## Demonstration dataset
`raw_data_with_mistakes.csv` is a separate training copy. It preserves the source data while intentionally adding:
- 3 duplicate records
- inconsistent casing and whitespace in categorical columns
- mixed date representations
- two additional missing categorical values

## Cleaning actions
1. Removed 3 exact duplicate rows from the demonstration copy.
2. Renamed headers to lowercase snake_case.
3. Trimmed and standardized Education and Marital_Status values.
4. Mapped `Alone` to `Single`; mapped `Absurd` and `YOLO` to `Unknown`.
5. Parsed `Dt_Customer` into a consistent date representation.
6. Converted numeric columns to numeric types.
7. Flagged the extreme `Income` value above 300,000 as missing before imputation.
8. Filled missing `Income` using the median (51,373.00).
9. Filled missing categorical values with `Unknown`.

## Final output
- Cleaned rows: 2240
- Cleaned columns: 29
- Missing values remaining: 0
- `cleaned_data.csv` and `cleaned_data_without_data.csv` contain the final cleaned records.

## Important note
The source dataset did not contain duplicate rows. Duplicates and a few additional formatting issues were introduced only in the separate practice copy so the cleaning workflow can demonstrate the internship task requirements. No rows were removed from your untouched original file.
