# app/models/habit_log.py

from datetime import date

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class HabitLog(BaseModel):
    __tablename__ = "habit_logs"

    habit_id = mapped_column(
        ForeignKey("habits.id", ondelete="CASCADE"),
        index=True,
    )

    log_date: Mapped[date]

    value: Mapped[int] = mapped_column(default=1)

    notes: Mapped[str | None] = mapped_column(String(500))

    habit = relationship(
        "Habit",
        back_populates="logs",
    )