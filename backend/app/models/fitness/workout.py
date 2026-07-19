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
from app.models.enums import (
    WorkoutDifficulty,
    WorkoutStatus,
    WorkoutType,
)


class Workout(BaseModel):
    __tablename__ = "workouts"

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "users.id",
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

    type: Mapped[WorkoutType] = mapped_column(
        Enum(WorkoutType),
    )

    difficulty: Mapped[WorkoutDifficulty] = mapped_column(
        Enum(WorkoutDifficulty),
        default=WorkoutDifficulty.BEGINNER,
    )

    status: Mapped[WorkoutStatus] = mapped_column(
        Enum(WorkoutStatus),
        default=WorkoutStatus.ACTIVE,
    )

    estimated_duration_minutes: Mapped[int | None]

    estimated_calories_burned: Mapped[int | None]

    ai_generated: Mapped[bool] = mapped_column(
        default=True,
    )

    is_template: Mapped[bool] = mapped_column(
        default=True,
    )

    is_favorite: Mapped[bool] = mapped_column(
        default=False,
    )

    workout_metadata: Mapped[dict | None] = mapped_column(
        JSONB,
    )

    # ---------------- Relationships ---------------- #

    user = relationship(
        "User",
        back_populates="workouts",
    )

    exercises = relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan",
        order_by="WorkoutExercise.position",
    )

    sessions = relationship(
        "WorkoutSession",
        back_populates="workout",
        
    )

