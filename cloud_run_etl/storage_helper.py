from google.cloud import storage
import pandas as pd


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

    return df