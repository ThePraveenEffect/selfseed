from datetime import date, datetime
from uuid import UUID

from pydantic import ConfigDict, Field

from app.models.enums import GoalCategory, GoalPriority, GoalStatus

from app.schemas.common import BaseResponse, SchemaBase


class GoalBase(SchemaBase):
    title: str = Field(..., max_length=200)
    description: str | None = None

    category: GoalCategory
    priority: GoalPriority = GoalPriority.MEDIUM

    target_value: float | None = None
    current_value: float = 0

    unit: str | None = None

    start_date: datetime | None = None
    target_date: datetime | None = None

    status: GoalStatus = GoalStatus.NOT_STARTED

    life_area: str | None = None

    color: str | None = None
    icon: str | None = None


class GoalCreate(GoalBase):
    pass


class GoalUpdate(SchemaBase):
    title: str | None = None
    description: str | None = None

    category: GoalCategory | None = None
    priority: GoalPriority | None = None

    target_value: float | None = None
    current_value: float | None = None

    unit: str | None = None

    start_date: datetime | None = None
    target_date: datetime |None = None

    status: GoalStatus | None = None

    life_area: str | None = None

    color: str | None = None
    icon: str | None = None


class GoalResponse(BaseResponse):
    user_id: UUID

    title: str
    description: str | None = None

    category: GoalCategory
    priority: GoalPriority
    status: GoalStatus

    progress: int

    target_value: int | None = None
    current_value: int

    estimated_duration_days: int | None = None

    target_date: datetime | None = None
    completed_at: datetime | None = None

    archived: bool

    model_config = ConfigDict(from_attributes=True)