from __future__ import annotations

from datetime import datetime
from uuid import UUID

from app.models.enums import NotificationType
from app.schemas.common import BaseResponse, SchemaBase


class NotificationBase(SchemaBase):
    title: str
    message: str
    type: NotificationType


class NotificationCreate(NotificationBase):
    scheduled_for: datetime | None = None


class NotificationUpdate(SchemaBase):
    title: str | None = None
    message: str | None = None
    type: NotificationType | None = None
    scheduled_for: datetime | None = None
    is_read: bool | None = None


class NotificationResponse(BaseResponse):
    user_id: UUID

    title: str
    message: str
    type: NotificationType

    is_read: bool
    scheduled_for: datetime | None = None
    read_at: datetime | None = None