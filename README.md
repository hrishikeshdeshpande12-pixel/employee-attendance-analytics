# Employee Attendance Analytics

An end-to-end cloud data engineering and business intelligence project that automates employee attendance data ingestion, validation, processing, storage, API access, and dashboard reporting using Google Cloud Platform and Power BI.

## Project Overview

The project processes attendance CSV files uploaded to Google Cloud Storage. An upload event triggers the ETL pipeline, which validates and transforms the file before loading the data into BigQuery.

A Cloud Run REST API exposes the processed attendance data, and Power BI consumes the API to provide an interactive attendance dashboard.

The project also maintains a BigQuery audit table to track every file-processing attempt, including successful and failed executions.

## Architecture

```text
                    Google Cloud Storage
                           │
                           │ CSV upload
                           ▼
                    incoming/ folder
                           │
                           │ Object Finalize Event
                           ▼
                        Eventarc
                           │
                           │ triggers
                           ▼
                    Cloud Run ETL
                           │
                  ┌────────┴────────┐
                  │                 │
             Validation        Transformation
                  │                 │
                  └────────┬────────┘
                           │
                  ┌────────┴─────────┐
                  │                  │
               SUCCESS              FAILED
                  │                  │
                  ▼                  ▼
             BigQuery            failed/
             attendance              │
                  │                  │
                  │             Audit record
                  │
                  ▼
            processed/
                  │
                  ▼
          BigQuery Audit Table
          attendance_audit
                  │
                  ▼
             Cloud Run API
                  │
             GET /attendance
                  │
                  ▼
               Power BI
                  │
                  ▼
        Interactive Dashboard
```

## Data Flow

### 1. File Upload

An attendance CSV file is uploaded to the `incoming/` folder of the Google Cloud Storage bucket.

```text
gs://employee-attendence-data/incoming/attendance.csv
```

### 2. Eventarc Trigger

A Cloud Storage Object Finalize event is used with Eventarc.

When a new file is successfully created in the `incoming/` folder, Eventarc triggers the Cloud Run ETL service.

### 3. Cloud Run ETL

The ETL service:

1. Receives the file event.
2. Identifies the uploaded CSV file.
3. Reads the file from Cloud Storage.
4. Validates the required columns and data.
5. Applies transformations and data-quality checks.
6. Loads valid records into BigQuery.
7. Records the processing result in the audit table.
8. Moves the processed file to the appropriate Cloud Storage folder.

### 4. File Routing

Files are organized into three Cloud Storage folders:

```text
employee-attendence-data/
│
├── incoming/
├── processed/
└── failed/
```

#### Successful Processing

If the ETL process succeeds:

```text
incoming/
    │
    ├── attendance.csv
    │
    ▼
Cloud Run ETL
    │
    ├── Validation
    ├── Transformation
    └── BigQuery Load
    │
    ▼
processed/
    └── attendance.csv
```

The successfully processed file is removed from `incoming/` and moved to `processed/`.

The transformed attendance data is loaded into BigQuery.

#### Failed Processing

If validation or processing fails:

```text
incoming/
    │
    ├── attendance_invalid.csv
    │
    ▼
Cloud Run ETL
    │
    └── Validation / Processing Error
    │
    ▼
failed/
    └── attendance_invalid.csv
```

The failed file is removed from `incoming/` and moved to `failed/`.

The failure details are also recorded in the BigQuery audit table.

## BigQuery

BigQuery is used as the analytical data warehouse for the processed attendance data.

### Dataset

```text
attendance_dw
```

### Main Attendance Table

```text
attendance
```

The table contains attendance records such as:

```text
employee_id
employee_name
department
date
check_in
check_out
status
```

### Audit Table

The project also contains an audit table:

```text
attendance_audit
```

The audit table maintains a file-level history of ETL processing.

It records information such as:

| Column | Description |
|---|---|
| generation | Cloud Storage object generation/version |
| filename | Processed file path/name |
| bucket | Source Cloud Storage bucket |
| status | SUCCESS or FAILED |
| rows_loaded | Number of rows loaded into BigQuery |
| processed_time | Processing timestamp |
| error_message | Error details when processing fails |

Example processing history:

```text
filename                         status     rows_loaded
incoming/attendance.csv         SUCCESS    5
incoming/attendance_invalid.csv FAILED     0
incoming/new_attendance.csv     SUCCESS    100
```

This provides traceability and makes it possible to identify which files were processed successfully, which failed, how many records were loaded, and why a failure occurred.

## Cloud Storage

The attendance data is stored in:

```text
Bucket: employee-attendence-data
Region: us-east1
```

Folder structure:

```text
employee-attendence-data/
│
├── incoming/
│   └── files waiting for processing
│
├── processed/
│   └── successfully processed files
│
└── failed/
    └── files that failed validation or ETL processing
```

The `incoming/` folder acts as the entry point for the automated pipeline.

## Cloud Run ETL

The ETL service is implemented using Python and runs on Google Cloud Run.

Main responsibilities:

- Cloud Storage event handling
- CSV ingestion
- Data validation
- Data transformation
- BigQuery loading
- File movement
- Error handling
- Audit logging

### ETL Components

```text
cloud_run_etl/
│
├── app.py
├── bigquery_helper.py
├── config.py
├── create_bq_table.py
├── logger.py
├── storage_helper.py
├── transformations.py
├── Dockerfile
├── .dockerignore
└── requirements.txt
```

## Cloud Run REST API

A separate Cloud Run service exposes the processed attendance data through REST API endpoints.

The API reads data from BigQuery.

### Main Endpoint

```text
GET /attendance
```

This endpoint returns the detailed attendance records consumed by Power BI.

### Additional Endpoints

```text
GET /attendance/<employee_id>

GET /attendance/date/<date>

GET /attendance/status/<status>

GET /attendance/department/<department>

GET /summary

GET /dashboard
```

### API Components

```text
cloud_run_api/
│
├── app.py
├── bigquery_client.py
├── config.py
├── routes.py
├── services/
│   └── attendance_service.py
├── Dockerfile
├── .dockerignore
└── requirements.txt
```

## Power BI Dashboard

The project includes a Power BI dashboard for analyzing employee attendance.

### Dashboard Preview

![Employee Attendance Analytics Dashboard](PowerBI/screenshots/attendance_overview.png)

The dashboard provides interactive analysis of:

- Total employees
- Present employees
- Late employees
- Absent employees
- Department-wise employee distribution
- Attendance status
- Attendance trends
- Department filtering
- Status filtering
- Date filtering

### Power BI Data Flow

```text
BigQuery
   │
   ▼
Cloud Run REST API
   │
   │ GET /attendance
   ▼
Power BI Power Query
   │
   ├── Parse JSON
   ├── Expand records
   └── Set data types
   │
   ▼
DAX Measures
   │
   ▼
Interactive Dashboard
```

The Power BI report file is available here:

[Open the Power BI report folder](PowerBI/)

[Download the Power BI report](PowerBI/Attendance_Analytics_Dashboard.pbix)

The Power BI documentation is available here:

[Power BI README](PowerBI/README.md)

## Sample Data

Sample attendance files used during development and testing are available in:

```text
data/input/
```

Files include:

```text
attendance.csv
attendance_invalid.csv
new_attendance.csv
```

The invalid file is used to demonstrate validation failure and the failed-file routing/audit process.

## Project Structure

```text
employee-attendance-analytics/
│
├── PowerBI/
│   ├── Attendance_Analytics_Dashboard.pbix
│   ├── README.md
│   └── screenshots/
│       └── attendance_overview.png
│
├── cloud_run_api/
│   ├── app.py
│   ├── bigquery_client.py
│   ├── config.py
│   ├── routes.py
│   ├── services/
│   │   └── attendance_service.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── cloud_run_etl/
│   ├── app.py
│   ├── bigquery_helper.py
│   ├── config.py
│   ├── create_bq_table.py
│   ├── logger.py
│   ├── storage_helper.py
│   ├── transformations.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── data/
│   └── input/
│       ├── attendance.csv
│       ├── attendance_invalid.csv
│       └── new_attendance.csv
│
├── scripts/
│   ├── deploy_api.ps1
│   └── deploy_etl.ps1
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Google Cloud Storage | File storage and event source |
| Eventarc | Event-driven ETL trigger |
| Cloud Run | Serverless ETL and REST API |
| BigQuery | Data warehouse and audit logging |
| Python | ETL and API development |
| Flask | REST API framework |
| Power BI | Data visualization and business intelligence |
| Power Query | API data ingestion and transformation |
| DAX | Analytical measures |
| Docker | Containerization |
| Git & GitHub | Version control and project hosting |

## Key Features

- Event-driven ETL pipeline
- Cloud Storage Object Finalize trigger
- Automated CSV ingestion
- Data validation and transformation
- BigQuery data warehouse
- File success/failure routing
- ETL audit logging
- REST API for analytics access
- Power BI dashboard
- Dockerized Cloud Run services
- Deployment PowerShell scripts
- Error handling and logging

## Error Handling and Data Quality

The pipeline validates incoming attendance files before loading them into BigQuery.

For invalid files:

1. The ETL process detects the validation/processing error.
2. The file is not loaded into the attendance table.
3. The file is moved to the `failed/` folder.
4. The error is recorded in `attendance_audit`.
5. The audit record stores the error message for troubleshooting.

For successful files:

1. The file passes validation.
2. Attendance records are loaded into BigQuery.
3. A SUCCESS record is written to `attendance_audit`.
4. The file is moved from `incoming/` to `processed/`.

## Deployment

PowerShell scripts are provided for deployment:

```text
scripts/deploy_etl.ps1
scripts/deploy_api.ps1
```

These scripts help deploy the ETL and API services to Google Cloud Run.

## Project Outcome

This project demonstrates an end-to-end data engineering workflow:

```text
Raw CSV File
     │
     ▼
Google Cloud Storage
     │
     ▼
Eventarc
     │
     ▼
Cloud Run ETL
     │
     ├── Validate
     ├── Transform
     ├── Load
     └── Audit
     │
     ▼
BigQuery
     │
     ▼
Cloud Run REST API
     │
     ▼
Power BI
     │
     ▼
Business Insights
```

The project demonstrates practical experience with:

- Cloud data engineering
- Event-driven architecture
- ETL pipelines
- Data validation
- Data quality and audit logging
- BigQuery
- REST APIs
- Python
- SQL
- Docker
- Google Cloud Run
- Google Cloud Storage
- Eventarc
- Power BI
- Power Query
- DAX
- Git and GitHub

## Author

**Hrishikesh Deshpande**

Employee Attendance Analytics – Data Engineering & Business Intelligence Project

