"""
generate_sample_data.py
------------------------
Generates a realistic, slightly messy sample crime dataset (CSV) so the
dashboard works immediately without needing to download anything.

If you already have a real crime dataset (e.g. from Kaggle, data.gov,
or your local police department's open data portal), just place it in
the data/ folder as 'crime_data.csv' and skip running this script.

Run:
    python generate_sample_data.py
"""

import csv
import random
from datetime import datetime, timedelta

random.seed(42)

STATES_CITIES = {
    "California": ["Los Angeles", "San Francisco", "San Diego", "Sacramento"],
    "Texas": ["Houston", "Dallas", "Austin", "San Antonio"],
    "New York": ["New York City", "Buffalo", "Albany", "Rochester"],
    "Florida": ["Miami", "Orlando", "Tampa", "Jacksonville"],
    "Illinois": ["Chicago", "Springfield", "Peoria"],
    "Ohio": ["Columbus", "Cleveland", "Cincinnati"],
    "Georgia": ["Atlanta", "Savannah", "Augusta"],
    "Washington": ["Seattle", "Spokane", "Tacoma"],
}

CRIME_TYPES = [
    "Theft", "Burglary", "Assault", "Robbery", "Vandalism",
    "Drug Offense", "Fraud", "Vehicle Theft", "Homicide", "Arson",
]

# Weight crime types so the distribution looks realistic (theft most common)
CRIME_WEIGHTS = [25, 15, 14, 10, 12, 10, 7, 9, 2, 3]

START_DATE = datetime(2015, 1, 1)
END_DATE = datetime(2024, 12, 31)
NUM_RECORDS = 12000


def random_date(start, end):
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)


def maybe_messy(value, dirty_chance=0.03):
    """Occasionally introduce missing values / inconsistent casing to
    simulate a real-world messy dataset (good for the cleaning step)."""
    if random.random() < dirty_chance:
        return random.choice(["", "NA", "unknown", None])
    return value


def main():
    rows = []
    for i in range(1, NUM_RECORDS + 1):
        state = random.choice(list(STATES_CITIES.keys()))
        city = random.choice(STATES_CITIES[state])
        crime_type = random.choices(CRIME_TYPES, weights=CRIME_WEIGHTS, k=1)[0]
        date = random_date(START_DATE, END_DATE)

        # Randomly vary casing/format to simulate messy real data
        crime_type_raw = crime_type
        if random.random() < 0.1:
            crime_type_raw = crime_type.upper()
        elif random.random() < 0.1:
            crime_type_raw = crime_type.lower()

        row = {
            "case_id": f"CR{i:06d}",
            "date": date.strftime("%Y-%m-%d"),
            "crime_type": maybe_messy(crime_type_raw),
            "state": maybe_messy(state),
            "city": maybe_messy(city),
            "arrest_made": maybe_messy(random.choice(["Yes", "No"]), dirty_chance=0.02),
        }
        rows.append(row)

    # Add a few exact duplicate rows on purpose (common in real data dumps)
    for _ in range(50):
        rows.append(random.choice(rows).copy())

    fieldnames = ["case_id", "date", "crime_type", "state", "city", "arrest_made"]
    out_path = "data/crime_data.csv"
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"✅ Generated {len(rows)} sample crime records -> {out_path}")


if __name__ == "__main__":
    main()
