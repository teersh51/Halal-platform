"""
Tests for reporting endpoints.
Tests dashboard statistics and transaction history.
"""

import pytest
from fastapi import status


def test_get_dashboard_stats(client, test_user):
    """Test getting dashboard statistics."""
    login_response = client.post(
        "/api/auth/login",
        json={"email": "test@example.com", "password": "testpassword123"}
    )
    token = login_response.json()["access_token"]
    
    response = client.get(
        "/api/reports/dashboard",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "total_projects" in data
    assert "active_projects" in data
    assert "total_investments" in data
    assert "total_invested" in data
    assert "platform_total_participation" in data
    assert "platform_total_profits" in data


def test_get_my_statistics(client, test_user):
    """Test getting user's personal statistics."""
    login_response = client.post(
        "/api/auth/login",
        json={"email": "test@example.com", "password": "testpassword123"}
    )
    token = login_response.json()["access_token"]
    
    response = client.get(
        "/api/reports/my-stats",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "total_investments" in data
    assert "total_invested" in data
    assert "total_returns" in data


def test_get_transaction_history(client, test_user):
    """Test getting transaction history."""
    login_response = client.post(
        "/api/auth/login",
        json={"email": "test@example.com", "password": "testpassword123"}
    )
    token = login_response.json()["access_token"]
    
    response = client.get(
        "/api/reports/transactions?limit=10",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)


def test_get_platform_activity(client):
    """Test getting recent platform activity (public)."""
    response = client.get("/api/reports/activity?limit=20")
    
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)
