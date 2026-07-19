from datetime import date
from uuid import UUID

from app.schemas.common import (
    BaseResponse,
    SchemaBase,
)


class HabitLogBase(SchemaBase):
    completed: bool = True

    value: float | None = None

    notes: str | None = None

    logged_for: date


class HabitLogCreate(HabitLogBase):
    habit_id: UUID


class HabitLogUpdate(SchemaBase):
    completed: bool | None = None

    value: float | None = None

    notes: str | None = None


class HabitLogResponse(BaseResponse):
    habit_id: UUID

    completed: bool

    value: float | None

    notes: str | None

    logged_for: date