from google.cloud import bigquery

PROJECT_ID = "employee-attendence-analytics"
DATASET_ID = "attendance_dw"

client = bigquery.Client(project=PROJECT_ID)

# =====================================================
# Attendance Table
# =====================================================

attendance_table_ref = f"{PROJECT_ID}.{DATASET_ID}.attendance"

attendance_schema = [
    bigquery.SchemaField("employee_id", "STRING"),
    bigquery.SchemaField("employee_name", "STRING"),
    bigquery.SchemaField("department", "STRING"),
    bigquery.SchemaField("date", "DATE"),
    bigquery.SchemaField("check_in", "TIME"),
    bigquery.SchemaField("check_out", "TIME"),
    bigquery.SchemaField("status", "STRING"),
]

attendance_table = bigquery.Table(
    attendance_table_ref,
    schema=attendance_schema
)

client.create_table(attendance_table, exists_ok=True)

print("Attendance table ready.")


# =====================================================
# Attendance Audit Table
# =====================================================

audit_table_ref = f"{PROJECT_ID}.{DATASET_ID}.attendance_audit"

audit_schema = [
    bigquery.SchemaField("generation", "STRING", mode="REQUIRED"),
    bigquery.SchemaField("filename", "STRING", mode="REQUIRED"),
    bigquery.SchemaField("bucket", "STRING", mode="REQUIRED"),
    bigquery.SchemaField("status", "STRING", mode="REQUIRED"),
    bigquery.SchemaField("rows_loaded", "INTEGER"),
    bigquery.SchemaField("processed_time", "TIMESTAMP", mode="REQUIRED"),
    bigquery.SchemaField("error_message", "STRING"),
]

audit_table = bigquery.Table(
    audit_table_ref,
    schema=audit_schema
)

client.create_table(audit_table, exists_ok=True)

print("Attendance audit table ready.")