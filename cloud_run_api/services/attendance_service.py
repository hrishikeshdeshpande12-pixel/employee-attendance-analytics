import pandas as pd
from datetime import date, datetime, time

from bigquery_client import execute_query
from config import PROJECT_ID, DATASET_ID, TABLE_ID


def serialize_dataframe(df):
    """
    Convert DataFrame into JSON serializable records.
    """

    records = []

    for row in df.to_dict(orient="records"):

        clean_row = {}

        for key, value in row.items():

            if pd.isna(value):
                clean_row[key] = None

            elif isinstance(value, pd.Timestamp):
                clean_row[key] = value.strftime("%Y-%m-%d")

            elif isinstance(value, datetime):
                clean_row[key] = value.strftime("%Y-%m-%d %H:%M:%S")

            elif isinstance(value, date):
                clean_row[key] = value.strftime("%Y-%m-%d")

            elif isinstance(value, time):
                clean_row[key] = value.strftime("%H:%M:%S")

            else:
                clean_row[key] = value

        records.append(clean_row)

    return records


def get_all_attendance():
    """
    Fetch all attendance records.
    """

    query = f"""
        SELECT *
        FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}`
        ORDER BY date DESC
    """

    df = execute_query(query)

    return serialize_dataframe(df)


def get_employee_attendance(employee_id):
    """
    Fetch attendance of a single employee.
    """

    query = f"""
        SELECT *
        FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}`
        WHERE employee_id = @employee_id
        ORDER BY date DESC
    """

    parameters = [
        {
            "name": "employee_id",
            "parameterType": {"type": "STRING"},
            "parameterValue": {"value": employee_id},
        }
    ]

    df = execute_query(query, parameters)

    return serialize_dataframe(df)

def get_attendance_by_date(attendance_date):
    """
    Fetch attendance for a specific date.
    """

    query = f"""
        SELECT *
        FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}`
        WHERE date = @attendance_date
        ORDER BY employee_id
    """

    parameters = [
        {
            "name": "attendance_date",
            "parameterType": {"type": "DATE"},
            "parameterValue": {"value": attendance_date},
        }
    ]

    df = execute_query(query, parameters)

    return serialize_dataframe(df)

def get_attendance_by_status(status):
    """
    Fetch attendance records by status.
    """

    query = f"""
        SELECT *
        FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}`
        WHERE status = @status
        ORDER BY date DESC
    """

    parameters = [
        {
            "name": "status",
            "parameterType": {"type": "STRING"},
            "parameterValue": {"value": status},
        }
    ]

    df = execute_query(query, parameters)

    return serialize_dataframe(df)

def get_attendance_by_department(department):
    """
    Fetch attendance records by department.
    """

    query = f"""
        SELECT *
        FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}`
        WHERE department = @department
        ORDER BY date DESC
    """

    parameters = [
        {
            "name": "department",
            "parameterType": {"type": "STRING"},
            "parameterValue": {"value": department},
        }
    ]

    df = execute_query(query, parameters)

    return serialize_dataframe(df)

def get_attendance_summary():
    """
    Fetch attendance summary.
    """

    query = f"""
        SELECT
            COUNT(*) AS total_records,
            COUNTIF(status = 'Present') AS present,
            COUNTIF(status = 'Late') AS late,
            COUNTIF(status = 'Absent') AS absent
        FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}`
    """

    df = execute_query(query)

    return df.to_dict(orient="records")[0]

def get_dashboard_data():
    """
    Fetch dashboard analytics.
    """

    dashboard = {}

    # Overall Summary
    summary_query = f"""
        SELECT
            COUNT(*) AS total_records,
            COUNTIF(status='Present') AS present,
            COUNTIF(status='Late') AS late,
            COUNTIF(status='Absent') AS absent
        FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}`
    """

    dashboard["summary"] = execute_query(summary_query).to_dict(
        orient="records"
    )[0]

    # Department-wise attendance count
    department_query = f"""
        SELECT
            department,
            COUNT(*) AS total_records
        FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}`
        GROUP BY department
        ORDER BY total_records DESC
    """

    dashboard["department_wise"] = execute_query(
        department_query
    ).to_dict(orient="records")

    # Status distribution
    status_query = f"""
        SELECT
            status,
            COUNT(*) AS total_records
        FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}`
        GROUP BY status
        ORDER BY total_records DESC
    """

    dashboard["status_distribution"] = execute_query(
        status_query
    ).to_dict(orient="records")

    return dashboard