import csv
import random
from datetime import date, timedelta
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
OUTPUT_PATH = ROOT_DIR / "data" / "raw" / "patients.csv"

FIRST_NAMES = ["Ava", "Liam", "Mia", "Noah", "Emma", "Ethan", "Olivia", "Lucas"]
LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis"]
CITIES = [
    ("Kansas City", "MO"),
    ("Overland Park", "KS"),
    ("Austin", "TX"),
    ("Seattle", "WA"),
    ("Chicago", "IL"),
    ("New York", "NY"),
]
SOURCE_SYSTEMS = ["EHR", "Claims", "PatientPortal"]


def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))


def create_patient(index):
    first_name = random.choice(FIRST_NAMES)
    last_name = random.choice(LAST_NAMES)
    city, state = random.choice(CITIES)

    return {
        "patient_id": f"PAT{index:04d}",
        "first_name": first_name,
        "last_name": last_name,
        "date_of_birth": random_date(date(1940, 1, 1), date(2005, 12, 31)).isoformat(),
        "gender": random.choice(["Female", "Male", "Non-binary"]),
        "city": city,
        "state": state,
        "email": f"{first_name.lower()}.{last_name.lower()}{index}@example.com",
        "source_system": random.choice(SOURCE_SYSTEMS),
        "ingestion_date": date.today().isoformat(),
    }


def main():
    random.seed(42)

    valid_records = [create_patient(index) for index in range(1, 281)]
    duplicate_records = [dict(record) for record in random.sample(valid_records, 10)]

    missing_records = [create_patient(index) for index in range(281, 291)]
    missing_columns = [
        "email", "city", "gender", "state", "date_of_birth",
        "email", "city", "gender", "state", "email",
    ]

    for record, column in zip(missing_records, missing_columns):
        record[column] = ""

    records = valid_records + duplicate_records + missing_records
    random.shuffle(records)

    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)

    print(f"Created {len(records)} synthetic patient records.")
    print("Includes 10 duplicates and 10 records with missing values.")


if __name__ == "__main__":
    main()