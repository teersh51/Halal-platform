"""
Project management endpoints.
Handles CRUD operations for investment projects.
"""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import Optional, List
from decimal import Decimal
import math
from uuid import UUID

from app.database import get_db
from app.models.user import User
from app.models.project import Project, ProjectStatus
from app.models.transaction import TransactionLog
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectResponse, ProjectListResponse
from app.api.deps import get_current_user
from app.core.calculations import calculate_platform_participation


router = APIRouter(prefix="/api/projects", tags=["Projects"])


@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_project(
    project_data: ProjectCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create a new investment project.
    
    **Requires:** JWT authentication
    **Permission:** Project owners only
    
    **Process:**
    1. Validate user is project owner
    2. Calculate platform's 20% participation
    3. Create project in database
    4. Log transaction
    
    **Args:**
    - **title**: Project title (min 5 chars)
    - **description**: Detailed description (min 20 chars)
    - **category**: Optional category
    - **funding_goal**: Total funding needed (must be > 0)
    - **start_date**: Project start date
    - **end_date**: Optional end date
    
    **Returns:**
    - Created project with calculated platform_participation
    """
    # Check if user can create projects
    if current_user.user_type == "investor":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only project owners can create projects"
        )
    
    # Calculate platform participation (20% of funding goal)
    platform_participation = calculate_platform_participation(project_data.funding_goal)
    
    # Create project
    db_project = Project(
        owner_id=current_user.id,
        title=project_data.title,
        description=project_data.description,
        category=project_data.category,
        funding_goal=project_data.funding_goal,
        platform_participation=platform_participation,
        start_date=project_data.start_date,
        end_date=project_data.end_date,
        status=ProjectStatus.DRAFT
    )
    
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    
    # Log transaction
    log = TransactionLog(
        user_id=current_user.id,
        project_id=db_project.id,
        action_type="project_created",
        description=f"Created project: {db_project.title}",
        extra_data={
            "project_id": str(db_project.id),
            "funding_goal": str(project_data.funding_goal),
            "platform_participation": str(platform_participation)
        }
    )
    db.add(log)
    db.commit()
    
    return db_project


@router.get("", response_model=ProjectListResponse)
def list_projects(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    status: Optional[ProjectStatus] = Query(None, description="Filter by status"),
    category: Optional[str] = Query(None, description="Filter by category"),
    search: Optional[str] = Query(None, description="Search in title/description"),
    db: Session = Depends(get_db)
):
    """
    List all investment projects with pagination and filtering.
    
    **Query Parameters:**
    - **page**: Page number (default: 1)
    - **page_size**: Items per page (default: 10, max: 100)
    - **status**: Filter by project status
    - **category**: Filter by category
    - **search**: Search in title and description
    
    **Returns:**
    - Paginated list of projects
    - Total count and pagination info
    """
    # Build query
    query = db.query(Project)
    
    # Apply filters
    if status:
        query = query.filter(Project.status == status)
    
    if category:
        query = query.filter(Project.category == category)
    
    if search:
        search_filter = or_(
            Project.title.ilike(f"%{search}%"),
            Project.description.ilike(f"%{search}%")
        )
        query = query.filter(search_filter)
    
    # Get total count
    total = query.count()
    
    # Calculate pagination
    total_pages = math.ceil(total / page_size)
    offset = (page - 1) * page_size
    
    # Get paginated results
    projects = query.offset(offset).limit(page_size).all()
    
    return ProjectListResponse(
        projects=projects,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )


@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(project_id: UUID, db: Session = Depends(get_db)):
    """
    Get detailed information about a specific project.
    
    **Args:**
    - **project_id**: UUID of the project
    
    **Returns:**
    - Full project details
    
    **Raises:**
    - **404**: Project not found
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    return project


@router.put("/{project_id}", response_model=ProjectResponse)
def update_project(
    project_id: UUID,
    project_update: ProjectUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update a project.
    
    **Requires:** JWT authentication
    **Permission:** Project owner only
    
    **Args:**
    - **project_id**: UUID of the project
    - Fields to update (all optional)
    
    **Returns:**
    - Updated project
    
    **Raises:**
    - **404**: Project not found
    - **403**: Not the project owner
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    # Check ownership
    if project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to update this project"
        )
    
    # Update fields
    update_data = project_update.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        if field == "funding_goal" and value is not None:
            # Recalculate platform participation if funding goal changes
            setattr(project, field, value)
            project.platform_participation = calculate_platform_participation(value)
        else:
            setattr(project, field, value)
    
    db.commit()
    db.refresh(project)
    
    # Log transaction
    log = TransactionLog(
        user_id=current_user.id,
        project_id=project.id,
        action_type="project_updated",
        description=f"Updated project: {project.title}",
        extra_data={"updated_fields": list(update_data.keys())}
    )
    db.add(log)
    db.commit()
    
    return project


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(
    project_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete a project.
    
    **Requires:** JWT authentication
    **Permission:** Project owner only
    
    **Args:**
    - **project_id**: UUID of the project
    
    **Returns:**
    - 204 No Content on success
    
    **Raises:**
    - **404**: Project not found
    - **403**: Not the project owner
    - **400**: Project has active investments
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    # Check ownership
    if project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to delete this project"
        )
    
    # Check if project has investments
    if project.total_raised > 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete project with existing investments"
        )
    
    # Log before deletion
    log = TransactionLog(
        user_id=current_user.id,
        project_id=project.id,
        action_type="project_deleted",
        description=f"Deleted project: {project.title}"
    )
    db.add(log)
    
    # Delete project
    db.delete(project)
    db.commit()
    
    return None


@router.post("/{project_id}/publish", response_model=ProjectResponse)
def publish_project(
    project_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Publish a project (change status from DRAFT to ACTIVE).
    
    **Requires:** JWT authentication
    **Permission:** Project owner only
    
    **Args:**
    - **project_id**: UUID of the project
    
    **Returns:**
    - Updated project with ACTIVE status
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    if project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to publish this project"
        )
    
    if project.status != ProjectStatus.DRAFT:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot publish project with status: {project.status}"
        )
    
    project.status = ProjectStatus.ACTIVE
    db.commit()
    db.refresh(project)
    
    # Log transaction
    log = TransactionLog(
        user_id=current_user.id,
        project_id=project.id,
        action_type="project_published",
        description=f"Published project: {project.title}"
    )
    db.add(log)
    db.commit()
    
    return project
