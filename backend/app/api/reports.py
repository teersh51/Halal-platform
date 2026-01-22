"""
Reporting and analytics endpoints.
Provides dashboard statistics and transaction history.
"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import List, Optional
from datetime import datetime, timedelta
from decimal import Decimal

from app.database import get_db
from app.models.user import User
from app.models.project import Project, ProjectStatus
from app.models.investment import Investment
from app.models.transaction import TransactionLog, ProfitDistribution
from app.api.deps import get_current_user
from pydantic import BaseModel


router = APIRouter(prefix="/api/reports", tags=["Reports"])


class DashboardStats(BaseModel):
    """Dashboard statistics schema."""
    total_projects: int
    active_projects: int
    total_investments: int
    total_invested: Decimal
    total_raised: Decimal
    platform_total_participation: Decimal
    platform_total_profits: Decimal
    total_users: int


class TransactionLogResponse(BaseModel):
    """Transaction log response schema."""
    id: str
    user_id: Optional[str]
    project_id: Optional[str]
    action_type: str
    description: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.get("/dashboard", response_model=DashboardStats)
def get_dashboard_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get platform dashboard statistics.
    
    **Requires:** JWT authentication
    
    **Returns:**
    - Total and active projects count
    - Total investments count
    - Total amount invested by users
    - Total amount raised across all projects
    - Platform's total participation (20% of all projects)
    - Platform's total profits earned (20% of distributed profits)
    - Total users count
    """
    # Project statistics
    total_projects = db.query(func.count(Project.id)).scalar()
    active_projects = db.query(func.count(Project.id))\
        .filter(Project.status == ProjectStatus.ACTIVE)\
        .scalar()
    
    # Investment statistics
    total_investments = db.query(func.count(Investment.id)).scalar()
    total_invested = db.query(func.sum(Investment.amount)).scalar() or Decimal("0")
    
    # Total raised across all projects
    total_raised = db.query(func.sum(Project.total_raised)).scalar() or Decimal("0")
    
    # Platform participation (sum of all projects' platform_participation)
    platform_participation = db.query(func.sum(Project.platform_participation)).scalar() or Decimal("0")
    
    # Platform profits (sum of all platform_share from profit distributions)
    platform_profits = db.query(func.sum(ProfitDistribution.platform_share)).scalar() or Decimal("0")
    
    # Total users
    total_users = db.query(func.count(User.id)).scalar()
    
    return DashboardStats(
        total_projects=total_projects or 0,
        active_projects=active_projects or 0,
        total_investments=total_investments or 0,
        total_invested=total_invested,
        total_raised=total_raised,
        platform_total_participation=platform_participation,
        platform_total_profits=platform_profits,
        total_users=total_users or 0
    )


@router.get("/my-stats", response_model=dict)
def get_my_statistics(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get current user's personal statistics.
    
    **Requires:** JWT authentication
    
    **Returns:**
    - User's total investments
    - Total invested amount
    - Number of projects invested in
    - Total returns earned
    - Owned projects count (if project owner)
    """
    # Investment statistics
    user_investments = db.query(Investment).filter(
        Investment.investor_id == current_user.id
    ).all()
    
    total_investments = len(user_investments)
    total_invested = sum(inv.amount for inv in user_investments)
    projects_invested = len(set(inv.project_id for inv in user_investments))
    
    # Returns from investments
    from app.models.transaction import InvestmentReturn
    returns = db.query(InvestmentReturn).filter(
        InvestmentReturn.investor_id == current_user.id
    ).all()
    total_returns = sum(ret.amount for ret in returns)
    
    # Owned projects (if project owner)
    owned_projects = 0
    owned_projects_raised = Decimal("0")
    if current_user.user_type in ["project_owner", "both"]:
        owned_projects = db.query(func.count(Project.id)).filter(
            Project.owner_id == current_user.id
        ).scalar()
        owned_projects_raised = db.query(func.sum(Project.total_raised)).filter(
            Project.owner_id == current_user.id
        ).scalar() or Decimal("0")
    
    return {
        "total_investments": total_investments,
        "total_invested": str(total_invested),
        "projects_invested": projects_invested,
        "total_returns": str(total_returns),
        "owned_projects": owned_projects or 0,
        "owned_projects_raised": str(owned_projects_raised),
        "roi_percentage": str(round((total_returns / total_invested * 100), 2) if total_invested > 0 else 0)
    }


@router.get("/transactions", response_model=List[TransactionLogResponse])
def get_transaction_history(
    limit: int = Query(50, ge=1, le=200, description="Number of transactions to return"),
    action_type: Optional[str] = Query(None, description="Filter by action type"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get transaction history for current user.
    
    **Requires:** JWT authentication
    
    **Query Parameters:**
    - **limit**: Number of transactions (default: 50, max: 200)
    - **action_type**: Filter by action type
    
    **Returns:**
    - List of transactions ordered by date (newest first)
    """
    query = db.query(TransactionLog).filter(
        TransactionLog.user_id == current_user.id
    )
    
    if action_type:
        query = query.filter(TransactionLog.action_type == action_type)
    
    transactions = query.order_by(desc(TransactionLog.created_at))\
        .limit(limit)\
        .all()
    
    return [
        TransactionLogResponse(
            id=str(t.id),
            user_id=str(t.user_id) if t.user_id else None,
            project_id=str(t.project_id) if t.project_id else None,
            action_type=t.action_type,
            description=t.description,
            created_at=t.created_at
        )
        for t in transactions
    ]


@router.get("/activity", response_model=List[TransactionLogResponse])
def get_platform_activity(
    limit: int = Query(20, ge=1, le=100, description="Number of activities to return"),
    db: Session = Depends(get_db)
):
    """
    Get recent platform activity (public).
    Shows recent investments and project creations.
    
    **Query Parameters:**
    - **limit**: Number of activities (default: 20, max: 100)
    
    **Returns:**
    - List of recent platform activities
    """
    # Get recent transactions (public actions only)
    public_actions = [
        "project_created",
        "project_published",
        "investment_created",
        "profit_distributed"
    ]
    
    transactions = db.query(TransactionLog).filter(
        TransactionLog.action_type.in_(public_actions)
    ).order_by(desc(TransactionLog.created_at))\
        .limit(limit)\
        .all()
    
    return [
        TransactionLogResponse(
            id=str(t.id),
            user_id=str(t.user_id) if t.user_id else None,
            project_id=str(t.project_id) if t.project_id else None,
            action_type=t.action_type,
            description=t.description,
            created_at=t.created_at
        )
        for t in transactions
    ]
