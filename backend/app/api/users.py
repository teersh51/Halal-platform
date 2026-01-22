"""
User management endpoints.
Handles user profile operations (view, update, etc).
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdate
from app.api.deps import get_current_user


router = APIRouter(prefix="/api/users", tags=["Users"])


@router.get("/profile", response_model=UserResponse)
def get_user_profile(current_user: User = Depends(get_current_user)):
    """
    Get current user's profile.
    
    **Requires:** Valid JWT token
    
    **Returns:**
    - User profile data
    """
    return current_user


@router.put("/profile", response_model=UserResponse)
def update_user_profile(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update current user's profile.
    
    **Requires:** Valid JWT token
    
    **Updatable Fields:**
    - full_name
    - phone_number
    - profile_picture_url
    
    **Args:**
    - Fields to update (all optional)
    
    **Returns:**
    - Updated user profile
    """
    # Update fields if provided
    if user_update.full_name is not None:
        current_user.full_name = user_update.full_name
    
    if user_update.phone_number is not None:
        current_user.phone_number = user_update.phone_number
    
    if user_update.profile_picture_url is not None:
        current_user.profile_picture_url = user_update.profile_picture_url
    
    # Save changes
    db.commit()
    db.refresh(current_user)
    
    return current_user


@router.delete("/profile", status_code=status.HTTP_204_NO_CONTENT)
def deactivate_account(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Deactivate current user's account.
    Sets is_active to False instead of deleting.
    
    **Requires:** Valid JWT token
    
    **Returns:**
    - 204 No Content on success
    """
    current_user.is_active = False
    db.commit()
    
    return None
