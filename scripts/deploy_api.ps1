# =====================================================
# Deploy Attendance API to Cloud Run
# =====================================================

$ErrorActionPreference = "Stop"

$PROJECT_ID = "employee-attendence-analytics"
$REGION = "us-east1"
$SERVICE_NAME = "attendance-api"

$IMAGE = "us-east1-docker.pkg.dev/$PROJECT_ID/attendance-repo/attendance-api:v1"

Write-Host "Deploying Attendance API..."

gcloud run deploy $SERVICE_NAME `
    --image=$IMAGE `
    --region=$REGION `
    --platform=managed `
    --service-account="api-service-account@employee-attendence-analytics.iam.gserviceaccount.com" `
    --allow-unauthenticated `
    --port=8080 `
    --memory=512Mi `
    --cpu=1 `
    --max-instances=1 `
    --min-instances=0 `
    --execution-environment=gen2 `
    --set-env-vars=PROJECT_ID=$PROJECT_ID `
    --set-env-vars=DATASET_ID=attendance_dw `
    --set-env-vars=TABLE_ID=attendance

Write-Host "Deployment Complete!"