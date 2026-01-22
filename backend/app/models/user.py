"""
User model for authentication and profile management.
Supports both investors and project owners.
"""

from sqlalchemy import Column, String, Boolean, DateTime, Enum as SQLEnum, Uuid
from sqlalchemy.sql import func
import uuid
import enum

from app.database import Base


class UserType(str, enum.Enum):
    """Enumeration for user types in the platform."""
    INVESTOR = "investor"
    PROJECT_OWNER = "project_owner"
    BOTH = "both"  # User can be both investor and project owner


class User(Base):
    """
    User model representing platform users.
    Handles authentication and profile information.
    
    Attributes:
        id: Unique UUID identifier
        email: User's email (used for login)
        hashed_password: Bcrypt-hashed password
        full_name: User's full name
        phone_number: Optional phone number
        user_type: Type of user (investor, project_owner, or both)
        is_active: Whether user account is active
        is_verified: Whether user email is verified
        profile_picture_url: Optional Firebase Storage URL for profile picture
        created_at: Account creation timestamp
        updated_at: Last update timestamp
    """
    
    __tablename__ = "users"
    
    # Primary Key
    id = Column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4,
        comment="Unique user identifier"
    )
    
    # Authentication Fields
    email = Column(
        String(255),
        unique=True,
        nullable=False,
        index=True,
        comment="User's email address (login credential)"
    )
    hashed_password = Column(
        String(255),
        nullable=False,
        comment="Bcrypt-hashed password"
    )
    
    # Profile Information
    full_name = Column(
        String(255),
        nullable=False,
        comment="User's full name"
    )
    phone_number = Column(
        String(50),
        nullable=True,
        comment="Optional phone number"
    )
    user_type = Column(
        SQLEnum(UserType),
        nullable=False,
        default=UserType.INVESTOR,
        comment="User role: investor, project_owner, or both"
    )
    
    # Account Status
    is_active = Column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether account is active"
    )
    is_verified = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether email is verified"
    )
    
    # Optional Fields
    profile_picture_url = Column(
        String(500),
        nullable=True,
        comment="Firebase Storage URL for profile picture"
    )
    
    # Timestamps
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        comment="Account creation timestamp"
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
        comment="Last update timestamp"
    )
    
    def __repr__(self) -> str:
        """String representation of User."""
        return f"<User(email='{self.email}', type='{self.user_type}')>"
