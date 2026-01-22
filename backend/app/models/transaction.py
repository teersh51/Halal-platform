"""
Transaction tracking models for profit distributions and audit logs.
Maintains complete history of all platform activities.
"""

from sqlalchemy import Column, String, Text, Numeric, Date, DateTime, ForeignKey, Enum as SQLEnum, JSON, Uuid
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
import enum

from app.database import Base


class DistributionStatus(str, enum.Enum):
    """Status of profit distribution."""
    CALCULATED = "calculated"      # Calculated but not distributed
    DISTRIBUTED = "distributed"    # Distribution completed


class ProfitDistribution(Base):
    """
    Profit distribution tracking for projects.
    Records when profits are calculated and distributed.
    
    Attributes:
        id: Unique UUID identifier
        project_id: Reference to project
        total_profit: Total profit amount
        platform_share: Platform's 20% share
        distribution_date: Date of distribution
        status: Distribution status
        notes: Optional notes
        created_at: Creation timestamp
    """
    
    __tablename__ = "profit_distributions"
    
    id = Column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )
    project_id = Column(
        Uuid,
        ForeignKey("projects.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    total_profit = Column(
        Numeric(15, 2),
        nullable=False,
        comment="Total profit amount"
    )
    platform_share = Column(
        Numeric(15, 2),
        nullable=False,
        comment="Platform's 20% profit share"
    )
    distribution_date = Column(
        Date,
        nullable=False,
        comment="Date of profit distribution"
    )
    status = Column(
        SQLEnum(DistributionStatus),
        default=DistributionStatus.CALCULATED,
        nullable=False
    )
    notes = Column(Text, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    
    # Relationships
    project = relationship("Project", backref="profit_distributions")
    
    def __repr__(self) -> str:
        return f"<ProfitDistribution(total={self.total_profit}, platform={self.platform_share})>"


class InvestmentReturn(Base):
    """
    Individual investor returns from profit distributions.
    Tracks how much each investor earned from each distribution.
    
    Attributes:
        id: Unique UUID identifier
        investment_id: Reference to investment
        profit_distribution_id: Reference to profit distribution
        investor_id: Reference to investor
        amount: Return amount for this investor
        percentage: Percentage of total profit
        created_at: Creation timestamp
    """
    
    __tablename__ = "investment_returns"
    
    id = Column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )
    investment_id = Column(
        Uuid,
        ForeignKey("investments.id", ondelete="CASCADE"),
        nullable=False
    )
    profit_distribution_id = Column(
        Uuid,
        ForeignKey("profit_distributions.id", ondelete="CASCADE"),
        nullable=False
    )
    investor_id = Column(
        Uuid,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    amount = Column(
        Numeric(15, 2),
        nullable=False,
        comment="Return amount for this investor"
    )
    percentage = Column(
        Numeric(5, 2),
        nullable=False,
        comment="Percentage of total profit"
    )
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    
    # Relationships
    investment = relationship("Investment", backref="returns")
    profit_distribution = relationship("ProfitDistribution", backref="returns")
    investor = relationship("User", backref="investment_returns")
    
    def __repr__(self) -> str:
        return f"<InvestmentReturn(amount={self.amount}, percentage={self.percentage}%)>"


class TransactionLog(Base):
    """
    Audit log for all platform activities.
    Maintains complete history for compliance and debugging.
    
    Attributes:
        id: Unique UUID identifier
        user_id: Optional reference to user who performed action
        project_id: Optional reference to related project
        action_type: Type of action performed
        description: Human-readable description
        extra_data: Additional JSON data about the action
        created_at: Action timestamp
    """
    
    __tablename__ = "transaction_logs"
    
    id = Column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )
    user_id = Column(
        Uuid,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )
    project_id = Column(
        Uuid,
        ForeignKey("projects.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )
    action_type = Column(
        String(100),
        nullable=False,
        comment="Type of action (e.g., 'investment_created', 'profit_calculated')"
    )
    description = Column(
        Text,
        nullable=True,
        comment="Human-readable description of action"
    )
    extra_data = Column(
        JSON,
        nullable=True,
        comment="Additional JSON data about the action"
    )
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True
    )
    
    # Relationships
    user = relationship("User", backref="transaction_logs")
    project = relationship("Project", backref="transaction_logs")
    
    def __repr__(self) -> str:
        return f"<TransactionLog(type='{self.action_type}')>"
