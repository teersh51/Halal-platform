"""
Pydantic schemas for project data validation.
Handles investment project creation, updates, and responses.
"""

from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from datetime import datetime, date
from uuid import UUID
from decimal import Decimal

from app.models.project import ProjectStatus


class ProjectBase(BaseModel):
    """Base project schema with common fields."""
    title: str = Field(..., min_length=5, max_length=255, description="Project title")
    description: str = Field(..., min_length=20, description="Detailed project description")
    category: Optional[str] = Field(None, max_length=100, description="Project category")
    funding_goal: Decimal = Field(..., gt=0, description="Total funding goal")
    start_date: date = Field(..., description="Project start date")
    end_date: Optional[date] = Field(None, description="Optional project end date")
    
    @field_validator('end_date')
    @classmethod
    def validate_end_date(cls, v: Optional[date], info) -> Optional[date]:
        """Ensure end_date is after start_date."""
        if v and 'start_date' in info.data:
            start_date = info.data['start_date']
            if v <= start_date:
                raise ValueError('end_date must be after start_date')
        return v


class ProjectCreate(ProjectBase):
    """Schema for creating a new project."""
    pass


class ProjectUpdate(BaseModel):
    """Schema for updating a project. All fields optional."""
    title: Optional[str] = Field(None, min_length=5, max_length=255)
    description: Optional[str] = Field(None, min_length=20)
    category: Optional[str] = Field(None, max_length=100)
    funding_goal: Optional[Decimal] = Field(None, gt=0)
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    status: Optional[ProjectStatus] = None


class ProjectResponse(BaseModel):
    """Schema for project data in responses."""
    id: UUID
    owner_id: UUID
    title: str
    description: str
    category: Optional[str]
    funding_goal: Decimal
    platform_participation: Decimal
    total_raised: Decimal
    start_date: date
    end_date: Optional[date]
    status: ProjectStatus
    documents_urls: Optional[List[str]]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class ProjectListResponse(BaseModel):
    """Schema for paginated project list."""
    projects: List[ProjectResponse]
    total: int
    page: int
    page_size: int
    total_pages: int
