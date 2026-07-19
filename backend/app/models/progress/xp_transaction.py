from __future__ import annotations

import enum
import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey, Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
if TYPE_CHECKING:
    from app.models.identity.user import User


class XPSource(str, enum.Enum):
    TASK = "task"
    HABIT = "habit"
    WORKOUT = "workout"
    LEARNING = "learning"
    JOURNAL = "journal"
    DAILY_CHECKIN = "daily_checkin"
    GOAL = "goal"
    ROADMAP_STEP = "roadmap_step"
    AI = "ai"
    BONUS = "bonus"
    SYSTEM = "system"


class XPTransaction(BaseModel):
    __tablename__ = "xp_transactions"

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
    )

    amount: Mapped[int] = mapped_column(Integer)

    source: Mapped[XPSource] = mapped_column(
        Enum(XPSource, name="xp_source_enum"),
        index=True,
    )

    reference_id: Mapped[uuid.UUID | None] = mapped_column(
        nullable=True,
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(150),
    )

    description: Mapped[str | None]

    balance_after: Mapped[int | None]

    awarded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
    )

    user: Mapped["User"] = relationship(
        back_populates="xp_transactions",
    )