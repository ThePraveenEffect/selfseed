# app/models/daily_checkin.py

from datetime import date

from sqlalchemy import ForeignKey, Integer, String, Float, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class DailyCheckin(BaseModel):
    __tablename__ = "daily_checkins"

    user_id = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
    )

    date: Mapped[date]

    mood: Mapped[int]

    energy: Mapped[int]

    stress: Mapped[int]

    sleep_hours: Mapped[float]

    water_liters: Mapped[float]

    weight: Mapped[float | None]

    notes: Mapped[str | None] = mapped_column(
        String(500),
    )

    user = relationship(
        "User",
        back_populates="daily_checkins",
    )

    __table_args__ = (
    UniqueConstraint("user_id", "date", name="uq_daily_checkin_user_date"),
    )