from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_current_user
from app.models.identity.user import User

from app.repositories.habit_repository import HabitRepository
from app.schemas.habit import (
    HabitCreate,
    HabitUpdate,
)
from app.services.habit_service import HabitService
from app.api.v1.endpoints._serialize import to_dict

router = APIRouter()


def get_service(db: AsyncSession):
    repo = HabitRepository(db)
    return HabitService(repo)


@router.post("/")
async def create_habit(
    payload: HabitCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    data = payload.model_dump()
    data["user_id"] = current_user.id
    try:
        return to_dict(await get_service(db).create(data))
    except ValueError as e:
        raise HTTPException(status.HTTP_409_CONFLICT, str(e))


@router.get("/")
async def list_habits(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    items = await get_service(db).list(user_id=current_user.id)
    return [to_dict(i) for i in items]


@router.get("/{habit_id}")
async def get_habit(
    habit_id: int,
    db: AsyncSession = Depends(get_db),
):
    obj = await get_service(db).get(habit_id)
    if not obj:
        raise HTTPException(404, "Habit not found")
    return to_dict(obj)


@router.patch("/{habit_id}")
async def update_habit(
    habit_id: int,
    payload: HabitUpdate,
    db: AsyncSession = Depends(get_db),
):
    obj = await get_service(db).update(habit_id, payload.model_dump(exclude_unset=True))
    if not obj:
        raise HTTPException(404, "Habit not found")
    return to_dict(obj)


@router.delete("/{habit_id}")
async def delete_habit(
    habit_id: int,
    db: AsyncSession = Depends(get_db),
):
    await get_service(db).delete(habit_id)
    return {"message": "Habit deleted"}
