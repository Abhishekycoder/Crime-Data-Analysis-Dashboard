# 🚓 Crime Data Analysis Dashboard

A beginner-friendly data analysis project that cleans crime data, analyzes
patterns, and generates visual charts — built with **Python, Pandas, and
Matplotlib**.

## 📁 Project Structure

```
crime_analysis_dashboard/
├── data/
│   ├── crime_data.csv            # raw dataset (generated or your own)
│   └── cleaned_crime_data.csv    # cleaned dataset (auto-generated)
├── output/                       # generated charts (PNG files)
├── generate_sample_data.py       # creates a realistic sample dataset
├── data_cleaning.py              # cleaning logic (missing values, duplicates, etc.)
├── analysis.py                   # summary statistics
├── visualize.py                  # chart generation (Matplotlib)
├── main.py                       # runs the full pipeline
├── requirements.txt
└── README.md
```

## 🛠 Setup (VS Code)

1. **Open the folder in VS Code**: `File > Open Folder...` → select `crime_analysis_dashboard`.
2. **Select a Python interpreter**: press `Ctrl+Shift+P` → "Python: Select Interpreter" → choose Python 3.9+.
3. **Install dependencies** — open a terminal in VS Code (`` Ctrl+` ``) and run:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Run It

**Option A — VS Code Run button:** open `main.py` and click the ▶ button
top-right (or press `F5`, which uses the included `.vscode/launch.json`).

**Option B — Terminal:**
```bash
python main.py
```

The first time you run it, there's no dataset yet, so it automatically
generates a realistic **12,000-row sample crime dataset** covering 2015–2024
across 8 U.S. states. You'll see:
1. Cleaning steps printed (missing values dropped, duplicates removed)
2. A summary report printed to the console
3. Six charts saved to `output/`

## 📊 Using Your Own Dataset

Drop your own CSV at `data/crime_data.csv` with (at least) these columns,
then run `python main.py`:

| column        | example      |
|---------------|--------------|
| `date`        | 2023-04-15   |
| `crime_type`  | Theft        |
| `state`       | California   |
| `city`        | Los Angeles  |
| `arrest_made` | Yes / No     |

Good real-world sources: [Kaggle crime datasets](https://www.kaggle.com/datasets?search=crime),
[data.gov](https://catalog.data.gov/dataset?q=crime), or your local police
department's open data portal. You may need to rename columns to match the
ones above — `data_cleaning.py` expects exactly these names.

## 📈 Charts Generated

| File | Description |
|------|--------------|
| `1_crimes_by_year.png` | Bar chart — crime volume trend over the years |
| `2_crimes_by_type.png` | Bar chart — most common crime types |
| `3_crimes_by_state_pie.png` | Pie chart — crime share by state |
| `4_top_cities.png` | Horizontal bar chart — top 10 cities by crime count |
| `5_monthly_trend.png` | Line chart — seasonal pattern by month |
| `6_arrest_rate_pie.png` | Pie chart — arrest made vs. not made |

## 🧹 What the Cleaning Step Does

- Converts inconsistent missing-value markers (`"NA"`, `"unknown"`, blanks) to proper nulls
- Drops rows missing essential fields (date, crime type, state, city)
- Standardizes text casing (`THEFT` / `theft` → `Theft`)
- Parses dates and extracts year/month
- Removes exact and near-duplicate records

## 🚀 Ideas to Extend This Project

- Add a **choropleth map** of crimes by state using `plotly` or `geopandas`
- Build an interactive dashboard with **Streamlit** (`pip install streamlit`)
- Add **year-over-year % change** calculations
- Filter/analyze by **time of day** if your data includes timestamps
- Add **unit tests** for the cleaning functions with `pytest`

## 🧠 Skills Practiced

- Data cleaning (handling missing values, duplicates, inconsistent formatting)
- Exploratory data analysis with Pandas (`groupby`, `value_counts`)
- Data visualization with Matplotlib (bar charts, pie charts, line charts)
- Structuring a multi-file Python project
