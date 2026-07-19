import uuid
from datetime import datetime
from enum import Enum

from sqlalchemy import (
    DateTime,
    Enum as SQLEnum,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
    func,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.models.base import BaseModel


class WorkoutSessionStatus(str, Enum):
    PLANNED = "planned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    SKIPPED = "skipped"
    CANCELLED = "cancelled"


class WorkoutSession(BaseModel):
    __tablename__ = "workout_sessions"

    # -------------------------
    # Ownership
    # -------------------------

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    workout_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "workouts.id",
            ondelete="SET NULL",
        ),
        nullable=True,
        index=True,
    )

    # -------------------------
    # Session
    # -------------------------

    status: Mapped[WorkoutSessionStatus] = mapped_column(
        SQLEnum(WorkoutSessionStatus),
        default=WorkoutSessionStatus.PLANNED,
        nullable=False,
    )

    scheduled_for: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
    )

    duration_minutes: Mapped[int | None]

    # -------------------------
    # Performance
    # -------------------------

    completion_percentage: Mapped[int] = mapped_column(
        default=0,
    )

    calories_burned: Mapped[int | None]

    average_heart_rate: Mapped[int | None]

    max_heart_rate: Mapped[int | None]

    total_volume_kg: Mapped[float | None] = mapped_column(
        Numeric(10, 2),
    )

    # -------------------------
    # User Feedback
    # -------------------------

    energy_before: Mapped[int | None]

    energy_after: Mapped[int | None]

    perceived_difficulty: Mapped[int | None]

    mood_after: Mapped[str | None] = mapped_column(
        String(50),
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
    )

    # -------------------------
    # AI
    # -------------------------

    ai_feedback: Mapped[str | None] = mapped_column(
        Text,
    )

    generated_xp: Mapped[int] = mapped_column(
        default=0,
    )

    life_score_delta: Mapped[int] = mapped_column(
        default=0,
    )

    analyzed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
    )

    # -------------------------
    # Relationships
    # -------------------------

    user = relationship(
        "User",
        back_populates="workout_sessions",
    )

    workout = relationship(
        "Workout",
        back_populates="sessions",
    )

    exercise_logs = relationship(
        "WorkoutExerciseLog",
        back_populates="session",
        cascade="all, delete-orphan",
    )


