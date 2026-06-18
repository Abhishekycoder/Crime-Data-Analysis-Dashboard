"""
data_cleaning.py
-----------------
Handles loading and cleaning the raw crime dataset:
- Standardizes text casing
- Handles missing/invalid values
- Removes duplicate records
- Parses dates and extracts year/month
- Saves a cleaned copy to data/cleaned_crime_data.csv
"""

import pandas as pd
import os


def load_raw_data(filepath="data/crime_data.csv"):
    """Load the raw CSV file into a DataFrame."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(
            f"Could not find '{filepath}'.\n"
            f"Run 'python generate_sample_data.py' first, "
            f"or place your own CSV at that path."
        )
    df = pd.read_csv(filepath)
    print(f"📥 Loaded raw data: {df.shape[0]} rows, {df.shape[1]} columns")
    return df


def clean_data(df):
    """Clean and standardize the crime dataset."""
    df = df.copy()

    # --- Standardize missing-value markers ---
    df.replace(["NA", "na", "unknown", "Unknown", "", " "], pd.NA, inplace=True)

    # --- Drop rows missing essential fields ---
    essential_cols = ["date", "crime_type", "state", "city"]
    before = len(df)
    df.dropna(subset=essential_cols, inplace=True)
    print(f"🧹 Dropped {before - len(df)} rows with missing essential fields")

    # --- Standardize text casing (Title Case) ---
    for col in ["crime_type", "state", "city"]:
        df[col] = df[col].astype(str).str.strip().str.title()

    # --- Standardize arrest_made column ---
    if "arrest_made" in df.columns:
        df["arrest_made"] = df["arrest_made"].astype(str).str.strip().str.title()
        df["arrest_made"] = df["arrest_made"].replace({"Nan": pd.NA})

    # --- Parse dates ---
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    before = len(df)
    df.dropna(subset=["date"], inplace=True)
    print(f"🧹 Dropped {before - len(df)} rows with invalid dates")

    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["month_name"] = df["date"].dt.month_name()

    # --- Remove duplicate records ---
    before = len(df)
    df.drop_duplicates(subset=["case_id"], keep="first", inplace=True)
    df.drop_duplicates(
        subset=["date", "crime_type", "state", "city"], keep="first", inplace=True
    )
    print(f"🧹 Removed {before - len(df)} duplicate records")

    df.reset_index(drop=True, inplace=True)
    print(f"✅ Final cleaned dataset: {df.shape[0]} rows")
    return df


def save_cleaned_data(df, filepath="data/cleaned_crime_data.csv"):
    df.to_csv(filepath, index=False)
    print(f"💾 Saved cleaned data -> {filepath}")


if __name__ == "__main__":
    raw_df = load_raw_data()
    cleaned_df = clean_data(raw_df)
    save_cleaned_data(cleaned_df)
