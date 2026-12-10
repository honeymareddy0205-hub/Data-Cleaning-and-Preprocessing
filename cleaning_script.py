"""
Data Cleaning and Preprocessing - Marketing Campaign Dataset
Run: python cleaning_script.py
Input: raw_data_with_mistakes.csv (same folder)
Outputs: cleaned_data.csv, cleaned_data_without_data.csv, CHANGES_SUMMARY.md
"""
from pathlib import Path
import pandas as pd
import numpy as np

HERE = Path(__file__).resolve().parent
INPUT = HERE / "raw_data_with_mistakes.csv"

df = pd.read_csv(INPUT)

# 1. Remove exact duplicate rows.
before = len(df)
df = df.drop_duplicates().copy()
duplicates_removed = before - len(df)

# 2. Standardize column headers to lowercase snake_case.
df.columns = (df.columns.str.strip()
              .str.lower()
              .str.replace(r"[^a-z0-9]+", "_", regex=True)
              .str.strip("_"))

# 3. Standardize text values.
for col in ["education", "marital_status"]:
    df[col] = df[col].astype("string").str.strip()

df["education"] = df["education"].str.title()
df["marital_status"] = df["marital_status"].str.title()
df["marital_status"] = df["marital_status"].replace({
    "Alone": "Single",
    "Absurd": "Unknown",
    "Yolo": "Unknown"
})
df["education"] = df["education"].replace({"Phd": "PhD", "2N Cycle": "2n Cycle"})

# 4. Parse mixed date formats consistently.
df["dt_customer"] = pd.to_datetime(
    df["dt_customer"], format="mixed", dayfirst=True, errors="coerce"
)

# 5. Correct numeric data types and identify implausible income outlier.
numeric_cols = [
    "id", "year_birth", "income", "kidhome", "teenhome", "recency",
    "mnt_wines", "mnt_fruits", "mnt_meat_products", "mnt_fish_products",
    "mnt_sweet_products", "mnt_gold_prods", "num_deals_purchases",
    "num_web_purchases", "num_catalog_purchases", "num_store_purchases",
    "num_web_visits_month", "acceptedcmp3", "acceptedcmp4", "acceptedcmp5",
    "acceptedcmp1", "acceptedcmp2", "complain", "z_costcontact",
    "z_revenue", "response"
]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 666,666 is treated as an extreme suspect value, not silently retained.
df.loc[df["income"] > 300000, "income"] = np.nan

# 6. Handle missing values: median for Income, explicit Unknown for categories.
income_median = df["income"].median()
df["income"] = df["income"].fillna(income_median)
for col in ["education", "marital_status"]:
    df[col] = df[col].fillna("Unknown")

# Store date in a consistent ISO-like datetime string for CSV portability.
df["dt_customer"] = df["dt_customer"].dt.strftime("%Y-%m-%d")

# Save final cleaned dataset.
df.to_csv(HERE / "cleaned_data.csv", index=False)
df.to_csv(HERE / "cleaned_data_without_data.csv", index=False)

print(f"Duplicate rows removed: {duplicates_removed}")
print(f"Rows after cleaning: {len(df)}")
print(f"Columns: {len(df.columns)}")
print(f"Missing values remaining: {int(df.isna().sum().sum())}")
print(f"Income median used for imputation: {income_median:.2f}")
