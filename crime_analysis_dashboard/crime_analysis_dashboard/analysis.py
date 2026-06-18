"""
analysis.py
------------
Computes summary statistics from the cleaned crime dataset:
- Crimes per year
- Most common crime types
- Crime distribution by state/city
- Arrest rate
"""

import pandas as pd


def crimes_by_year(df):
    return df.groupby("year").size().sort_index()


def crimes_by_type(df, top_n=None):
    counts = df["crime_type"].value_counts()
    return counts.head(top_n) if top_n else counts


def crimes_by_state(df, top_n=None):
    counts = df["state"].value_counts()
    return counts.head(top_n) if top_n else counts


def crimes_by_city(df, top_n=10):
    return df["city"].value_counts().head(top_n)


def arrest_rate(df):
    if "arrest_made" not in df.columns:
        return None
    valid = df["arrest_made"].dropna()
    if valid.empty:
        return None
    return (valid == "Yes").mean() * 100


def monthly_trend(df):
    """Average number of crimes per month (across all years), ordered Jan-Dec."""
    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ]
    counts = df["month_name"].value_counts().reindex(month_order)
    return counts


def print_summary(df):
    print("\n" + "=" * 50)
    print("CRIME DATA SUMMARY REPORT")
    print("=" * 50)

    print(f"\nTotal records analyzed: {len(df):,}")
    print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")
    print(f"States covered: {df['state'].nunique()}")
    print(f"Cities covered: {df['city'].nunique()}")

    print("\n--- Crimes by Year ---")
    print(crimes_by_year(df).to_string())

    print("\n--- Top 5 Most Common Crime Types ---")
    print(crimes_by_type(df, top_n=5).to_string())

    print("\n--- Top 5 States by Crime Count ---")
    print(crimes_by_state(df, top_n=5).to_string())

    print("\n--- Top 5 Cities by Crime Count ---")
    print(crimes_by_city(df, top_n=5).to_string())

    rate = arrest_rate(df)
    if rate is not None:
        print(f"\n--- Overall Arrest Rate: {rate:.1f}% ---")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    df = pd.read_csv("data/cleaned_crime_data.csv", parse_dates=["date"])
    print_summary(df)
