from google.cloud import bigquery

# Replace with your project ID
PROJECT_ID = "employee-attendence-analytics"

# Dataset and table names
DATASET_ID = "attendance_dw"
TABLE_ID = "attendance"

client = bigquery.Client(project=PROJECT_ID)

table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

schema = [
    bigquery.SchemaField("employee_id", "INTEGER", mode="REQUIRED"),
    bigquery.SchemaField("employee_name", "STRING", mode="REQUIRED"),
    bigquery.SchemaField("date", "DATE", mode="REQUIRED"),
    bigquery.SchemaField("check_in", "TIME", mode="REQUIRED"),
    bigquery.SchemaField("check_out", "TIME", mode="REQUIRED"),
]

table = bigquery.Table(table_ref, schema=schema)

try:
    client.create_table(table)
    print(f"Table '{TABLE_ID}' created successfully!")

except Exception as e:
    print(e)