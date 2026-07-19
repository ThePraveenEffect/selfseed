from __future__ import annotations

from typing import TYPE_CHECKING
import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
if TYPE_CHECKING:
    from app.models.learning.learning_topic import LearningTopic
    from app.models.learning.learning_path import LearningPath



class LearningSession(BaseModel):
    __tablename__ = "learning_sessions"

    topic_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("learning_topics.id", ondelete="CASCADE")
    )

    path_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("learning_paths.id", ondelete="CASCADE")
    )

    topic: Mapped["LearningTopic"] = relationship(
        "LearningTopic",
        back_populates="sessions",
    )

    path: Mapped["LearningPath"] = relationship(
        "LearningPath",
        back_populates="sessions",
    )

    started_at: Mapped[datetime]

    completed_at: Mapped[datetime | None]

    duration_minutes: Mapped[int]

    completion_percentage: Mapped[int] = mapped_column(
        default=100,
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
    )

    ai_summary: Mapped[str | None] = mapped_column(
        Text,
    )

    is_completed: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )
