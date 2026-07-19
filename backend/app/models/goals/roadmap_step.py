import uuid

from sqlalchemy import (
    Boolean,
    Enum,
    ForeignKey,
    Integer,
    Numeric,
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
from app.models.enums import StepStatus


class RoadmapStep(BaseModel):
    __tablename__ = "roadmap_steps"

    roadmap_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "roadmaps.id",
            ondelete="CASCADE",
        ),
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(200),
    )

    description: Mapped[str | None] = mapped_column(
        Text,
    )

    position: Mapped[int] = mapped_column(
        index=True,
    )

    status: Mapped[StepStatus] = mapped_column(
        Enum(StepStatus),
        default=StepStatus.NOT_STARTED,
    )

    progress: Mapped[float] = mapped_column(
        Numeric(5, 2),
        default=0,
    )

    estimated_days: Mapped[int | None]

    estimated_hours: Mapped[int | None]

    xp_reward: Mapped[int] = mapped_column(
        default=100,
    )

    life_score_reward: Mapped[int] = mapped_column(
        default=2,
    )

    unlocks_next: Mapped[bool] = mapped_column(
        default=True,
    )

    is_optional: Mapped[bool] = mapped_column(
        default=False,
    )

    ai_notes: Mapped[str | None] = mapped_column(
        Text,
    )

    roadmap_step_metadata: Mapped[dict | None] = mapped_column(
        JSONB,
    )

    # ---------------- Relationships ---------------- #

    roadmap = relationship(
        "Roadmap",
        back_populates="steps",
    )

    tasks = relationship(
        "Task",
        back_populates="roadmap_step",
        cascade="all, delete-orphan",
        order_by="Task.position",
    )


