from __future__ import annotations

import enum
from typing import TYPE_CHECKING
import uuid

from sqlalchemy import Enum, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
if TYPE_CHECKING:
    from app.models.identity.user import User
    from app.models.learning.learning_session import LearningSession
    from app.models.learning.learning_topic import LearningTopic



class LearningPathStatus(str, enum.Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    PAUSED = "paused"
    ARCHIVED = "archived"


class LearningPath(BaseModel):
    __tablename__ = "learning_paths"

   
    user_id = mapped_column(ForeignKey("users.id"))

    user = relationship(
        "User",
        back_populates="learning_paths",
    )

    topics: Mapped[list["LearningTopic"]] = relationship(
        "LearningTopic",
        back_populates="path",
        cascade="all, delete-orphan",
    )

    sessions: Mapped[list["LearningSession"]] = relationship(
        "LearningSession",
        back_populates="path",
        cascade="all, delete-orphan",
    )
