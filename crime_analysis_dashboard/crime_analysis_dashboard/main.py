"""
main.py
--------
Entry point for the Crime Data Analysis Dashboard.

This script runs the full pipeline:
1. Load raw data (generates sample data first if missing)
2. Clean the data
3. Print a summary analysis report to the console
4. Generate and save all charts to the output/ folder

Run from VS Code (Run > Run Without Debugging, or just press the ▶ button),
or from the terminal:
    python main.py
"""

import os
import subprocess
import sys

import pandas as pd

import data_cleaning as dc
import analysis as an
import visualize as viz


RAW_PATH = "data/crime_data.csv"


def ensure_raw_data_exists():
    if not os.path.exists(RAW_PATH):
        print("⚠️  No raw dataset found. Generating sample data first...\n")
        subprocess.run([sys.executable, "generate_sample_data.py"], check=True)
        print()


def main():
    print("🚓 CRIME DATA ANALYSIS DASHBOARD")
    print("=" * 50)

    # Step 1: Ensure we have data to work with
    ensure_raw_data_exists()

    # Step 2: Load + clean
    raw_df = dc.load_raw_data(RAW_PATH)
    cleaned_df = dc.clean_data(raw_df)
    dc.save_cleaned_data(cleaned_df)

    # Step 3: Analyze
    an.print_summary(cleaned_df)

    # Step 4: Visualize
    print("\n📈 Generating charts...")
    viz.generate_all_charts(cleaned_df)

    print("\n🎉 Done! Open the 'output' folder to view your charts.")


if __name__ == "__main__":
    main()
