from datetime import datetime
from uuid import UUID

from app.models.enums import WorkoutSessionStatus

from app.schemas.common import BaseResponse, SchemaBase


class WorkoutSessionBase(SchemaBase):
    status: WorkoutSessionStatus = WorkoutSessionStatus.IN_PROGRESS

    started_at: datetime | None = None

    completed_at: datetime | None = None

    duration_seconds: int | None = None

    calories_burned: int | None = None

    notes: str | None = None


class WorkoutSessionCreate(WorkoutSessionBase):
    workout_id: UUID


class WorkoutSessionUpdate(SchemaBase):
    status: WorkoutSessionStatus | None = None
    completed_at: datetime | None = None
    duration_seconds: int | None = None
    calories_burned: int | None = None
    notes: str | None = None


class WorkoutSessionResponse(BaseResponse):
    user_id: UUID
    workout_id: UUID

    status: WorkoutSessionStatus

    started_at: datetime | None
    completed_at: datetime | None

    duration_seconds: int | None

    calories_burned: int | None

    notes: str | None