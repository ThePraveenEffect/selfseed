from __future__ import annotations

import enum
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Enum, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
if TYPE_CHECKING:
    from app.models.progress.user_achievement import UserAchievement



class AchievementCategory(str, enum.Enum):
    HABIT = "habit"
    FITNESS = "fitness"
    LEARNING = "learning"
    PRODUCTIVITY = "productivity"
    JOURNAL = "journal"
    GOAL = "goal"
    LIFE = "life"
    SPECIAL = "special"


class Achievement(BaseModel):
    __tablename__ = "achievements"

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
    )

    title: Mapped[str] = mapped_column(
        String(150),
    )

    description: Mapped[str] = mapped_column(
        String(500),
    )

    icon: Mapped[str]

    category: Mapped[AchievementCategory] = mapped_column(
        Enum(AchievementCategory),
        index=True,
    )

    xp_reward: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    required_value: Mapped[int]

    is_hidden: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    users: Mapped[list["UserAchievement"]] = relationship(
        back_populates="achievement",
        cascade="all, delete-orphan",
    )