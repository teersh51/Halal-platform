# Investor Demo Launch Guide 🚀

This guide is optimized for a **zero-cost** investor demo launch using **Railway** (Backend) and **Vercel** (Frontend).

## 1. Backend Launch (Railway)
1.  **Repo**: Push your code to GitHub.
2.  **Deploy**:
    - Go to [Railway.app](https://railway.app/).
    - "New Project" -> "Deploy from GitHub repo".
    - Select `/backend` as the root directory.
3.  **Database**:
    - Add a PostgreSQL service in your Railway project.
    - Connect it to your backend service (Railway handles `DATABASE_URL` automatically).
4.  **Configuration**:
    - Add `JWT_SECRET_KEY` in Railway variables.
    - Generate a domain (e.g., `halal-backend-production.up.railway.app`).
5.  **Verify**: Check `/health` endpoint.

## 2. Web App Launch (Vercel)
1.  **Deploy**:
    - Go to [Vercel.com](https://vercel.com/).
    - "Add New" -> "Project" -> Import your GitHub repo.
    - Set "Root Directory" to `web`.
2.  **Environment**:
    - Add `NEXT_PUBLIC_API_URL`: `https://[YOUR-RAILWAY-BACKEND-URL]`
3.  **Deploy**: Click "Deploy".
    - You will get a demo URL (e.g., `halal-platform.vercel.app`).

## 3. Mobile App (APK for Investors)
1.  **Update Config**:
    - Edit `mobile/lib/core/constants/api_constants.dart`.
    - Set `baseUrl` to your Railway Backend URL.
2.  **Build**:
    ```bash
    cd mobile
    flutter build apk --release
    ```
3.  **Distribute**:
    - Upload the APK (`build/app/outputs/flutter-apk/app-release.apk`) to Google Drive or a hosting service.
    - Share the link with investors.

## 4. Legal & Compliance
- Ensure the Terms and Disclaimers are accessible in the Web App footer.
- Verify RTL (Arabic) works on the Vercel deployment.

## Rollback / Cleanup
- Since this is a free tier demo, you can simply delete the Railway/Vercel projects to stop any usage.
