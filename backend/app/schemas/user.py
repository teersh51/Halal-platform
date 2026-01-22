"""
Pydantic schemas for user data validation.
These schemas validate incoming requests and format outgoing responses.
"""

from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
from datetime import datetime
from uuid import UUID

from app.models.user import UserType


class UserBase(BaseModel):
    """Base user schema with common fields."""
    email: EmailStr = Field(..., description="User's email address")
    full_name: str = Field(..., min_length=2, max_length=255, description="User's full name")
    phone_number: Optional[str] = Field(None, max_length=50, description="Optional phone number")
    user_type: UserType = Field(default=UserType.INVESTOR, description="User type")


class UserCreate(UserBase):
    """
    Schema for user registration.
    Requires password and validates strength.
    """
    password: str = Field(
        ...,
        min_length=8,
        max_length=100,
        description="Password (min 8 characters)"
    )
    
    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        """
        Validate password strength.
        Requirements: At least 8 characters
        """
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        return v


class UserUpdate(BaseModel):
    """
    Schema for updating user profile.
    All fields are optional.
    """
    full_name: Optional[str] = Field(None, min_length=2, max_length=255)
    phone_number: Optional[str] = Field(None, max_length=50)
    profile_picture_url: Optional[str] = Field(None, max_length=500)


class UserResponse(BaseModel):
    """
    Schema for user data in responses.
    Never includes password or sensitive data.
    """
    id: UUID
    email: EmailStr
    full_name: str
    phone_number: Optional[str]
    user_type: UserType
    is_active: bool
    is_verified: bool
    profile_picture_url: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        """Pydantic configuration"""
        from_attributes = True  # Allow creation from ORM models
