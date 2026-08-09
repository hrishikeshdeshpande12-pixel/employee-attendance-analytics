from flask import Blueprint, jsonify

from services.attendance_service import (
    get_all_attendance,
    get_employee_attendance,
    get_attendance_by_date,
    get_attendance_by_status,
    get_attendance_by_department,
    get_attendance_summary,
    get_dashboard_data,
)
api = Blueprint("api", __name__)


@api.route("/health", methods=["GET"])
def health():
    """
    Health check endpoint.
    """
    return jsonify(
        {
            "status": "success",
            "message": "Attendance API is running."
        }
    ), 200


@api.route("/attendance", methods=["GET"])
def attendance():
    """
    Fetch all attendance records.
    """
    data = get_all_attendance()

    return jsonify(data), 200


@api.route("/attendance/<employee_id>", methods=["GET"])
def employee_attendance(employee_id):
    """
    Fetch attendance of a single employee.
    """
    data = get_employee_attendance(employee_id)

    return jsonify(data), 200

@api.route("/attendance/date/<attendance_date>", methods=["GET"])
def attendance_by_date(attendance_date):
    """
    Fetch attendance for a specific date.
    """

    data = get_attendance_by_date(attendance_date)

    return jsonify(data), 200

@api.route("/attendance/status/<status>", methods=["GET"])
def attendance_by_status(status):
    """
    Fetch attendance by status.
    """

    data = get_attendance_by_status(status)

    return jsonify(data), 200

@api.route("/attendance/department/<department>", methods=["GET"])
def attendance_by_department(department):
    """
    Fetch attendance by department.
    """

    data = get_attendance_by_department(department)

    return jsonify(data), 200

@api.route("/summary", methods=["GET"])
def attendance_summary():
    """
    Attendance summary.
    """

    data = get_attendance_summary()

    return jsonify(data), 200

@api.route("/dashboard", methods=["GET"])
def dashboard():
    """
    Dashboard analytics.
    """

    data = get_dashboard_data()

    return jsonify(data), 200