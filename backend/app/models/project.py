"""
Project model for investment opportunities.
Represents projects that users can invest in.
"""

from sqlalchemy import Column, String, Text, Numeric, Date, DateTime, ForeignKey, Enum as SQLEnum, JSON, Uuid
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
import enum

from app.database import Base


class ProjectStatus(str, enum.Enum):
    """Enumeration for project status lifecycle."""
    DRAFT = "draft"              # Project being created
    ACTIVE = "active"            # Accepting investments
    FUNDED = "funded"            # Funding goal reached
    IN_PROGRESS = "in_progress"  # Project executing
    COMPLETED = "completed"      # Project finished
    CANCELLED = "cancelled"      # Project cancelled


class Project(Base):
    """
    Investment project model.
    Represents business opportunities that can receive halal investments.
    
    Attributes:
        id: Unique UUID identifier
        owner_id: Reference to user who created the project
        title: Project name/title
        description: Detailed project description
        category: Project category (e.g., technology, agriculture)
        funding_goal: Total funding needed
        platform_participation: Platform's 20% funding contribution
        total_raised: Amount raised so far (declarative)
        start_date: Project start date
        end_date: Optional project end date
        status: Current project status
        documents_urls: JSON array of Firebase document URLs
        created_at: Creation timestamp
        updated_at: Last update timestamp
    """
    
    __tablename__ = "projects"
    
    # Primary Key
    id = Column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4,
        comment="Unique project identifier"
    )
    
    # Foreign Keys
    owner_id = Column(
        Uuid,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Project owner (creator)"
    )
    
    # Project Information
    title = Column(
        String(255),
        nullable=False,
        comment="Project title"
    )
    description = Column(
        Text,
        nullable=False,
        comment="Detailed project description"
    )
    category = Column(
        String(100),
        nullable=True,
        index=True,
        comment="Project category (e.g., technology, agriculture)"
    )
    
    # Financial Information
    funding_goal = Column(
        Numeric(15, 2),
        nullable=False,
        comment="Total funding goal"
    )
    platform_participation = Column(
        Numeric(15, 2),
        nullable=False,
        comment="Platform's 20% funding participation"
    )
    total_raised = Column(
        Numeric(15, 2),
        default=0,
        nullable=False,
        comment="Total amount raised (declarative)"
    )
    
    # Timeline
    start_date = Column(
        Date,
        nullable=False,
        comment="Project start date"
    )
    end_date = Column(
        Date,
        nullable=True,
        comment="Optional project end date"
    )
    
    # Status
    status = Column(
        SQLEnum(ProjectStatus),
        default=ProjectStatus.DRAFT,
        nullable=False,
        index=True,
        comment="Current project status"
    )
    
    # Documents
    documents_urls = Column(
        JSON,
        nullable=True,
        comment="Array of Firebase Storage URLs for documents"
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
    owner = relationship("User", backref="owned_projects")
    
    def __repr__(self) -> str:
        """String representation of Project."""
        return f"<Project(title='{self.title}', status='{self.status}')>"
