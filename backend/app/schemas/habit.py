from uuid import UUID

from pydantic import Field

from app.models.enums import (
    HabitCategory,
    HabitFrequency,
)

from app.schemas.common import (
    BaseResponse,
    SchemaBase,
)


class HabitBase(SchemaBase):
    title: str = Field(..., max_length=200)

    description: str | None = None

    category: HabitCategory

    frequency: HabitFrequency

    target_count: int = 1

    reminder_time: str | None = None

    color: str | None = None

    icon: str | None = None

    xp_reward: int = 0

    active: bool = True


class HabitCreate(HabitBase):
    pass


class HabitUpdate(SchemaBase):
    title: str | None = None

    description: str | None = None

    category: HabitCategory | None = None

    frequency: HabitFrequency | None = None

    target_count: int | None = None

    reminder_time: str | None = None

    color: str | None = None

    icon: str | None = None

    xp_reward: int | None = None

    active: bool | None = None


class HabitResponse(BaseResponse):
    user_id: UUID

    title: str

    description: str | None

    category: HabitCategory

    frequency: HabitFrequency

    target_count: int

    reminder_time: str | None

    color: str | None

    icon: str | None

    xp_reward: int

    active: bool