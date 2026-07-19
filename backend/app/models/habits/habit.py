# app/models/habits/habit.py

from datetime import date

from sqlalchemy import Boolean, Enum, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
from app.models.enums import GoalCategory, HabitFrequency


class Habit(BaseModel):
    __tablename__ = "habits"
    __table_args__ = (
    UniqueConstraint(
        "user_id",
        "title",
        name="uq_user_habit_title",
    ),
)

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
    )

    title: Mapped[str] = mapped_column(String(150))
    description: Mapped[str | None] = mapped_column(String(500))

    category: Mapped[GoalCategory] = mapped_column(
        Enum(GoalCategory),
        index=True,
    )

    frequency: Mapped[HabitFrequency] = mapped_column(
        Enum(HabitFrequency),
    )

    target_value: Mapped[int] = mapped_column(default=1)

    unit: Mapped[str] = mapped_column(
        String(20),
        default="times",
    )

    color: Mapped[str | None]
    icon: Mapped[str | None]

    active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    started_on: Mapped[date | None]

    user = relationship(
        "User",
        back_populates="habits",
    )

    logs = relationship(
        "HabitLog",
        back_populates="habit",
        cascade="all, delete-orphan",
    )