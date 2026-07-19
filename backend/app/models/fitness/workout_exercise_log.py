import uuid
from enum import Enum

from sqlalchemy import (
    Enum as SQLEnum,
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

from app.models.base import BaseModel


class ExerciseResult(str, Enum):
    COMPLETED = "completed"
    PARTIAL = "partial"
    SKIPPED = "skipped"
    FAILED = "failed"


class WorkoutExerciseLog(BaseModel):
    __tablename__ = "workout_exercise_logs"

    # ---------------------------------
    # Relationships
    # ---------------------------------

    session_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "workout_sessions.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    exercise_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "exercises.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    workout_exercise_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey(
            "workout_exercises.id",
            ondelete="SET NULL",
        ),
        nullable=True,
        index=True,
    )

    # ---------------------------------
    # Order
    # ---------------------------------

    position: Mapped[int] = mapped_column(
        default=1,
    )

    # ---------------------------------
    # Actual Performance
    # ---------------------------------

    completed_sets: Mapped[int] = mapped_column(
        default=0,
    )

    completed_reps: Mapped[int | None]

    duration_seconds: Mapped[int | None]

    distance_meters: Mapped[int | None]

    weight_kg: Mapped[float | None] = mapped_column(
        Numeric(6, 2),
    )

    rest_seconds: Mapped[int | None]

    calories_burned: Mapped[int | None]

    # ---------------------------------
    # User Feedback
    # ---------------------------------

    perceived_difficulty: Mapped[int | None]

    pain_level: Mapped[int | None]

    energy_after: Mapped[int | None]

    notes: Mapped[str | None] = mapped_column(
        Text,
    )

    # ---------------------------------
    # Result
    # ---------------------------------

    result: Mapped[ExerciseResult] = mapped_column(
        SQLEnum(ExerciseResult),
        default=ExerciseResult.COMPLETED,
        nullable=False,
    )

    is_personal_record: Mapped[bool] = mapped_column(
        default=False,
    )

    # ---------------------------------
    # Relationships
    # ---------------------------------

    session = relationship(
        "WorkoutSession",
        back_populates="exercise_logs",
    )

    exercise = relationship(
        "Exercise",
        back_populates="exercise_logs",
    )

    workout_exercise = relationship(
        "WorkoutExercise",
    )