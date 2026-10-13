import pandas as pd
import streamlit as st

from healthcare_insights import get_summary, load_patients


st.set_page_config(page_title="HealthLake Data Quality Dashboard", page_icon="🏥")

st.title("🏥 HealthLake Data Quality Dashboard")
st.caption("Data-quality analysis of synthetic healthcare patient data.")

patients = load_patients()
summary = get_summary()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Bronze Records", summary["total_patients"])
col2.metric("Silver Records", summary["silver_records"])
col3.metric("Duplicate IDs Removed", summary["duplicates_removed"])
col4.metric("Missing Values Found", summary["missing_values"])

st.subheader("Bronze → Silver Data Quality Results")

quality_results = pd.DataFrame(
    {
        "Metric": [
            "Records",
            "Duplicate patient IDs",
            "Missing values",
        ],
        "Bronze (Raw)": [
            summary["total_patients"],
            summary["duplicate_patient_ids"],
            summary["missing_values"],
        ],
        "Silver (Clean)": [
            summary["silver_records"],
            0,
            0,
        ],
        "Treatment": [
            "Duplicates and incomplete records removed",
            "Kept the first record for each patient ID",
            "Removed incomplete records",
        ],
    }
)

st.dataframe(quality_results, width="stretch", hide_index=True)

st.subheader("Patients by State")
state_counts = patients["state"].value_counts().reset_index()
state_counts.columns = ["State", "Patient Count"]
st.bar_chart(state_counts.set_index("State"))

st.subheader("Missing Values by Column")
missing_by_column = patients.isna().sum()
missing_by_column = missing_by_column[missing_by_column > 0]

if missing_by_column.empty:
    st.success("No missing values were found.")
else:
    st.bar_chart(missing_by_column)

st.subheader("Raw Patient Data Preview")
st.dataframe(patients, width="stretch")