# Halal Investment Platform - Backend API

Production-ready FastAPI backend for the Halal Investment Platform. This API handles user authentication, profile management, and provides the foundation for investment tracking based on halal profit-sharing principles.

## 🌟 Features

- **JWT Authentication**: Secure token-based authentication
- **User Management**: Registration, login, and profile management
- **Database Models**: PostgreSQL with SQLAlchemy ORM
- **API Documentation**: Auto-generated Swagger UI and ReDoc
- **Error Handling**: Comprehensive error handling middleware
- **CORS Support**: Configured for mobile and web clients
- **Production Ready**: Docker configuration for Cloud Run deployment

## 📋 Prerequisites

- Python 3.11+
- PostgreSQL 15+
- pip (Python package manager)

## 🚀 Quick Start

### 1. Clone and Navigate

```bash
cd backend
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

Copy `.env.example` to `.env` and update with your values:

```bash
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac
```

**Required environment variables:**

```env
DATABASE_URL=postgresql://user:password@localhost:5432/halal_investment
JWT_SECRET_KEY=your-secret-key-change-this-in-production
```

### 5. Set Up Database

Create a PostgreSQL database:

```bash
createdb halal_investment
```

The application will automatically create tables on startup.

### 6. Run Development Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📚 API Documentation

### Authentication Endpoints

#### Register New User
```http
POST /api/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123",
  "full_name": "John Doe",
  "phone_number": "+1234567890",
  "user_type": "investor"
}
```

**Response:** `201 Created`
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "full_name": "John Doe",
  "user_type": "investor",
  "is_active": true,
  "is_verified": false,
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

#### Get Current User
```http
GET /api/auth/me
Authorization: Bearer <your_token>
```

### User Management Endpoints

#### Get Profile
```http
GET /api/users/profile
Authorization: Bearer <your_token>
```

#### Update Profile
```http
PUT /api/users/profile
Authorization: Bearer <your_token>
Content-Type: application/json

{
  "full_name": "Jane Doe",
  "phone_number": "+9876543210"
}
```

#### Deactivate Account
```http
DELETE /api/users/profile
Authorization: Bearer <your_token>
```

## 🗄️ Database Schema

### Users Table
- `id` (UUID): Primary key
- `email` (VARCHAR): Unique, indexed
- `hashed_password` (VARCHAR): Bcrypt hashed
- `full_name` (VARCHAR): User's full name
- `phone_number` (VARCHAR): Optional
- `user_type` (ENUM): investor, project_owner, or both
- `is_active` (BOOLEAN): Account status
- `is_verified` (BOOLEAN): Email verification status
- `profile_picture_url` (VARCHAR): Optional Firebase URL
- `created_at`, `updated_at` (TIMESTAMP)

## 🔒 Security

- **Password Hashing**: Bcrypt algorithm
- **JWT Tokens**: HS256 algorithm, 30-minute expiration
- **CORS**: Configured for specific origins
- **Input Validation**: Pydantic schemas
- **SQL Injection Protection**: SQLAlchemy ORM

## 🧪 Testing

Run tests with pytest:

```bash
pytest
```

Run with coverage:

```bash
pytest --cov=app tests/
```

## 🐳 Docker Deployment

### Build Docker Image

```bash
docker build -t halal-investment-backend .
```

### Run Container

```bash
docker run -p 8080:8080 \
  -e DATABASE_URL=postgresql://user:password@host/db \
  -e JWT_SECRET_KEY=your-secret-key \
  halal-investment-backend
```

## ☁️ Google Cloud Run Deployment

### Deploy to Cloud Run

```bash
gcloud run deploy halal-investment-api \
  --source . \
  --platform managed \
  --region europe-west1 \
  --allow-unauthenticated
```

### Set Environment Variables

```bash
gcloud run services update halal-investment-api \
  --set-env-vars DATABASE_URL=postgresql://... \
  --set-env-vars JWT_SECRET_KEY=...
```

## 📁 Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection
│   ├── core/                # Core functionality
│   │   ├── security.py      # JWT & password hashing
│   │   └── calculations.py  # Profit calculations
│   ├── models/              # SQLAlchemy models
│   │   ├── user.py
│   │   ├── project.py
│   │   ├── investment.py
│   │   └── transaction.py
│   ├── schemas/             # Pydantic schemas
│   │   ├── user.py
│   │   └── auth.py
│   └── api/                 # API endpoints
│       ├── deps.py          # Dependencies
│       ├── auth.py          # Authentication
│       └── users.py         # User management
├── tests/                   # Test suite
├── requirements.txt         # Python dependencies
├── Dockerfile              # Docker configuration
├── .env.example            # Environment template
└── README.md               # This file
```

## 🛠️ Development

### Code Style

Follow PEP 8 guidelines. Format code with:

```bash
black app/
isort app/
```

### Database Migrations (Future)

For production, use Alembic for database migrations:

```bash
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## 📝 Environment Variables Reference

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `DATABASE_URL` | PostgreSQL connection string | - | Yes |
| `JWT_SECRET_KEY` | Secret key for JWT signing | - | Yes |
| `JWT_ALGORITHM` | JWT algorithm | HS256 | No |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time | 30 | No |
| `CORS_ORIGINS` | Allowed CORS origins | localhost:3000,8080 | No |
| `DEBUG` | Debug mode | False | No |

## 🤝 Contributing

1. Follow the existing code structure
2. Add comprehensive docstrings
3. Write tests for new features
4. Update this README if needed

## 📄 License

This is a private project for the Halal Investment Platform.

## 📞 Support

For issues or questions, please contact the development team.

---

**Built with ❤️ using FastAPI and modern Python**
