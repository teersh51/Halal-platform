"""
Pydantic schemas for investment tracking.
Handles investment creation and profit distribution.
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from datetime import datetime, date
from uuid import UUID
from decimal import Decimal

from app.models.investment import InvestmentStatus


class InvestmentBase(BaseModel):
    """Base investment schema."""
    project_id: UUID = Field(..., description="Project to invest in")
    amount: Decimal = Field(..., gt=0, description="Investment amount")
    notes: Optional[str] = Field(None, description="Optional notes")


class InvestmentCreate(InvestmentBase):
    """Schema for creating an investment."""
    pass


class InvestmentResponse(BaseModel):
    """Schema for investment data in responses."""
    id: UUID
    project_id: UUID
    investor_id: UUID
    amount: Decimal
    investment_date: datetime
    status: InvestmentStatus
    notes: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class InvestmentWithProject(InvestmentResponse):
    """Investment response with project details."""
    project_title: str
    project_status: str


class PortfolioSummary(BaseModel):
    """Summary of user's investment portfolio."""
    total_invested: Decimal
    active_investments: int
    total_projects: int
    total_returns: Decimal
    investments: List[InvestmentWithProject]


class ProfitDistributionCreate(BaseModel):
    """Schema for creating a profit distribution."""
    project_id: UUID
    total_profit: Decimal = Field(..., gt=0, description="Total profit to distribute")
    distribution_date: date
    notes: Optional[str] = None


class ProfitDistributionResponse(BaseModel):
    """Schema for profit distribution response."""
    id: UUID
    project_id: UUID
    total_profit: Decimal
    platform_share: Decimal
    distribution_date: date
    status: str
    notes: Optional[str]
    created_at: datetime
    investor_shares: Optional[Dict[str, Decimal]] = None
    
    class Config:
        from_attributes = True


class InvestmentReturnResponse(BaseModel):
    """Schema for individual investment return."""
    id: UUID
    investment_id: UUID
    profit_distribution_id: UUID
    investor_id: UUID
    amount: Decimal
    percentage: Decimal
    created_at: datetime
    
    class Config:
        from_attributes = True
