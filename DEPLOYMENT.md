# Deployment Guide

This guide details how to deploy the Halal Investment Platform to Google Cloud Platform (GCP).

## Prerequisites

1.  **Google Cloud Platform Account**: Ensure billing is enabled.
2.  **Google Cloud SDK**: Installed and initialized (`gcloud init`).
3.  **Firebase Project**: For file storage (images, documents).

## 1. Setup Environment Variables

For production, create a `.env.prod` file in `backend/` based on `.env.example`.

## 2. Deploy Backend (Cloud Run)

1.  **Enable APIs**:
    ```bash
    gcloud services enable run.googleapis.com sqladmin.googleapis.com cloudbuild.googleapis.com
    ```

2.  **Create Cloud SQL Instance**:
    ```bash
    gcloud sql instances create halal-db-instance --database-version=POSTGRES_15 --region=us-central1
    ```

3.  **Deploy using script**:
    Open `deploy.sh` and update `PROJECT_ID`.
    ```bash
    ./deploy.sh backend
    ```

## 3. Deploy Web App (Cloud Run)

1.  **Deploy using script**:
    ```bash
    ./deploy.sh web
    ```

## 4. Build Mobile App (Android APK)

1.  **Configure Environment**:
    Open `mobile/lib/core/constants/api_constants.dart` and update `baseUrl` to your deployed backend URL.

2.  **Build Release APK**:
    ```bash
    cd mobile
    flutter build apk --release
    ```
    The APK will be located at `mobile/build/app/outputs/flutter-apk/app-release.apk`.

## 5. CI/CD Setup

1.  **Connect Repo**: Connect your GitHub repository to Cloud Build.
2.  **Trigger**: Set up a trigger to run `cloudbuild.yaml` on push to `main`.

## Verification

- Visit the **Web App URL** provided by Cloud Run.
- Test the **Mobile App** on an Android device.
- Verify **Backend API** docs at `/docs`.
