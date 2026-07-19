from __future__ import annotations

import uuid
from datetime import date

from sqlalchemy import ForeignKey, Integer, String, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
from app.models.identity.user import User


class LifeScoreHistory(BaseModel):
    __tablename__ = "life_score_history"

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
    )

    overall_score: Mapped[int] = mapped_column(
        Integer,
    )

    body_score: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    mind_score: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    career_score: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    life_score: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    calculated_for: Mapped[date] = mapped_column(
        Date,
        index=True,
    )

    reason: Mapped[str | None] = mapped_column(
        String(255),
    )

    user: Mapped["User"] = relationship(
        back_populates="life_score_history",
    )