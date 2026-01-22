"""
Tests for project management endpoints.
Tests project CRUD, pagination, filtering, and permissions.
"""

import pytest
from fastapi import status
from decimal import Decimal
from datetime import date, timedelta


def test_create_project_as_project_owner(client, db_session):
    """Test creating a project as a project owner."""
    # Register as project owner
    register_response = client.post(
        "/api/auth/register",
        json={
            "email": "owner@example.com",
            "password": "password123",
            "full_name": "Project Owner",
            "user_type": "project_owner"
        }
    )
    
    # Login
    login_response = client.post(
        "/api/auth/login",
        json={"email": "owner@example.com", "password": "password123"}
    )
    token = login_response.json()["access_token"]
    
    # Create project
    today = date.today()
    next_month = today + timedelta(days=30)
    
    response = client.post(
        "/api/projects",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "title": "Tech Startup Investment",
            "description": "Innovative tech startup seeking halal investment",
            "category": "technology",
            "funding_goal": 100000,
            "start_date": today.isoformat(),
            "end_date": next_month.isoformat()
        }
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["title"] == "Tech Startup Investment"
    assert float(data["platform_participation"]) == 20000.0  # 20% of 100000
    assert data["status"] == "draft"


def test_create_project_as_investor_fails(client, test_user):
    """Test that investors cannot create projects."""
    # test_user is an investor
    login_response = client.post(
        "/api/auth/login",
        json={"email": "test@example.com", "password": "testpassword123"}
    )
    token = login_response.json()["access_token"]
    
    response = client.post(
        "/api/projects",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "title": "Test Project",
            "description": "This description is long enough to pass validation rules",
            "funding_goal": 50000,
            "start_date": date.today().isoformat()
        }
    )
    
    assert response.status_code == status.HTTP_403_FORBIDDEN


def test_list_projects_with_pagination(client, db_session):
    """Test listing projects with pagination."""
    response = client.get("/api/projects?page=1&page_size=10")
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "projects" in data
    assert "total" in data
    assert "page" in data
    assert data["page"] == 1


def test_get_project_details(client, db_session):
    """Test getting project details."""
    # First create a project
    from app.models.user import User
    from app.models.project import Project
    from app.core.security import get_password_hash
    
    owner = User(
        email="owner2@example.com",
        hashed_password=get_password_hash("password123"),
        full_name="Owner",
        user_type="project_owner"
    )
    db_session.add(owner)
    db_session.commit()
    
    project = Project(
        owner_id=owner.id,
        title="Real Estate Project",
        description="Commercial real estate investment opportunity",
        funding_goal=Decimal("200000"),
        platform_participation=Decimal("40000"),
        start_date=date.today()
    )
    db_session.add(project)
    db_session.commit()
    
    # Get project
    response = client.get(f"/api/projects/{project.id}")
    
    if response.status_code != status.HTTP_200_OK:
        print(f"Error: {response.text}")
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["title"] == "Real Estate Project"
