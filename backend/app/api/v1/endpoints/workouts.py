from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_current_user
from app.models.identity.user import User

from app.repositories.workout_repository import WorkoutRepository
from app.schemas.workout import (
    WorkoutCreate,
    WorkoutUpdate,
)
from app.services.workout_service import WorkoutService
from app.api.v1.endpoints._serialize import to_dict

router = APIRouter()


def get_service(db: AsyncSession):
    return WorkoutService(WorkoutRepository(db))


@router.post("/")
async def create_workout(
    payload: WorkoutCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    data = payload.model_dump()
    data["user_id"] = current_user.id
    return to_dict(await get_service(db).create(data))


@router.get("/")
async def list_workouts(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    items = await get_service(db).list(user_id=current_user.id)
    return [to_dict(i) for i in items]


@router.get("/{workout_id}")
async def get_workout(
    workout_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    obj = await get_service(db).get(workout_id)
    if not obj:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Workout not found")
    return to_dict(obj)


@router.patch("/{workout_id}")
async def update_workout(
    workout_id: UUID,
    payload: WorkoutUpdate,
    db: AsyncSession = Depends(get_db),
):
    obj = await get_service(db).update(workout_id, payload.model_dump(exclude_unset=True))
    if not obj:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Workout not found")
    return to_dict(obj)


@router.delete("/{workout_id}")
async def delete_workout(
    workout_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await get_service(db).delete(workout_id)
    return {"message": "Workout deleted"}
