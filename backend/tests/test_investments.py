"""
Tests for investment endpoints.
Tests investment creation, portfolio, and profit distribution.
"""

import pytest
from fastapi import status
from decimal import Decimal
from datetime import date


def test_create_investment(client, db_session):
    """Test creating an investment."""
    from app.models.user import User
    from app.models.project import Project, ProjectStatus
    from app.core.security import get_password_hash
    
    # Create project owner
    owner = User(
        email="owner@example.com",
        hashed_password=get_password_hash("password123"),
        full_name="Owner",
        user_type="project_owner"
    )
    db_session.add(owner)
    db_session.commit()
    
    # Create project
    project = Project(
        owner_id=owner.id,
        title="Investment Opportunity",
        description="Great investment opportunity",
        funding_goal=Decimal("100000"),
        platform_participation=Decimal("20000"),
        start_date=date.today(),
        status=ProjectStatus.ACTIVE
    )
    db_session.add(project)
    db_session.commit()
    
    # Register investor
    client.post(
        "/api/auth/register",
        json={
            "email": "investor@example.com",
            "password": "password123",
            "full_name": "Investor",
            "user_type": "investor"
        }
    )
    
    # Login as investor
    login_response = client.post(
        "/api/auth/login",
        json={"email": "investor@example.com", "password": "password123"}
    )
    token = login_response.json()["access_token"]
    
    # Create investment
    response = client.post(
        "/api/investments",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "project_id": str(project.id),
            "amount": 10000,
            "notes": "Looking forward to this investment"
        }
    )
    
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert float(data["amount"]) == 10000.0
    assert data["status"] == "committed"


def test_get_portfolio(client, test_user):
    """Test getting portfolio summary."""
    login_response = client.post(
        "/api/auth/login",
        json={"email": "test@example.com", "password": "testpassword123"}
    )
    token = login_response.json()["access_token"]
    
    response = client.get(
        "/api/investments/portfolio",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "total_invested" in data
    assert "active_investments" in data
    assert "investments" in data


def test_profit_distribution(client, db_session):
    """Test profit distribution calculation."""
    from app.models.user import User
    from app.models.project import Project, ProjectStatus
    from app.models.investment import Investment
    from app.core.security import get_password_hash
    
    # Create owner
    owner = User(
        email="owner3@example.com",
        hashed_password=get_password_hash("password123"),
        full_name="Owner",
        user_type="project_owner"
    )
    db_session.add(owner)
    db_session.commit()
    
    # Create project
    project = Project(
        owner_id=owner.id,
        title="Profitable Project",
        description="This project made profits",
        funding_goal=Decimal("100000"),
        platform_participation=Decimal("20000"),
        total_raised=Decimal("50000"),
        start_date=date.today(),
        status=ProjectStatus.IN_PROGRESS
    )
    db_session.add(project)
    db_session.commit()
    
    # Create investors
    investor1 = User(
        email="inv1@example.com",
        hashed_password=get_password_hash("password123"),
        full_name="Investor 1",
        user_type="investor"
    )
    investor2 = User(
        email="inv2@example.com",
        hashed_password=get_password_hash("password123"),
        full_name="Investor 2",
        user_type="investor"
    )
    db_session.add_all([investor1, investor2])
    db_session.commit()
    
    # Create investments
    investment1 = Investment(
        project_id=project.id,
        investor_id=investor1.id,
        amount=Decimal("30000")
    )
    investment2 = Investment(
        project_id=project.id,
        investor_id=investor2.id,
        amount=Decimal("20000")
    )
    db_session.add_all([investment1, investment2])
    db_session.commit()
    
    # Login as owner
    login_response = client.post(
        "/api/auth/login",
        json={"email": "owner3@example.com", "password": "password123"}
    )
    token = login_response.json()["access_token"]
    
    # Distribute profits
    response = client.post(
        "/api/investments/profits/distribute",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "project_id": str(project.id),
            "total_profit": 50000,
            "distribution_date": date.today().isoformat(),
            "notes": "Q1 profits"
        }
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert float(data["platform_share"]) == 10000.0  # 20% of 50000
    assert "investor_shares" in data
