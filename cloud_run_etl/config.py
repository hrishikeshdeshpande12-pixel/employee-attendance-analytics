import os

# Google Cloud Project
PROJECT_ID = os.getenv(
    "PROJECT_ID",
    "employee-attendence-analytics"
)

# Cloud Storage Bucket
BUCKET_NAME = os.getenv(
    "BUCKET_NAME",
    "employee-attendence-data"
)

# BigQuery Dataset
DATASET_ID = os.getenv(
    "DATASET_ID",
    "attendance_dw"
)

# BigQuery Table
TABLE_ID = os.getenv(
    "TABLE_ID",
    "attendance"
)