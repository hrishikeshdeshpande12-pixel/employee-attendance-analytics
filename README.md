# Employee Attendance Analytics on Google Cloud

## Project Overview

This project is an event-driven Employee Attendance Analytics system built on Google Cloud Platform.

## Architecture

Employee uploads CSV
        │
        ▼
Cloud Storage
        │
        ▼
Eventarc Trigger
        │
        ▼
Cloud Run ETL (Python)
        │
        ▼
BigQuery
        │
        ▼
Cloud Run REST API

## Technologies

- Python
- Flask
- Pandas
- Google Cloud Storage
- BigQuery
- Cloud Run
- Eventarc
- Docker
- Git