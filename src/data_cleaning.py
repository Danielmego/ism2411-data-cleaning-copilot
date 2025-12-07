"""
Cleans messy sales data and outputs a cleaned CSV.
"""

import pandas as pd

# WHAT: Load raw CSV
# WHY: Read everything as text to prevent parsing errors
def load_data(file_path):
    df = pd.read_csv(file_path, dtype=str)
    return df


# WHAT: Standardize column names
# WHY: Makes column names consistent and easy to use
def clean_column_names(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    return df


# WHAT: Clean product names and categories
# WHY: Raw data contains extra spaces and quotation marks
def clean_text(df):
    for col in ["prodname", "category"]:
        if col in df.columns:
            df[col] = df[col].str.replace('"', '').str.strip().str.lower()
    return df


# WHAT: Convert price and quantity to numbers
# WHY: Needed for calculations and validation
def convert_numbers(df):
    df["price"] = pd.to_numeric(df["price"].str.replace(" ", ""), errors="coerce")
    df["qty"] = pd.to_numeric(df["qty"].str.replace(" ", ""), errors="coerce")
    return df


# WHAT: Handle missing values
# WHY: Decide a consistent rule for incomplete rows
def handle_missing(df):
    df = df.dropna(subset=["price", "qty"], how="all")
    df["price"] = df["price"].fillna(df["price"].median())
    df["qty"] = df["qty"].fillna(df["qty"].median())
    return df


# WHAT: Remove invalid rows
# WHY: Negative quantities or prices are data entry errors
def remove_invalid(df):
    df = df[df["price"] >= 0]
    df = df[df["qty"] >= 0]
    return df


if __name__ == "__main__":
    raw = "data/raw/sales_data_raw.csv"
    clean = "data/processed/sales_data_clean.csv"

    df = load_data(raw)
    df = clean_column_names(df)
    df = clean_text(df)
    df = convert_numbers(df)
    df = handle_missing(df)
    df = remove_invalid(df)
    df = df.drop_duplicates()

    df.to_csv(clean, index=False)
    print("Cleaning complete. Preview:")
    print(df.head())
