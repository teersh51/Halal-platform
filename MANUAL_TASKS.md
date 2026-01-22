# Manual Task Execution Guide (Investor Demo) 🛠️

**Goal**: Launch an Investor Demo without GCP billing/Docker.

## 📋 Prerequisites
- **GitHub Account**: To host the code.
- **Railway Account** (Free Tier): For Backend & DB.
- **Vercel Account** (Free Tier): For Web App.
- **Flutter SDK**: For Mobile App.

---

## 🚀 Step 1: Push Code to GitHub
1. Create a new repository on GitHub.
2. Push this entire project code to it.
   ```bash
   git init
   git add .
   git commit -m "Initial commit for Investor Demo"
   git remote add origin [YOUR_REPO_URL]
   git push -u origin main
   ```

## 🌍 Step 2: Deploy Backend (Railway)
1. Log in to [Railway.app](https://railway.app/).
2. Create a **New Project** -> **Deploy from GitHub**.
3. Select your repo and point it to `/backend`.
4. Add a **PostgreSQL** service and link it.
5. In Backend Settings -> Variables, add:
   - `JWT_SECRET_KEY`: (Any random string)
6. **Copy the Public Domain** (e.g., `halal-backend.up.railway.app`).

## 💻 Step 3: Deploy Web App (Vercel)
1. Log in to [Vercel](https://vercel.com/).
2. **Add New Project** -> Import your GitHub repo.
3. Set Root Directory to `web`.
4. Add Environment Variable:
   - `NEXT_PUBLIC_API_URL`: `https://[YOUR-RAILWAY-DOMAIN]`
5. Click **Deploy**.

## 📱 Step 4: Build Mobile App
1. Edit `mobile/lib/core/constants/api_constants.dart`:
   - Change `baseUrl` to `https://[YOUR-RAILWAY-DOMAIN]/api`.
2. Build the APK:
   ```bash
   cd mobile
   flutter build apk --release
   ```
3. The APK is ready at `mobile/build/app/outputs/flutter-apk/app-release.apk`.

---

## ✅ Final Verification
1. **Web**: Open Vercel URL -> Register a user -> Login.
2. **Mobile**: Install APK -> Login with same user -> Check Portfolio.
3. **Legal**: Check footer links on Web App.

**Status**: Ready for Investor Demo! 🚀
