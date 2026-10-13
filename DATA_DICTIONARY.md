# HealthLake Data Dictionary

| Column | Description | Data Quality Rule |
|---|---|---|
| patient_id | Unique identifier for each patient | Must be present and unique |
| first_name | Patient first name | Must not be missing |
| last_name | Patient last name | Must not be missing |
| date_of_birth | Patient date of birth | Must be present and a valid date |
| gender | Patient gender | Must not be missing |
| city | Patient city | Must not be missing |
| state | Patient state code | Must not be missing |
| email | Patient email address | Must be present and contain `@` |
| source_system | System where the record originated | Must not be missing |
| ingestion_date | Date the record entered the pipeline | Must be present and a valid date |
| data_quality_status | Validation status assigned in the Silver layer | `Valid` for cleaned records |