from __future__ import annotations

import enum
import uuid

from sqlalchemy import Boolean, Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
from app.models.identity.user import User


class NotificationType(str, enum.Enum):
    REMINDER = "reminder"
    AI = "ai"
    ACHIEVEMENT = "achievement"
    WORKOUT = "workout"
    HABIT = "habit"
    GOAL = "goal"
    SYSTEM = "system"


class Notification(BaseModel):
    __tablename__ = "notifications"

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(200),
    )

    message: Mapped[str] = mapped_column(
        Text,
    )

    type: Mapped[NotificationType] = mapped_column(
        Enum(NotificationType),
        index=True,
    )

    is_read: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    action_url: Mapped[str | None]

    user: Mapped["User"] = relationship(
        back_populates="notifications",
    )