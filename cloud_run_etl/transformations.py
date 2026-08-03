import pandas as pd


def transform_attendance(df):
    """
    Apply data transformations before loading into BigQuery.
    """

    # Convert date column
    df["date"] = pd.to_datetime(df["date"]).dt.date

    # Convert time columns
    df["check_in"] = pd.to_datetime(
        df["check_in"],
        format="%H:%M"
    ).dt.time

    df["check_out"] = pd.to_datetime(
        df["check_out"],
        format="%H:%M"
    ).dt.time

    return df