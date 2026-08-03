from google.cloud import bigquery
from config import PROJECT_ID, DATASET_ID, TABLE_ID



client = bigquery.Client(project=PROJECT_ID)


def load_dataframe_to_bigquery(df):
    """
    Loads a Pandas DataFrame into BigQuery.
    """

    table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

    job = client.load_table_from_dataframe(
        df,
        table_ref
    )

    job.result()

    print("Data loaded successfully into BigQuery!")