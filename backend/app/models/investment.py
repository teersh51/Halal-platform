"""
Investment model for tracking user investments in projects.
All investments are declarative (no actual money movement in MVP).
"""

from sqlalchemy import Column, String, Text, Numeric, DateTime, ForeignKey, Enum as SQLEnum, Uuid
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
import enum

from app.database import Base


class InvestmentStatus(str, enum.Enum):
    """Enumeration for investment status."""
    COMMITTED = "committed"  # Investment committed
    ACTIVE = "active"        # Investment active in project
    COMPLETED = "completed"  # Project completed, investment returned
    WITHDRAWN = "withdrawn"  # Investment withdrawn


class Investment(Base):
    """
    Investment tracking model.
    Records individual user investments in projects (declarative only).
    
    Attributes:
        id: Unique UUID identifier
        project_id: Reference to invested project
        investor_id: Reference to investor user
        amount: Investment amount (declarative)
        investment_date: When investment was made
        status: Current investment status
        notes: Optional notes about the investment
        created_at: Creation timestamp
        updated_at: Last update timestamp
    """
    
    __tablename__ = "investments"
    
    # Primary Key
    id = Column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4,
        comment="Unique investment identifier"
    )
    
    # Foreign Keys
    project_id = Column(
        Uuid,
        ForeignKey("projects.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Reference to invested project"
    )
    investor_id = Column(
        Uuid,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Reference to investor user"
    )
    
    # Investment Details
    amount = Column(
        Numeric(15, 2),
        nullable=False,
        comment="Investment amount (declarative - no actual money)"
    )
    investment_date = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        comment="Investment date and time"
    )
    status = Column(
        SQLEnum(InvestmentStatus),
        default=InvestmentStatus.COMMITTED,
        nullable=False,
        comment="Current investment status"
    )
    notes = Column(
        Text,
        nullable=True,
        comment="Optional notes about this investment"
    )
    
    # Timestamps
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        comment="Creation timestamp"
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
        comment="Last update timestamp"
    )
    
    # Relationships
    project = relationship("Project", backref="investments")
    investor = relationship("User", backref="investments")
    
    def __repr__(self) -> str:
        """String representation of Investment."""
        return f"<Investment(amount={self.amount}, status='{self.status}')>"
