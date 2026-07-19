import uuid

from sqlalchemy import (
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

class WorkoutExercise(BaseModel):
    __tablename__ = "workout_exercises"

    workout_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "workouts.id",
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

    position: Mapped[int] = mapped_column(
        default=1,
    )

    sets: Mapped[int | None]

    reps: Mapped[int | None]

    duration_seconds: Mapped[int | None]

    distance_meters: Mapped[int | None]

    weight_kg: Mapped[float | None] = mapped_column(
        Numeric(6, 2),
    )

    rest_seconds: Mapped[int | None]

    tempo: Mapped[str | None] = mapped_column(
        String(20),
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
    )

    # ---------------- Relationships ---------------- #

    workout = relationship(
        "Workout",
        back_populates="exercises",
    )

    exercise = relationship(
        "Exercise",
        back_populates="workouts",
    )


