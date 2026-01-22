"""
Investment tracking endpoints.
Handles investment creation, portfolio viewing, and profit distributions.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from decimal import Decimal
from uuid import UUID

from app.database import get_db
from app.models.user import User
from app.models.project import Project, ProjectStatus
from app.models.investment import Investment, InvestmentStatus
from app.models.transaction import TransactionLog, ProfitDistribution, InvestmentReturn, DistributionStatus
from app.schemas.investment import (
    InvestmentCreate, InvestmentResponse, InvestmentWithProject,
    PortfolioSummary, ProfitDistributionCreate, ProfitDistributionResponse
)
from app.api.deps import get_current_user
from app.core.calculations import calculate_platform_profit_share, distribute_profits


router = APIRouter(prefix="/api/investments", tags=["Investments"])


@router.post("", response_model=InvestmentResponse, status_code=status.HTTP_201_CREATED)
def create_investment(
    investment_data: InvestmentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create a new investment (declarative only - no money transfer).
    
    **Important:** This is declarative tracking only. No actual money is transferred.
    
    **Requires:** JWT authentication
    
    **Process:**
    1. Validate project exists and is active
    2. Create investment record
    3. Update project's total_raised
    4. Log transaction
    
    **Args:**
    - **project_id**: UUID of project to invest in
    - **amount**: Investment amount
    - **notes**: Optional notes
    
    **Returns:**
    - Created investment record
    
    **Raises:**
    - **404**: Project not found
    - **400**: Project not accepting investments
    """
    # Get project
    project = db.query(Project).filter(Project.id == investment_data.project_id).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    # Check project status
    if project.status not in [ProjectStatus.ACTIVE, ProjectStatus.FUNDED]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Project is not accepting investments (status: {project.status})"
        )
    
    # Check if user is trying to invest in their own project
    if project.owner_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You cannot invest in your own project"
        )
    
    # Create investment
    db_investment = Investment(
        project_id=investment_data.project_id,
        investor_id=current_user.id,
        amount=investment_data.amount,
        notes=investment_data.notes,
        status=InvestmentStatus.COMMITTED
    )
    
    db.add(db_investment)
    
    # Update project total_raised
    project.total_raised += investment_data.amount
    
    # Check if funding goal reached
    if project.total_raised >= project.funding_goal:
        project.status = ProjectStatus.FUNDED
    
    db.commit()
    db.refresh(db_investment)
    
    # Log transaction
    log = TransactionLog(
        user_id=current_user.id,
        project_id=project.id,
        action_type="investment_created",
        description=f"Invested {investment_data.amount} in {project.title}",
        extra_data={
            "investment_id": str(db_investment.id),
            "amount": str(investment_data.amount),
            "project_total_raised": str(project.total_raised)
        }
    )
    db.add(log)
    db.commit()
    
    return db_investment


@router.get("", response_model=List[InvestmentResponse])
def list_my_investments(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all investments made by the current user.
    
    **Requires:** JWT authentication
    
    **Returns:**
    - List of user's investments
    """
    investments = db.query(Investment)\
        .filter(Investment.investor_id == current_user.id)\
        .order_by(Investment.investment_date.desc())\
        .all()
    
    return investments


@router.get("/portfolio", response_model=PortfolioSummary)
def get_portfolio(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get portfolio summary with all investments and returns.
    
    **Requires:** JWT authentication
    
    **Returns:**
    - Total invested amount
    - Number of active investments
    - Number of projects
    - Total returns earned
    - List of investments with project details
    """
    # Get all user investments with project details
    investments = db.query(Investment).filter(
        Investment.investor_id == current_user.id
    ).all()
    
    # Calculate totals
    total_invested = sum(inv.amount for inv in investments)
    active_investments = len([inv for inv in investments if inv.status == InvestmentStatus.ACTIVE])
    total_projects = len(set(inv.project_id for inv in investments))
    
    # Calculate total returns
    returns = db.query(InvestmentReturn).filter(
        InvestmentReturn.investor_id == current_user.id
    ).all()
    total_returns = sum(ret.amount for ret in returns)
    
    # Build investment list with project details
    investments_with_projects = []
    for inv in investments:
        project = db.query(Project).filter(Project.id == inv.project_id).first()
        investments_with_projects.append(
            InvestmentWithProject(
                **inv.__dict__,
                project_title=project.title if project else "Unknown",
                project_status=project.status if project else "unknown"
            )
        )
    
    return PortfolioSummary(
        total_invested=total_invested,
        active_investments=active_investments,
        total_projects=total_projects,
        total_returns=total_returns,
        investments=investments_with_projects
    )


@router.get("/{investment_id}", response_model=InvestmentResponse)
def get_investment(
    investment_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    """
    Get details of a specific investment.
    
    **Requires:** JWT authentication
    **Permission:** Investment owner only
    
    **Args:**
    - **investment_id**: UUID of the investment
    
    **Returns:**
    - Investment details
    
    **Raises:**
    - **404**: Investment not found
    - **403**: Not your investment
    """
    investment = db.query(Investment).filter(Investment.id == investment_id).first()
    
    if not investment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Investment not found"
        )
    
    if investment.investor_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to view this investment"
        )
    
    return investment


@router.post("/profits/distribute", response_model=ProfitDistributionResponse)
def distribute_project_profits(
    distribution_data: ProfitDistributionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Calculate and distribute profits for a project.
    Platform takes 20% share, remainder distributed proportionally to investors.
    
    **Requires:** JWT authentication
    **Permission:** Project owner only
    
    **Process:**
    1. Validate project ownership
    2. Calculate platform's 20% share
    3. Distribute remaining 80% proportionally among investors
    4. Create profit distribution and return records
    5. Update investment statuses
    
    **Args:**
    - **project_id**: UUID of the project
    - **total_profit**: Total profit to distribute
    - **distribution_date**: Date of distribution
    - **notes**: Optional notes
    
    **Returns:**
    - Profit distribution record with investor shares
    """
    # Get project
    project = db.query(Project).filter(Project.id == distribution_data.project_id).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    # Check ownership
    if project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only project owner can distribute profits"
        )
    
    # Calculate platform share
    platform_share = calculate_platform_profit_share(distribution_data.total_profit)
    
    # Get all investments for this project
    investments = db.query(Investment).filter(
        Investment.project_id == distribution_data.project_id
    ).all()
    
    if not investments:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No investments found for this project"
        )
    
    # Prepare investment data for distribution calculation
    investment_data = [
        {"investor_id": str(inv.investor_id), "amount": inv.amount}
        for inv in investments
    ]
    
    # Calculate distribution
    distribution = distribute_profits(distribution_data.total_profit, investment_data)
    
    # Create profit distribution record
    profit_dist = ProfitDistribution(
        project_id=distribution_data.project_id,
        total_profit=distribution_data.total_profit,
        platform_share=platform_share,
        distribution_date=distribution_data.distribution_date,
        status=DistributionStatus.CALCULATED,
        notes=distribution_data.notes
    )
    
    db.add(profit_dist)
    db.commit()
    db.refresh(profit_dist)
    
    # Create investment return records
    investor_shares = {}
    for inv in investments:
        investor_id_str = str(inv.investor_id)
        return_amount = distribution.get(investor_id_str, Decimal("0"))
        
        if return_amount > 0:
            # Calculate percentage
            percentage = (return_amount / distribution_data.total_profit) * 100
            
            inv_return = InvestmentReturn(
                investment_id=inv.id,
                profit_distribution_id=profit_dist.id,
                investor_id=inv.investor_id,
                amount=return_amount,
                percentage=percentage
            )
            db.add(inv_return)
            investor_shares[investor_id_str] = return_amount
    
    db.commit()
    
    # Log transaction
    log = TransactionLog(
        user_id=current_user.id,
        project_id=project.id,
        action_type="profit_distributed",
        description=f"Distributed {distribution_data.total_profit} profit for {project.title}",
        extra_data={
            "total_profit": str(distribution_data.total_profit),
            "platform_share": str(platform_share),
            "investor_count": len(investments)
        }
    )
    db.add(log)
    db.commit()
    
    return ProfitDistributionResponse(
        id=profit_dist.id,
        project_id=profit_dist.project_id,
        total_profit=profit_dist.total_profit,
        platform_share=profit_dist.platform_share,
        distribution_date=profit_dist.distribution_date,
        status=profit_dist.status,
        notes=profit_dist.notes,
        created_at=profit_dist.created_at,
        investor_shares=investor_shares
    )


@router.get("/profits/project/{project_id}", response_model=List[ProfitDistributionResponse])
def get_project_profits(
    project_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all profit distributions for a project.
    
    **Requires:** JWT authentication
    **Permission:** Project owner or investor in the project
    
    **Args:**
    - **project_id**: UUID of the project
    
    **Returns:**
    - List of profit distributions
    """
    # Get project
    project = db.query(Project).filter(Project.id == project_id).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    # Check permission (owner or investor)
    is_owner = project.owner_id == current_user.id
    is_investor = db.query(Investment).filter(
        Investment.project_id == project_id,
        Investment.investor_id == current_user.id
    ).first() is not None
    
    if not (is_owner or is_investor):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to view this project's profits"
        )
    
    # Get profit distributions
    distributions = db.query(ProfitDistribution).filter(
        ProfitDistribution.project_id == project_id
    ).order_by(ProfitDistribution.distribution_date.desc()).all()
    
    return distributions
