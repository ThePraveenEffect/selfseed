from uuid import UUID

from pydantic import Field

from app.models.enums import WorkoutDifficulty

from app.schemas.common import BaseResponse, SchemaBase


class WorkoutBase(SchemaBase):
    title: str = Field(..., max_length=200)

    description: str | None = None

    difficulty: WorkoutDifficulty

    estimated_minutes: int

    calories_estimate: int | None = None

    ai_generated: bool = False


class WorkoutCreate(WorkoutBase):
    pass


class WorkoutUpdate(SchemaBase):
    title: str | None = None
    description: str | None = None
    difficulty: WorkoutDifficulty | None = None
    estimated_minutes: int | None = None
    calories_estimate: int | None = None
    ai_generated: bool | None = None


class WorkoutResponse(BaseResponse):
    user_id: UUID

    title: str

    description: str | None

    difficulty: WorkoutDifficulty

    estimated_minutes: int

    calories_estimate: int | None

    ai_generated: bool