from google.cloud import storage
import pandas as pd
from logger import logger


def download_csv(bucket_name, blob_name):
    """
    Downloads a CSV file from Cloud Storage
    and returns it as a Pandas DataFrame.
    """

    # Create Storage client
    client = storage.Client(project="employee-attendence-analytics")

    # Get bucket
    bucket = client.bucket(bucket_name)

    # Get file (blob)
    blob = bucket.blob(blob_name)

    # Download as text
    csv_data = blob.download_as_text()

    # Convert CSV text into DataFrame
    df = pd.read_csv(pd.io.common.StringIO(csv_data))

    logger.info(f"CSV contains {len(df)} rows")

    return df

def move_blob(bucket_name, source_blob_name, destination_blob_name):
    """
    Move a file inside the same bucket.
    """

    client = storage.Client(project="employee-attendence-analytics")

    bucket = client.bucket(bucket_name)

    source_blob = bucket.blob(source_blob_name)

    bucket.copy_blob(
        source_blob,
        bucket,
        destination_blob_name
    )

    source_blob.delete()

    logger.info(
        f"Moved {source_blob_name} -> {destination_blob_name}"
    )