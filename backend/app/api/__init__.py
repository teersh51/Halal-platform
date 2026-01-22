"""API routes and endpoints."""

from app.api.auth import router as auth_router
from app.api.users import router as users_router
from app.api.projects import router as projects_router
from app.api.investments import router as investments_router
from app.api.reports import router as reports_router

__all__ = [
    "auth_router",
    "users_router",
    "projects_router",
    "investments_router",
    "reports_router"
]
