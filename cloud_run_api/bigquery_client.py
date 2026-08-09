from google.cloud import bigquery
from config import PROJECT_ID

# Create BigQuery client
client = bigquery.Client(project=PROJECT_ID)


def execute_query(query: str, parameters=None):
    """
    Executes a SQL query on BigQuery
    and returns the result as a Pandas DataFrame.
    """

    job_config = None

    if parameters:
        query_parameters = []

        for param in parameters:
            query_parameters.append(
                bigquery.ScalarQueryParameter(
                    param["name"],
                    param["parameterType"]["type"],
                    param["parameterValue"]["value"],
                )
            )

        job_config = bigquery.QueryJobConfig(
            query_parameters=query_parameters
        )

    query_job = client.query(
        query,
        job_config=job_config,
    )

    dataframe = query_job.to_dataframe()

    return dataframe