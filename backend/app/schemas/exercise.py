from uuid import UUID

from pydantic import Field

from app.models.enums import (
    ExerciseDifficulty,
    MuscleGroup,
)

from app.schemas.common import BaseResponse, SchemaBase


class ExerciseBase(SchemaBase):
    name: str = Field(..., max_length=150)

    description: str | None = None

    muscle_group: MuscleGroup

    difficulty: ExerciseDifficulty

    equipment: str | None = None

    instructions: str | None = None

    video_url: str | None = None

    image_url: str | None = None

    calories_per_rep: float | None = None


class ExerciseCreate(ExerciseBase):
    pass


class ExerciseUpdate(SchemaBase):
    name: str | None = None
    description: str | None = None
    muscle_group: MuscleGroup | None = None
    difficulty: ExerciseDifficulty | None = None
    equipment: str | None = None
    instructions: str | None = None
    video_url: str | None = None
    image_url: str | None = None
    calories_per_rep: float | None = None


class ExerciseResponse(BaseResponse):
    name: str
    description: str | None
    muscle_group: MuscleGroup
    difficulty: ExerciseDifficulty
    equipment: str | None
    instructions: str | None
    video_url: str | None
    image_url: str | None
    calories_per_rep: float | None