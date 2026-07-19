from sqlalchemy import (
    Boolean,
    Enum,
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
    ExerciseDifficulty,
    ExerciseEquipment,
    MuscleGroup,
)


class Exercise(BaseModel):
    __tablename__ = "exercises"

    name: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        index=True,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
    )

    muscle_group: Mapped[MuscleGroup] = mapped_column(
        Enum(MuscleGroup),
        index=True,
    )

    equipment: Mapped[ExerciseEquipment] = mapped_column(
        Enum(ExerciseEquipment),
        default=ExerciseEquipment.BODYWEIGHT,
    )

    difficulty: Mapped[ExerciseDifficulty] = mapped_column(
        Enum(ExerciseDifficulty),
        default=ExerciseDifficulty.BEGINNER,
    )

    instructions: Mapped[str | None] = mapped_column(
        Text,
    )

    tips: Mapped[str | None] = mapped_column(
        Text,
    )

    is_compound: Mapped[bool] = mapped_column(
        default=False,
    )

    is_active: Mapped[bool] = mapped_column(
        default=True,
    )

    exercise_metadata: Mapped[dict | None] = mapped_column(
        JSONB,
    )

    # ---------------- Relationships ---------------- #

    workouts = relationship(
        "WorkoutExercise",
        back_populates="exercise",
    )
    exercise_logs = relationship(
        "WorkoutExerciseLog",
        back_populates="exercise",
    )