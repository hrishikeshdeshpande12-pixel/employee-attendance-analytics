# Power BI – Employee Attendance Analytics

This folder contains the Power BI dashboard developed for the **Employee Attendance Analytics** project.

The dashboard consumes attendance data from a REST API hosted on **Google Cloud Run** and provides interactive analytics for employee attendance, departments, attendance status, and attendance trends.

---

## Dashboard

### Employee Attendance Analytics Dashboard

The completed dashboard screenshot is shown below:

![Employee Attendance Analytics Dashboard](screenshots/attendance_overview.png)

> **Dashboard screenshot:** `screenshots/attendance_overview.png`

The screenshot is included in this repository so the dashboard can be viewed directly from GitHub without opening the Power BI `.pbix` file.

---

## Data Flow

The Power BI dashboard is part of an end-to-end cloud data engineering and analytics pipeline.

```text
Google Cloud Storage
        |
        | File Upload
        v
   Cloud Run ETL
        |
        | Data Processing
        v
     BigQuery
        |
        | SQL Queries
        v
  Cloud Run REST API
        |
        | GET /attendance
        v
      Power BI
        |
        v
 Interactive Dashboard
```

Power BI consumes the detailed attendance records from the `/attendance` REST API and performs the required calculations, filtering, and visualization.

---

## Dashboard Features

The dashboard provides the following key metrics and visualizations.

### KPI Cards

- Total Employees
- Present Employees
- Late Employees
- Absent Employees

### Visualizations

- Employees by Department
- Attendance Status Distribution
- Attendance Trend by Date

### Interactive Filters

- Department Filter
- Status Filter
- Date Filter

The filters allow users to dynamically analyze attendance data based on different departments, attendance statuses, and dates.

---

## REST API

The Power BI dashboard is connected to the Employee Attendance REST API hosted on Google Cloud Run.

### Primary Data Endpoint

```text
GET /attendance
```

This endpoint provides the detailed attendance records used by Power BI.

### Additional API Endpoints

The project also provides the following REST API endpoints:

```text
GET /attendance/<employee_id>
GET /attendance/date/<date>
GET /attendance/status/<status>
GET /attendance/department/<department>
GET /summary
GET /dashboard
```

These endpoints can be consumed by applications, Postman, frontend applications, or other analytics tools.

The Power BI dashboard primarily uses the detailed `/attendance` endpoint because Power BI can perform the required aggregations, filtering, and analysis directly on the attendance dataset.

---

## Attendance Data

The dashboard works with attendance records containing fields such as:

```text
employee_id
employee_name
department
date
check_in
check_out
status
```

Example:

| employee_id | employee_name | department | date | check_in | check_out | status |
|---|---|---|---|---|---|---|
| EMP1091 | Employee 1091 | IT | 2026-08-01 | 09:05:00 | 18:00:00 | Present |

---

## Power BI Data Transformation

The attendance API returns JSON data.

Power Query is used to:

1. Connect to the Cloud Run REST API.
2. Parse the JSON response.
3. Convert the API response into a table.
4. Expand the attendance records.
5. Set appropriate data types.
6. Load the transformed data into the Power BI data model.

The main fields are converted to appropriate Power BI data types:

| Field | Power BI Type |
|---|---|
| check_in | Time |
| check_out | Time |
| date | Date |
| department | Text |
| employee_id | Text |
| employee_name | Text |
| status | Text |

---

## Power BI Measures

The dashboard uses DAX measures to calculate attendance metrics dynamically.

### Attendance Count

```DAX
Attendance Count =
COUNTROWS(attendance)
```

Additional measures are used to calculate present, late, absent, and employee-level attendance metrics.

Because these calculations are performed in Power BI, the dashboard automatically updates when users apply filters.

---

## Dashboard Analysis

The dashboard allows users to analyze:

### Overall Attendance

Users can quickly see the distribution between:

- Present
- Late
- Absent

### Department Analysis

The department visualization shows attendance records distributed across departments such as:

- IT
- HR
- Finance
- Sales
- Marketing
- Admin
- Legal
- Operations

### Attendance Trends

The attendance trend visualization allows users to observe changes in attendance records over time.

### Interactive Analysis

Users can combine filters to answer questions such as:

- How many employees are present in the IT department?
- How many employees were late on a particular date?
- How does attendance vary between departments?
- What is the attendance distribution for a selected date range?

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Power BI Desktop | Dashboard development and visualization |
| Power Query | REST API data ingestion and transformation |
| DAX | Measures and analytical calculations |
| Google Cloud Run | REST API hosting |
| BigQuery | Data warehouse |
| Google Cloud Storage | Data storage and ETL trigger |
| Python | ETL and API development |
| Flask | REST API framework |

---

## Power BI Report File

The complete Power BI report is available in this folder:

```text
Attendance_Analytics_Dashboard.pbix
```

Open the file using **Power BI Desktop**.

The `.pbix` file contains:

- Power Query transformations
- Data model
- DAX measures
- Dashboard visuals
- Interactive filters
- Dashboard formatting

---

## Folder Structure

```text
powerbi/
|
├── Attendance_Analytics_Dashboard.pbix
|
├── screenshots/
|   └── attendance_overview.png
|
└── README.md
```

---

## Dashboard Screenshot

The dashboard screenshot is stored at:

```text
powerbi/screenshots/attendance_overview.png
```

The relative Markdown path used in this README is:

```text
screenshots/attendance_overview.png
```

This allows GitHub to render the image correctly when viewing `powerbi/README.md`.

---

## Purpose

The Power BI dashboard provides a business intelligence layer on top of the Employee Attendance data platform.

It demonstrates how data can flow from raw files through a cloud-based ETL pipeline into a data warehouse and finally into an interactive business dashboard.

The dashboard helps users understand:

- Overall employee attendance
- Present, late, and absent records
- Department-wise attendance distribution
- Attendance trends over time
- Attendance patterns using interactive filters

---

## End-to-End Project

The complete project demonstrates the integration of:

```text
Cloud Storage
      |
      v
Cloud Run ETL
      |
      v
BigQuery
      |
      v
Cloud Run REST API
      |
      v
Power BI
```

This project demonstrates practical experience with **cloud data engineering, ETL, data warehousing, REST APIs, SQL, Python, and business intelligence**.
