from flask import Flask
from storage_helper import download_csv
from bigquery_helper import load_dataframe_to_bigquery
from transformations import transform_attendance
from config import BUCKET_NAME

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    try:
        # Bucket name
        bucket_name = BUCKET_NAME

        # File inside the bucket
        blob_name = "incoming/attendance.csv"

        # Download CSV
        df = download_csv(bucket_name, blob_name)

        # Transform data
        df = transform_attendance(df)

        # Load into BigQuery
        load_dataframe_to_bigquery(df)

        return "ETL completed successfully! Data loaded into BigQuery."

    except Exception as e:
        return f"Error: {str(e)}", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)