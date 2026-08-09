# Base Image
FROM python:3.13-slim

# Prevent Python from buffering stdout
ENV PYTHONUNBUFFERED=1

# Working directory
WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Cloud Run listens on port 8080
ENV PORT=8080

# Start Gunicorn
CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 app:app