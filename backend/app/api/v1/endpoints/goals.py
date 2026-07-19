from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_current_user
from app.models.identity.user import User

from app.repositories.goal_repository import GoalRepository
from app.schemas.goal import (
    GoalCreate,
    GoalUpdate,
    GoalResponse,
)
from app.services.goal_service import GoalService

router = APIRouter()

DEMO_USER_ID = UUID("884e42ce-d434-4269-adfd-d65c6012f56f")


def get_goal_service(db: AsyncSession = Depends(get_db)) -> GoalService:
    repo = GoalRepository(db)
    return GoalService(repo)


@router.get("/", response_model=list[GoalResponse])
async def get_goals(
    service: GoalService = Depends(get_goal_service),
):
    return await service.list(DEMO_USER_ID)


@router.get("/{goal_id}", response_model=GoalResponse)
async def get_goal(
    goal_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    service = get_goal_service(db)

    goal = await service.get(goal_id)

    if not goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )

    return goal


@router.post(
    "/",
    response_model=GoalResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_goal(
    payload: GoalCreate,
    service: GoalService = Depends(get_goal_service),
):
    return await service.create(DEMO_USER_ID, payload)


@router.patch("/{goal_id}", response_model=GoalResponse)
async def update_goal(
    goal_id: UUID,
    payload: GoalUpdate,
    db: AsyncSession = Depends(get_db),
):
    service = get_goal_service(db)

    goal = await service.update(
        goal_id,
        payload,
    )

    if not goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )

    return goal


@router.delete("/{goal_id}")
async def delete_goal(
    goal_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    service = get_goal_service(db)

    deleted = await service.delete(goal_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )

    return {"message": "Goal deleted successfully"}
