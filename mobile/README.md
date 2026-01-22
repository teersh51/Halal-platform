# Halal Investment Platform - Mobile App

This directory contains the Flutter source code for the Halal Investment Platform mobile application.

## Prerequisites

- [Flutter SDK](https://flutter.dev/docs/get-started/install) (3.0.0 or higher)
- Android Studio / Xcode for platform-specific setup
- Backend server running locally or deployed

## Project Structure

```
lib/
├── core/
│   ├── constants/    # API endpoints and static values
│   ├── theme/        # App theme implementation
│   └── utils/        # Helper functions
├── data/
│   ├── models/       # Data classes (User, Project, etc.)
│   ├── services/     # API Service
│   └── repositories/ # Data repositories
├── providers/        # State management (ChangeNotifier)
├── screens/
│   ├── auth/         # Login, Register
│   ├── home/         # Dashboard
│   ├── projects/     # Project listing & details
│   ├── investments/  # Portfolio & transactions
│   └── profile/      # User profile
├── widgets/          # Reusable UI components
└── main.dart         # Entry point
```

## Getting Started

1.  **Install dependencies**:
    ```bash
    flutter pub get
    ```

2.  **Run the app**:
    ```bash
    flutter run
    ```
    *Note: Ensure your backend is running. For Android emulator, the API base URL is set to `http://10.0.2.2:8000/api`.*

## Features Implemented (Phase 3)

- **Authentication Flow**: Login and Registration screens with validation.
- **State Management**: Provider setup for Authentication.
- **API Client**: Service for HTTP requests with JWT token handling.
- **Theming**: Custom light and dark mode themes.
- **Structure**: organized folder structure for scalability.

## Next Steps (Phase 4)

- Implement Project Listing and Details screens.
- Build Investment flow.
- Create Portfolio dashboard.
```
