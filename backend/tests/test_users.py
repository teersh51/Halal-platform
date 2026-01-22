"""
Tests for user management endpoints.
Tests profile viewing, updating, and account deactivation.
"""

import pytest
from fastapi import status


def test_get_profile(client, test_user):
    """Test getting user profile."""
    # Login first
    login_response = client.post(
        "/api/auth/login",
        json={"email": "test@example.com", "password": "testpassword123"}
    )
    token = login_response.json()["access_token"]
    
    # Get profile
    response = client.get(
        "/api/users/profile",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["full_name"] == "Test User"


def test_update_profile(client, test_user):
    """Test updating user profile."""
    # Login first
    login_response = client.post(
        "/api/auth/login",
        json={"email": "test@example.com", "password": "testpassword123"}
    )
    token = login_response.json()["access_token"]
    
    # Update profile
    response = client.put(
        "/api/users/profile",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "full_name": "Updated Name",
            "phone_number": "+9876543210"
        }
    )
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["full_name"] == "Updated Name"
    assert data["phone_number"] == "+9876543210"


def test_deactivate_account(client, test_user):
    """Test account deactivation."""
    # Login first
    login_response = client.post(
        "/api/auth/login",
        json={"email": "test@example.com", "password": "testpassword123"}
    )
    token = login_response.json()["access_token"]
    
    # Deactivate account
    response = client.delete(
        "/api/users/profile",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == status.HTTP_204_NO_CONTENT
    
    # Try to use token after deactivation (should fail)
    profile_response = client.get(
        "/api/users/profile",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert profile_response.status_code == status.HTTP_403_FORBIDDEN


def test_profile_without_auth(client):
    """Test accessing profile without authentication."""
    response = client.get("/api/users/profile")
    assert response.status_code == status.HTTP_403_FORBIDDEN
