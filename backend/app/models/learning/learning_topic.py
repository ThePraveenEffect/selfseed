from __future__ import annotations

import enum
from typing import TYPE_CHECKING
import uuid

from sqlalchemy import Enum, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
if TYPE_CHECKING:
    from app.models.learning.learning_path import LearningPath
    from app.models.learning.learning_session import LearningSession



class LearningTopicStatus(str, enum.Enum):
    LOCKED = "locked"
    AVAILABLE = "available"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class LearningTopic(BaseModel):
    __tablename__ = "learning_topics"

    path_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("learning_paths.id", ondelete="CASCADE"),
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(200),
    )

    description: Mapped[str | None] = mapped_column(
        Text,
    )

    order: Mapped[int]

    estimated_minutes: Mapped[int]

    resource_url: Mapped[str | None]

    status: Mapped[LearningTopicStatus] = mapped_column(
        Enum(LearningTopicStatus),
        default=LearningTopicStatus.LOCKED,
    )

    path: Mapped["LearningPath"] = relationship(
        back_populates="topics",
    )

    sessions: Mapped[list["LearningSession"]] = relationship(
        back_populates="topic",
        cascade="all, delete-orphan",
    )