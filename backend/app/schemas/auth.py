"""
Pydantic schemas for authentication.
Handles login requests, tokens, and authentication responses.
"""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class LoginRequest(BaseModel):
    """
    Schema for login endpoint.
    Requires email and password.
    """
    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(..., description="User's password")


class Token(BaseModel):
    """
    Schema for token response.
    Returned after successful login.
    """
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type (always 'bearer')")


class TokenData(BaseModel):
    """
    Schema for decoded token data.
    Used internally for token validation.
    """
    email: Optional[str] = None
