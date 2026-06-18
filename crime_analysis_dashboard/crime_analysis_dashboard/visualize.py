"""
visualize.py
-------------
Generates all charts for the Crime Data Analysis Dashboard using
Matplotlib, and saves them as PNG files into the output/ folder.

Charts produced:
1. Bar chart - Number of crimes by year
2. Bar chart - Most common crime types
3. Pie chart - Crime distribution by state
4. Bar chart - Top 10 cities by crime count
5. Line chart - Monthly crime trend (seasonality)
6. Pie chart - Arrest made vs not made
"""

import os
import matplotlib.pyplot as plt
import pandas as pd

import analysis as an

OUTPUT_DIR = "output"
plt.style.use("seaborn-v0_8-darkgrid")


def ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def plot_crimes_by_year(df):
    data = an.crimes_by_year(df)
    plt.figure(figsize=(10, 6))
    plt.bar(data.index.astype(str), data.values, color="#4C72B0")
    plt.title("Number of Crimes by Year", fontsize=14, fontweight="bold")
    plt.xlabel("Year")
    plt.ylabel("Number of Crimes")
    plt.xticks(rotation=45)
    plt.tight_layout()
    path = f"{OUTPUT_DIR}/1_crimes_by_year.png"
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"📊 Saved: {path}")


def plot_crimes_by_type(df):
    data = an.crimes_by_type(df)
    plt.figure(figsize=(10, 6))
    colors = plt.cm.tab10.colors
    plt.bar(data.index, data.values, color=colors[: len(data)])
    plt.title("Most Common Crime Types", fontsize=14, fontweight="bold")
    plt.xlabel("Crime Type")
    plt.ylabel("Number of Cases")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    path = f"{OUTPUT_DIR}/2_crimes_by_type.png"
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"📊 Saved: {path}")


def plot_crimes_by_state_pie(df):
    data = an.crimes_by_state(df)
    plt.figure(figsize=(8, 8))
    plt.pie(
        data.values,
        labels=data.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=plt.cm.Pastel1.colors,
    )
    plt.title("Crime Distribution by State", fontsize=14, fontweight="bold")
    plt.tight_layout()
    path = f"{OUTPUT_DIR}/3_crimes_by_state_pie.png"
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"📊 Saved: {path}")


def plot_top_cities(df):
    data = an.crimes_by_city(df, top_n=10)
    plt.figure(figsize=(10, 6))
    plt.barh(data.index[::-1], data.values[::-1], color="#55A868")
    plt.title("Top 10 Cities by Crime Count", fontsize=14, fontweight="bold")
    plt.xlabel("Number of Crimes")
    plt.tight_layout()
    path = f"{OUTPUT_DIR}/4_top_cities.png"
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"📊 Saved: {path}")


def plot_monthly_trend(df):
    data = an.monthly_trend(df)
    plt.figure(figsize=(10, 6))
    plt.plot(data.index, data.values, marker="o", color="#C44E52", linewidth=2)
    plt.title("Average Monthly Crime Trend (Seasonality)", fontsize=14, fontweight="bold")
    plt.xlabel("Month")
    plt.ylabel("Number of Crimes")
    plt.xticks(rotation=45)
    plt.tight_layout()
    path = f"{OUTPUT_DIR}/5_monthly_trend.png"
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"📊 Saved: {path}")


def plot_arrest_rate_pie(df):
    if "arrest_made" not in df.columns:
        return
    counts = df["arrest_made"].dropna().value_counts()
    if counts.empty:
        return
    plt.figure(figsize=(7, 7))
    plt.pie(
        counts.values,
        labels=counts.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=["#8172B2", "#CCB974"],
    )
    plt.title("Arrest Made vs Not Made", fontsize=14, fontweight="bold")
    plt.tight_layout()
    path = f"{OUTPUT_DIR}/6_arrest_rate_pie.png"
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"📊 Saved: {path}")


def generate_all_charts(df):
    ensure_output_dir()
    plot_crimes_by_year(df)
    plot_crimes_by_type(df)
    plot_crimes_by_state_pie(df)
    plot_top_cities(df)
    plot_monthly_trend(df)
    plot_arrest_rate_pie(df)
    print(f"\n✅ All charts saved in the '{OUTPUT_DIR}/' folder.")


if __name__ == "__main__":
    df = pd.read_csv("data/cleaned_crime_data.csv", parse_dates=["date"])
    generate_all_charts(df)
