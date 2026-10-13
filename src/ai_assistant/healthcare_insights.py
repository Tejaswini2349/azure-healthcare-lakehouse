from pathlib import Path
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT_DIR / "data" / "raw" / "patients.csv"


def load_patients():
    return pd.read_csv(DATA_PATH)


def get_summary():
    patients = load_patients()

    duplicate_patient_ids = int(
        patients.duplicated(subset=["patient_id"]).sum()
    )

    silver_patients = (
        patients
        .drop_duplicates(subset=["patient_id"])
        .dropna()
    )

    return {
        "total_patients": len(patients),
        "unique_patients": patients["patient_id"].nunique(),
        "states": patients["state"].nunique(),
        "missing_values": int(patients.isna().sum().sum()),
        "duplicate_patient_ids": duplicate_patient_ids,
        "silver_records": len(silver_patients),
        "duplicates_removed": duplicate_patient_ids,
        "records_removed_for_missing_values": int(
            len(patients.drop_duplicates(subset=["patient_id"])) - len(silver_patients)
        ),
    }