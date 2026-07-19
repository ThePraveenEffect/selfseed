import uuid
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    Column,
    Text,
)

from sqlalchemy.orm import (
    Mapped,
   
    mapped_column,
    relationship,
)

from app.models.base import BaseModel
from app.models.enums import (
    GoalCategory,
    GoalPriority,
    GoalStatus,
)


class Goal(BaseModel):
    __tablename__ = "goals"

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(200),
    )

    description: Mapped[str | None] = mapped_column(
        Text,
    )

    category: Mapped[GoalCategory] = mapped_column(
        Enum(GoalCategory),
        default=GoalCategory.PERSONAL,
    )

    priority: Mapped[GoalPriority] = mapped_column(
        Enum(GoalPriority),
        default=GoalPriority.MEDIUM,
    )

    status: Mapped[GoalStatus] = mapped_column(
        Enum(GoalStatus),
        default=GoalStatus.DRAFT,
    )

    progress: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    estimated_duration_days: Mapped[int | None]

    target_date: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
    )
    target_value = Column(Integer, nullable=True) 
    current_value = Column(Integer, default=0)

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
    )

    archived: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    # ---------------- Relationships ---------------- #

    user = relationship(
        "User",
        back_populates="goals",
    )

    roadmaps = relationship(
        "Roadmap",
        back_populates="goal",
        cascade="all, delete-orphan",
    )

    ai_plans = relationship(
        "AIPlan",
        back_populates="goal",
    )