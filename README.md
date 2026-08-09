# Employee Attendance Analytics

A cloud-based **Employee Attendance Analytics** project built using Google Cloud, Python, SQL, REST APIs, and Power BI.

The project demonstrates an end-to-end data pipeline that ingests attendance files, processes the data, stores it in BigQuery, exposes the data through REST APIs, and provides an interactive Power BI dashboard for analysis.

---

## Project Overview

The system is designed to process employee attendance data uploaded to Google Cloud Storage.

When an attendance file is uploaded:

1. The file is stored in Google Cloud Storage.
2. A Cloud Storage event triggers the ETL service.
3. The Cloud Run ETL service processes the attendance data.
4. The processed data is loaded into BigQuery.
5. A Flask REST API running on Cloud Run queries BigQuery.
6. Power BI consumes the attendance API and provides interactive analytics.

---

## Architecture

```text
                    Google Cloud Storage
                 employee-attendence-data
                           |
                           | File Upload
                           v
                  Cloud Storage Event
                           |
                           v
                    Cloud Run ETL
                    attendance-etl
                           |
                           | Transform / Load
                           v
                       BigQuery
                    attendance_dw
                           |
                           | SQL Queries
                           v
                  Cloud Run REST API
                    attendance-api
                           |
                           | REST API
                           v
                       Power BI
                 Attendance Dashboard
```

---

## End-to-End Data Flow

```text
Attendance CSV
      |
      v
Google Cloud Storage
      |
      | Object Finalize Event
      v
Cloud Run ETL
      |
      | Python processing
      v
BigQuery
      |
      | SQL
      v
Cloud Run REST API
      |
      | JSON
      v
Power BI
      |
      v
Interactive Dashboard
```

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | ETL processing and API development |
| Pandas | Attendance data processing |
| Flask | REST API development |
| SQL | BigQuery queries and analytics |
| Google Cloud Storage | Attendance file storage |
| Cloud Storage Events | ETL trigger |
| Cloud Run | ETL and REST API deployment |
| BigQuery | Data warehouse |
| Docker | Containerization |
| Artifact Registry | Container image storage |
| Power BI | Data visualization and analytics |
| Power Query | REST API data ingestion |
| DAX | Power BI analytical measures |
| Git / GitHub | Version control and project repository |

---

## Google Cloud Services

The project uses the following Google Cloud services:

- Google Cloud Storage
- Cloud Run
- BigQuery
- Artifact Registry
- Eventarc / Cloud Storage events
- IAM
- Cloud Build APIs where required by the deployment workflow

The project intentionally avoids expensive orchestration services such as Cloud Composer.

---

## Google Cloud Storage

The attendance data is stored in the bucket:

```text
employee-attendence-data
```

The bucket is configured in the `us-east1` region.

The incoming attendance file is uploaded under:

```text
incoming/
```

Example:

```text
gs://employee-attendence-data/incoming/attendance.csv
```

The upload event is used to trigger the ETL process.

---

## Cloud Run ETL

The ETL service is deployed as:

```text
attendance-etl
```

Region:

```text
us-east1
```

The ETL service performs the following operations:

1. Receives the file upload event.
2. Reads the attendance file from Cloud Storage.
3. Loads the data using Python/Pandas.
4. Performs required data processing.
5. Loads the processed attendance records into BigQuery.

The ETL service uses a dedicated service account for its runtime permissions.

---

## BigQuery

BigQuery is used as the analytical data warehouse.

Dataset:

```text
attendance_dw
```

Main table:

```text
attendance
```

The attendance table contains fields such as:

```text
employee_id
employee_name
department
date
check_in
check_out
status
```

BigQuery provides the persistent analytical storage layer used by the REST API.

---

## REST API

The project contains a Flask REST API deployed to Cloud Run.

Cloud Run service:

```text
attendance-api
```

Region:

```text
us-east1
```

The API queries BigQuery and returns attendance information in JSON format.

### Base URL

```text
https://attendance-api-37953691228.us-east1.run.app
```

### Main Endpoint

```text
GET /attendance
```

This endpoint returns the detailed attendance records used by Power BI.

### Employee Attendance

```text
GET /attendance/<employee_id>
```

Example:

```text
GET /attendance/EMP1091
```

### Department Attendance

```text
GET /attendance/department/<department>
```

Example:

```text
GET /attendance/department/IT
```

### Date Attendance

```text
GET /attendance/date/<date>
```

### Status Attendance

```text
GET /attendance/status/<status>
```

### Summary

```text
GET /summary
```

This endpoint provides overall attendance counts.

### Dashboard

```text
GET /dashboard
```

This endpoint provides pre-aggregated dashboard information.

The Power BI dashboard primarily uses `/attendance` because the detailed attendance data allows Power BI to perform the required filtering, aggregation, and visualization directly.

---

## Power BI Dashboard

Power BI provides the business intelligence layer of the project.

The dashboard connects to:

```text
GET /attendance
```

Power Query converts the JSON response from the API into a structured table.

The dashboard provides:

### KPI Metrics

- Total Employees
- Present Employees
- Late Employees
- Absent Employees

### Visualizations

- Employees by Department
- Attendance Status Distribution
- Attendance Trend by Date

### Filters

- Department
- Status
- Date

The dashboard allows users to interactively analyze attendance patterns.

The Power BI report is located in:

```text
PowerBI/Attendance_Analytics_Dashboard.pbix
```

More information about the Power BI implementation is available in:

```text
PowerBI/README.md
```

---

## Dashboard Screenshot

The Power BI dashboard screenshot is available at:

```text
PowerBI
/screenshots/attendance_overview.png
```

![Employee Attendance Analytics Dashboard](PowerBI/screenshots/attendance_overview.png)

---

## Project Structure

```text
employee-attendance-analytics/
|
├── cloud_run_etl/
|   ├── ...
|   └── ...
|
├── cloud_run_api/
|   ├── ...
|   └── ...
|
├── PowerBI/
|   ├── Attendance_Analytics_Dashboard.pbix
|   ├── README.md
|   └── screenshots/
|       └── attendance_overview.png
|
├── data/
|   └── ...
|
|
├── scripts/
|   ├── deploy_etl.ps1
|   └── deploy_api.ps1
|
├── screenshots/
|   └── ...
|
|
├── requirements.txt
└── README.md
```

The exact contents of individual application folders may change as the project evolves.

---

## Deployment

The project uses Docker containers for Cloud Run deployment.

### ETL Deployment

The ETL service is deployed as:

```text
attendance-etl
```

using the Artifact Registry repository:

```text
attendance-repo
```

### API Deployment

The API service is deployed as:

```text
attendance-api
```

using the Artifact Registry repository:

```text
attendance-repo
```

Example API image:

```text
us-east1-docker.pkg.dev/employee-attendence-analytics/attendance-repo/attendance-api:v1
```

The API Cloud Run service uses the dedicated service account:

```text
api-service-account@employee-attendence-analytics.iam.gserviceaccount.com
```

---

## Configuration

The Cloud Run services use environment variables for configuration.

Example API configuration:

```text
PROJECT_ID=employee-attendence-analytics
DATASET_ID=attendance_dw
TABLE_ID=attendance
```

The ETL service also uses the Cloud Storage bucket configuration:

```text
BUCKET_NAME=employee-attendence-data
```

---

## Data Processing

The project uses Python and Pandas for attendance data processing.

The processing layer is responsible for preparing the incoming attendance records before they are stored in BigQuery.

The resulting data can then be queried through SQL and exposed through the REST API.

---

## Analytics

The project supports analysis such as:

- Overall attendance distribution
- Present, late, and absent employee counts
- Department-wise attendance
- Employee-specific attendance
- Date-based attendance analysis
- Status-based attendance analysis
- Attendance trends over time

---

## Why This Architecture?

This architecture was selected to keep the project:

- Simple
- Cloud-based
- Cost-conscious
- Easy to understand
- Easy to deploy
- Suitable for demonstrating data engineering concepts

Instead of using a heavy workflow orchestration platform, the project uses a **Cloud Storage event trigger** to initiate the ETL process.

Cloud Run provides a lightweight compute platform for both the ETL and API services.

BigQuery provides scalable analytical storage, while Power BI provides the visualization layer.

---

## Security and IAM

The project uses dedicated service accounts for Cloud Run workloads.

The main service accounts include:

```text
etl-service-account@employee-attendence-analytics.iam.gserviceaccount.com

api-service-account@employee-attendence-analytics.iam.gserviceaccount.com
```

Permissions are assigned based on the responsibilities of each service.

The API and ETL workloads are therefore separated rather than relying entirely on a single application identity.

---

## Project Objectives

The main objectives of this project are to demonstrate practical knowledge of:

- Cloud-based ETL
- Event-driven data processing
- Python data processing
- BigQuery
- SQL
- REST API development
- Docker containerization
- Cloud Run deployment
- IAM and service accounts
- Power BI
- Data visualization
- End-to-end data engineering architecture

---

## Future Improvements

Possible future improvements include:

- Automated data quality validation
- Better failure handling and retry mechanisms
- More advanced attendance analytics
- Additional Power BI visualizations
- API authentication
- Automated CI/CD deployment
- Monitoring and alerting
- More sophisticated data partitioning and optimization
- Historical attendance trend analysis

---

## Project Outcome

The completed project demonstrates an end-to-end cloud analytics workflow:

```text
File Upload
    ↓
Cloud Storage
    ↓
Event Trigger
    ↓
Cloud Run ETL
    ↓
BigQuery
    ↓
Cloud Run REST API
    ↓
Power BI
```

The project combines **data engineering, cloud computing, API development, SQL, Python, and business intelligence** into a single practical application.

---

## Author

**Hrishikesh Deshpande**

Employee Attendance Analytics – Data Engineering & Business Intelligence Project
