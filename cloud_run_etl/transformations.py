import pandas as pd


def transform_attendance(df):
    """
    Apply data transformations and data quality checks
    before loading into BigQuery.
    """

    # ==========================================
    # Required Columns Check
    # ==========================================

    required_columns = [
        "employee_id",
        "employee_name",
        "department",
        "date",
        "check_in",
        "check_out",
        "status",
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # ==========================================
    # Employee ID Validation
    # ==========================================

    if df["employee_id"].isnull().any():
        raise ValueError("employee_id contains NULL values.")

    if df["employee_id"].duplicated().any():
        raise ValueError("Duplicate employee_id found.")

    df["employee_id"] = df["employee_id"].astype(str)

    # ==========================================
    # Date Conversion
    # ==========================================

    df["date"] = pd.to_datetime(
        df["date"],
        format="%Y-%m-%d",
        errors="raise"
    ).dt.date

    # ==========================================
    # Time Conversion
    # ==========================================

    df["check_in"] = pd.to_datetime(
        df["check_in"],
        format="%H:%M:%S",
        errors="coerce"
    ).dt.time

    df["check_out"] = pd.to_datetime(
        df["check_out"],
        format="%H:%M:%S",
        errors="coerce"
    ).dt.time

    # ==========================================
    # Validate Present/Late Employees
    # ==========================================

    missing_time = (
        df["status"].isin(["Present", "Late"])
        &
        (
            df["check_in"].isnull()
            |
            df["check_out"].isnull()
        )
    )

    if missing_time.any():
        raise ValueError(
            "Present/Late employees must have check-in and check-out time."
        )

    # ==========================================
    # Debug Logs
    # ==========================================

    print(df.dtypes)
    print(df.head())

    return df