from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_current_user
from app.models.identity.user import User

from app.repositories.journal_repository import JournalRepository
from app.schemas.journal import (
    JournalCreate,
    JournalUpdate,
)
from app.services.journal_service import JournalService
from app.api.v1.endpoints._serialize import to_dict

router = APIRouter()


def get_service(db: AsyncSession):
    return JournalService(JournalRepository(db))


@router.post("/")
async def create_entry(
    payload: JournalCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    data = payload.model_dump()
    data["user_id"] = current_user.id
    return to_dict(await get_service(db).create(data))


@router.get("/")
async def list_entries(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    items = await get_service(db).list(user_id=current_user.id)
    return [to_dict(i) for i in items]


@router.get("/{entry_id}")
async def get_entry(
    entry_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    obj = await get_service(db).get(entry_id)
    if not obj:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Journal entry not found")
    return to_dict(obj)


@router.patch("/{entry_id}")
async def update_entry(
    entry_id: UUID,
    payload: JournalUpdate,
    db: AsyncSession = Depends(get_db),
):
    obj = await get_service(db).update(entry_id, payload.model_dump(exclude_unset=True))
    if not obj:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Journal entry not found")
    return to_dict(obj)


@router.delete("/{entry_id}")
async def delete_entry(
    entry_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await get_service(db).delete(entry_id)
    return {"message": "Journal entry deleted"}
