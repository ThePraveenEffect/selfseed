from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, get_current_user
from app.models.identity.user import User

from app.repositories.notification_repository import NotificationRepository
from app.schemas.notification import (
    NotificationCreate,
    NotificationUpdate,
    NotificationResponse,
)
from app.services.notification_service import NotificationService

router = APIRouter()


def get_service(db: AsyncSession):
    return NotificationService(NotificationRepository(db))


@router.post("/", response_model=NotificationResponse)
async def create_notification(
    payload: NotificationCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = get_service(db)
    data = payload.model_dump()
    data["user_id"] = current_user.id
    return await service.create(data)


@router.get("/", response_model=list[NotificationResponse])
async def list_notifications(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = get_service(db)
    return await service.list(user_id=current_user.id)


@router.get("/{notification_id}", response_model=NotificationResponse)
async def get_notification(
    notification_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    service = get_service(db)
    obj = await service.get(notification_id)
    if not obj:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Notification not found")
    return obj


@router.patch("/{notification_id}", response_model=NotificationResponse)
async def update_notification(
    notification_id: UUID,
    payload: NotificationUpdate,
    db: AsyncSession = Depends(get_db),
):
    service = get_service(db)
    obj = await service.update(
        notification_id, payload.model_dump(exclude_unset=True)
    )
    if not obj:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Notification not found")
    return obj


@router.delete("/{notification_id}")
async def delete_notification(
    notification_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await get_service(db).delete(notification_id)
    return {"message": "Notification deleted"}
