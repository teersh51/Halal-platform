#!/bin/bash
# Deployment Script for Halal Investment Platform

set -e  # Exit on error

# Load environment variables
if [ -f .env.production ]; then
    export $(cat .env.production | grep -v '^#' | xargs)
fi

PROJECT_ID=${PROJECT_ID:-"YOUR_PROJECT_ID"}
REGION="us-central1"
SERVICE_NAME=$1

validate_environment() {
    echo "🔍 Validating environment..."
    
    if [ -z "$PROJECT_ID" ] || [ "$PROJECT_ID" = "YOUR_PROJECT_ID" ]; then
        echo "❌ ERROR: PROJECT_ID not set. Please set it in .env.production"
        exit 1
    fi
    
    if [ -z "$DATABASE_URL" ]; then
        echo "❌ ERROR: DATABASE_URL not set"
        exit 1
    fi
    
    if [ -z "$JWT_SECRET_KEY" ]; then
        echo "❌ ERROR: JWT_SECRET_KEY not set"
        exit 1
    fi
    
    echo "✅ Environment validated"
}

create_database() {
    echo "🗄️ Checking/Creating Cloud SQL instance..."
    
    # Check if instance exists
    if ! gcloud sql instances describe halal-db-instance --project=$PROJECT_ID &> /dev/null; then
        echo "Creating PostgreSQL 15 instance..."
        gcloud sql instances create halal-db-instance \
            --database-version=POSTGRES_15 \
            --tier=db-f1-micro \
            --region=$REGION \
            --project=$PROJECT_ID \
            --storage-size=10GB \
            --storage-type=SSD
        
        # Create database
        gcloud sql databases create halal_db \
            --instance=halal-db-instance \
            --project=$PROJECT_ID
        
        echo "⚠️ IMPORTANT: Set root password and configure users"
        echo "Run: gcloud sql users set-password root --instance=halal-db-instance --prompt-for-password"
    else
        echo "✅ Database instance already exists"
    fi
}

deploy_backend() {
    echo "🚀 Deploying Backend..."
    
    # Build and push
    gcloud builds submit backend/ \
        --tag gcr.io/$PROJECT_ID/halal-backend \
        --project=$PROJECT_ID
    
    # Deploy to Cloud Run
    gcloud run deploy halal-backend \
        --image gcr.io/$PROJECT_ID/halal-backend \
        --platform managed \
        --region $REGION \
        --allow-unauthenticated \
        --memory 1Gi \
        --cpu 1 \
        --min-instances 1 \
        --max-instances 10 \
        --set-env-vars "DATABASE_URL=$DATABASE_URL,JWT_SECRET_KEY=$JWT_SECRET_KEY,ENVIRONMENT=production" \
        --project=$PROJECT_ID
    
    echo "✅ Backend deployed"
    BACKEND_URL=$(gcloud run services describe halal-backend --platform managed --region $REGION --format='value(status.url)' --project=$PROJECT_ID)
    echo "📡 Backend URL: $BACKEND_URL"
    echo "📚 API Docs: $BACKEND_URL/docs"
    echo "🏥 Health Check: $BACKEND_URL/health"
}

deploy_web() {
    echo "🌐 Deploying Web App..."
    
    # Set backend URL for web app
    BACKEND_URL=$(gcloud run services describe halal-backend --platform managed --region $REGION --format='value(status.url)' --project=$PROJECT_ID 2>/dev/null || echo "")
    
    if [ -z "$BACKEND_URL" ]; then
        echo "❌ Backend not deployed yet. Deploy backend first."
        exit 1
    fi
    
    # Build and push
    gcloud builds submit web/ \
        --tag gcr.io/$PROJECT_ID/halal-web \
        --project=$PROJECT_ID \
        --substitutions=_BACKEND_URL=$BACKEND_URL
    
    # Deploy to Cloud Run
    gcloud run deploy halal-web \
        --image gcr.io/$PROJECT_ID/halal-web \
        --platform managed \
        --region $REGION \
        --allow-unauthenticated \
        --memory 512Mi \
        --cpu 1 \
        --set-env-vars "NEXT_PUBLIC_API_URL=$BACKEND_URL" \
        --project=$PROJECT_ID
    
    echo "✅ Web app deployed"
    WEB_URL=$(gcloud run services describe halal-web --platform managed --region $REGION --format='value(status.url)' --project=$PROJECT_ID)
    echo "🌍 Web URL: $WEB_URL"
}

build_mobile() {
    echo "📱 Building Mobile App..."
    
    BACKEND_URL=$(gcloud run services describe halal-backend --platform managed --region $REGION --format='value(status.url)' --project=$PROJECT_ID)
    
    if [ -z "$BACKEND_URL" ]; then
        echo "❌ Backend not deployed. Deploy backend first."
        exit 1
    fi
    
    # Update API constants
    sed -i.bak "s|static const String baseUrl = .*|static const String baseUrl = '$BACKEND_URL';|" mobile/lib/core/constants/api_constants.dart
    
    cd mobile
    flutter build apk --release --target-platform android-arm64
    
    echo "✅ APK built: mobile/build/app/outputs/flutter-apk/app-release.apk"
    echo "📦 APK Size: $(du -h mobile/build/app/outputs/flutter-apk/app-release.apk | cut -f1)"
    
    # Restore backup
    mv mobile/lib/core/constants/api_constants.dart.bak mobile/lib/core/constants/api_constants.dart
}

# Main execution
case $SERVICE_NAME in
    "backend")
        validate_environment
        create_database
        deploy_backend
        ;;
    "web")
        validate_environment
        deploy_web
        ;;
    "mobile")
        validate_environment
        build_mobile
        ;;
    "all")
        validate_environment
        create_database
        deploy_backend
        sleep 10  # Wait for backend to be ready
        deploy_web
        build_mobile
        ;;
    *)
        echo "Usage: $0 [backend|web|mobile|all]"
        echo ""
        echo "Examples:"
        echo "  $0 backend    # Deploy only backend"
        echo "  $0 web        # Deploy only web app"
        echo "  $0 mobile     # Build mobile APK"
        echo "  $0 all        # Deploy everything"
        exit 1
        ;;
esac

echo ""
echo "🎉 Deployment completed successfully!"
echo "📋 Next steps:"
echo "   1. Test the backend: $BACKEND_URL/health"
echo "   2. Test the web app: $WEB_URL"
echo "   3. Install APK on Android device"
echo "   4. Run tests from TESTING_CHECKLIST.md"