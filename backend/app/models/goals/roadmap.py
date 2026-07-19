import uuid

from sqlalchemy import (
    Boolean,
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
from app.models.enums import RoadmapStatus


class Roadmap(BaseModel):
    __tablename__ = "roadmaps"

    goal_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "goals.id",
            ondelete="CASCADE",
        ),
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(200),
    )

    summary: Mapped[str | None] = mapped_column(
        Text,
    )

    version: Mapped[int] = mapped_column(
        default=1,
    )

    status: Mapped[RoadmapStatus] = mapped_column(
        Enum(RoadmapStatus),
        default=RoadmapStatus.DRAFT,
    )

    generated_by_ai: Mapped[bool] = mapped_column(
        default=True,
    )

    accepted: Mapped[bool] = mapped_column(
        default=False,
    )

    is_current: Mapped[bool] = mapped_column(
        default=True,
    )

    estimated_duration_days: Mapped[int | None]

    roadmap_metadata: Mapped[dict | None] = mapped_column(
        JSONB,
    )

    # ---------------- Relationships ---------------- #

    goal = relationship(
        "Goal",
        back_populates="roadmaps",
    )

    steps = relationship(
        "RoadmapStep",
        back_populates="roadmap",
        cascade="all, delete-orphan",
        order_by="RoadmapStep.position",
    )