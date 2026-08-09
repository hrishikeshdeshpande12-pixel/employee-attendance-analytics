from datetime import datetime, UTC

from google.cloud import bigquery

from config import PROJECT_ID, DATASET_ID, TABLE_ID
from logger import logger

client = bigquery.Client(project=PROJECT_ID)

ATTENDANCE_TABLE = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"
AUDIT_TABLE = f"{PROJECT_ID}.{DATASET_ID}.attendance_audit"


# =====================================================
# Load Attendance Data
# =====================================================

def load_dataframe_to_bigquery(df):

    logger.info("========== DATAFRAME INFO ==========")
    logger.info(df.head().to_string())
    logger.info(df.columns.tolist())
    logger.info(df.dtypes.astype(str).to_dict())

    job_config = bigquery.LoadJobConfig(
        schema=[
            bigquery.SchemaField("employee_id", "STRING"),
            bigquery.SchemaField("employee_name", "STRING"),
            bigquery.SchemaField("department", "STRING"),
            bigquery.SchemaField("date", "DATE"),
            bigquery.SchemaField("check_in", "TIME"),
            bigquery.SchemaField("check_out", "TIME"),
            bigquery.SchemaField("status", "STRING"),
        ]
    )

    job = client.load_table_from_dataframe(
        df,
        ATTENDANCE_TABLE,
        job_config=job_config
    )

    job.result()

    logger.info("Data loaded successfully into BigQuery")


# =====================================================
# Check if file was already processed
# =====================================================

def is_file_already_processed(generation):

    query = f"""
    SELECT COUNT(*) AS total
    FROM `{AUDIT_TABLE}`
    WHERE generation = @generation
      AND status = 'SUCCESS'
    """

    job_config = bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ScalarQueryParameter(
                "generation",
                "STRING",
                generation
            )
        ]
    )

    results = client.query(
        query,
        job_config=job_config
    ).result()

    row = next(results)

    return row.total > 0


# =====================================================
# Insert Audit Record
# =====================================================

def insert_audit_record(
    generation,
    filename,
    bucket,
    status,
    rows_loaded=0,
    error_message=None
):

    rows = [
        {
            "generation": generation,
            "filename": filename,
            "bucket": bucket,
            "status": status,
            "rows_loaded": rows_loaded,
            "processed_time": datetime.now(UTC).isoformat(),
            "error_message": error_message,
        }
    ]

    errors = client.insert_rows_json(
        AUDIT_TABLE,
        rows
    )

    if errors:
        logger.error(f"Audit insert failed: {errors}")
    else:
        logger.info("Audit record inserted successfully")