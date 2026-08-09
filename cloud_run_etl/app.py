from flask import Flask, request
from google.api_core.exceptions import NotFound

from config import BUCKET_NAME
from storage_helper import download_csv, move_blob
from transformations import transform_attendance
from bigquery_helper import (
    load_dataframe_to_bigquery,
    is_file_already_processed,
    insert_audit_record,
)
from logger import logger

app = Flask(__name__)


def run_etl(bucket_name, blob_name, generation):
    logger.info("========== Starting ETL Pipeline ==========")

    logger.info(f"Bucket Name: {bucket_name}")
    logger.info(f"File Name: {blob_name}")

    try:
        # -----------------------------
        # Extract
        # -----------------------------
        logger.info("Extract Phase Started")
        df = download_csv(bucket_name, blob_name)
        logger.info("Extract Phase Completed")

        # -----------------------------
        # Transform
        # -----------------------------
        logger.info("Transform Phase Started")
        df = transform_attendance(df)
        logger.info("Transform Phase Completed")

        # -----------------------------
        # Load
        # -----------------------------
        logger.info("Load Phase Started")
        load_dataframe_to_bigquery(df)
        logger.info("Load Phase Completed")

        # -----------------------------
        # Audit Success
        # -----------------------------
        insert_audit_record(
            generation=generation,
            filename=blob_name,
            bucket=bucket_name,
            status="SUCCESS",
            rows_loaded=len(df),
        )

        # -----------------------------
        # Move file to processed
        # -----------------------------
        processed_blob = blob_name.replace(
            "incoming/",
            "processed/"
        )

        move_blob(
            bucket_name=bucket_name,
            source_blob_name=blob_name,
            destination_blob_name=processed_blob
        )

        logger.info("File moved to processed folder")

        logger.info("========== ETL Pipeline Completed Successfully ==========")

    except NotFound:
        logger.warning(
            f"File {blob_name} no longer exists. "
            "Ignoring stale duplicate event."
        )
        return

    except Exception as e:

        logger.error(f"ETL Pipeline Failed: {str(e)}")

        # -----------------------------
        # Audit Failure
        # -----------------------------
        try:
            insert_audit_record(
                generation=generation,
                filename=blob_name,
                bucket=bucket_name,
                status="FAILED",
                rows_loaded=0,
                error_message=str(e),
            )
        except Exception as audit_error:
            logger.error(
                f"Failed to write audit record: {audit_error}"
            )

        # -----------------------------
        # Move file to failed folder
        # -----------------------------
        try:
            failed_blob = blob_name.replace(
                "incoming/",
                "failed/"
            )

            move_blob(
                bucket_name=bucket_name,
                source_blob_name=blob_name,
                destination_blob_name=failed_blob
            )

            logger.info("File moved to failed folder")

        except Exception as move_error:
            logger.error(
                f"Unable to move file to failed folder: {move_error}"
            )

        raise


@app.route("/", methods=["GET", "POST"])
def home():

    try:

        # ---------------------------------
        # Manual Testing
        # ---------------------------------
        if request.method == "GET":

            bucket_name = BUCKET_NAME

            blob_name = request.args.get(
                "blob_name",
                "incoming/attendance.csv"
            )

            generation = "manual-test"

            run_etl(
                bucket_name,
                blob_name,
                generation
            )

            return "ETL completed successfully!"

        # ---------------------------------
        # Eventarc Trigger
        # ---------------------------------
        event = request.get_json()

        logger.info(f"Received Event: {event}")

        bucket_name = event["bucket"]
        blob_name = event["name"]
        generation = event["generation"]

        # Process only incoming files
        if not blob_name.startswith("incoming/"):
            logger.info(f"Skipping file: {blob_name}")
            return "File ignored.", 200

        # Duplicate event check
        if is_file_already_processed(generation):
            logger.info(
                f"Skipping duplicate event. Generation: {generation}"
            )
            return "Already processed.", 200

        run_etl(
            bucket_name,
            blob_name,
            generation
        )

        return "Event processed successfully."

    except Exception as e:
        logger.error(str(e))
        return f"Error: {str(e)}", 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)