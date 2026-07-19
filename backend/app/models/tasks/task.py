import uuid
from datetime import datetime

from sqlalchemy import (    
    Boolean,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    Text,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from sqlalchemy.dialects.postgresql import JSONB

from app.models.base import BaseModel
from app.models.enums import (
    TaskPriority,
    TaskStatus,
)


class Task(BaseModel):
    __tablename__ = "tasks"

    roadmap_step_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "roadmap_steps.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(200),
    )

    description: Mapped[str | None] = mapped_column(
        Text,
    )

    position: Mapped[int] = mapped_column(
        default=1,
    )

    status: Mapped[TaskStatus] = mapped_column(
        Enum(TaskStatus),
        default=TaskStatus.NOT_STARTED,
    )

    priority: Mapped[TaskPriority] = mapped_column(
        Enum(TaskPriority),
        default=TaskPriority.MEDIUM,
    )

    due_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
    )

    estimated_minutes: Mapped[int | None]

    actual_minutes: Mapped[int | None]

    xp_reward: Mapped[int] = mapped_column(
        default=25,
    )

    life_score_reward: Mapped[int] = mapped_column(
        default=1,
    )

    ai_generated: Mapped[bool] = mapped_column(
        default=True,
    )

    completed: Mapped[bool] = mapped_column(
        default=False,
    )

    task_metadata: Mapped[dict | None] = mapped_column(
        JSONB,
    )

    # ---------------- Relationships ---------------- #

    roadmap_step = relationship(
        "RoadmapStep",
        back_populates="tasks",
    )