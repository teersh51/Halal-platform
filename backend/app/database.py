"""
Database connection and session management.
Handles SQLAlchemy engine creation and session lifecycle.
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator

from app.config import settings


# Create SQLAlchemy engine
# - pool_pre_ping: Verify connections before using them
# - echo: Log SQL queries in debug mode
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=settings.DEBUG
)

# Create SessionLocal class for database sessions
# - autocommit=False: Require explicit commit
# - autoflush=False: Don't automatically flush
# - bind: Connect to our engine
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for all database models
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    """
    Dependency function that provides database sessions.
    Automatically handles session lifecycle:
    - Creates session
    - Yields it for use
    - Closes it when done (even if error occurs)
    
    Usage:
        @app.get("/items")
        def get_items(db: Session = Depends(get_db)):
            return db.query(Item).all()
    
    Yields:
        Session: SQLAlchemy database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """
    Initialize database by creating all tables.
    This should be called when starting the application.
    
    Note: In production, use Alembic migrations instead.
    """
    Base.metadata.create_all(bind=engine)
