# Final Testing Checklist

Use this checklist to verify the platform before public launch.

## 1. Backend Verification
- [ ] **Docker Build**: Verify `docker build -t halal-backend ./backend` succeeds without errors.
- [ ] **Environment Variables**: Ensure `DATABASE_URL` and `JWT_SECRET_KEY` are set in Cloud Run.
- [ ] **Database Connection**: Confirm Backend can connect to Cloud SQL instance.
- [ ] **Migrations**: Run `alembic upgrade head` (if applicable) or ensure tables are created.
- [ ] **Health Check**: Access `/health` and ensure response is `{"status": "ok"}`.
- [ ] **Swagger Validation**: Access `/docs` on the deployed URL and ensure Swagger UI loads.
- [ ] **Auth**: Test `/api/auth/register` and `/api/auth/login` on production.

## 2. Mobile App Verification
- [ ] **Build**: Run `flutter build apk --release`.
- [ ] **Install**: Install the APK on a physical Android device.
- [ ] **API Connection**: Ensure the app connects to the *production* backend URL (update `api_constants.dart`).
- [ ] **Registration**: Create a new user account from the mobile app.
- [ ] **Investment**: Browse a project and complete an investment flow (mock payment).
- [ ] **Localization**: Switch phone language to Arabic and verify RTL layout and translations.

## 3. Web App Verification
- [ ] **Build**: Run `npm run build` locally to check for build errors.
- [ ] **Deployment**: Deploy to Cloud Run and access the public URL.
- [ ] **Responsiveness**: Check the UI on Mobile, Tablet, and Desktop breakpoints.
- [ ] **Auth Flow**: Register/Login works identical to mobile.
- [ ] **Dashboard**: Verify portfolio data matches the backend data.

## 4. Security & Compliance
- [ ] **HTTPS**: Ensure all Cloud Run URLs are serving over HTTPS.
- [ ] **Disclaimers**: Verify "Risk Warning" and "Sharia Compliance" banners are visible on both apps.
- [ ] **Data Safety**: Ensure debug logs are disabled in production builds.

## 5. CI/CD
- [ ] **Trigger**: Push a commit to `main` and verify Cloud Build triggers automatically.
- [ ] **Success**: Verify build steps (Docker build & push) pass in GCP Console.
