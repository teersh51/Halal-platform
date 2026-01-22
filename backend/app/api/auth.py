"""
Authentication endpoints: register, login, token management.
Handles user registration and JWT token generation.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
from app.schemas.auth import LoginRequest, Token
from app.core.security import get_password_hash, verify_password, create_access_token
from app.api.deps import get_current_user


router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user account.
    
    **Process:**
    1. Check if email already exists
    2. Hash the password
    3. Create user in database
    4. Return user data (without password)
    
    **Args:**
    - **email**: Valid email address
    - **password**: Minimum 8 characters
    - **full_name**: User's full name
    - **phone_number**: Optional phone number
    - **user_type**: investor, project_owner, or both
    
    **Returns:**
    - User object with ID and timestamps
    
    **Raises:**
    - **400**: Email already registered
    """
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Hash password
    hashed_password = get_password_hash(user_data.password)
    
    # Create user object
    db_user = User(
        email=user_data.email,
        hashed_password=hashed_password,
        full_name=user_data.full_name,
        phone_number=user_data.phone_number,
        user_type=user_data.user_type
    )
    
    # Save to database
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user


@router.post("/login", response_model=Token)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """
    Login with email and password.
    
    **Process:**
    1. Verify email exists
    2. Verify password is correct
    3. Generate JWT access token
    4. Return token
    
    **Args:**
    - **email**: User's email address
    - **password**: User's password
    
    **Returns:**
    - JWT access token (valid for 30 minutes)
    
    **Raises:**
    - **401**: Invalid email or password
    """
    # Get user by email
    user = db.query(User).filter(User.email == login_data.email).first()
    
    # Verify user exists and password is correct
    if not user or not verify_password(login_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Check if user is active
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive"
        )
    
    # Create access token
    access_token = create_access_token(data={"sub": user.email})
    
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me", response_model=UserResponse)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    """
    Get current authenticated user's information.
    
    **Requires:** Valid JWT token in Authorization header
    
    **Returns:**
    - Current user's profile data
    
    **Example:**
    ```
    GET /api/auth/me
    Authorization: Bearer <your_jwt_token>
    ```
    """
    return current_user


