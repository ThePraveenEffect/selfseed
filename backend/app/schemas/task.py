from datetime import datetime
from uuid import UUID

from pydantic import Field

from app.models.enums import (
    TaskPriority,
    TaskStatus,
)

from app.schemas.common import (
    BaseResponse,
    SchemaBase,
)


class TaskBase(SchemaBase):
    title: str = Field(..., max_length=200)

    description: str | None = None

    priority: TaskPriority = TaskPriority.MEDIUM

    status: TaskStatus = TaskStatus.NOT_STARTED

    due_date: datetime | None = None

    estimated_minutes: int | None = None

    actual_minutes: int | None = None

    xp_reward: int = 0

    order_index: int = 0

    is_ai_generated: bool = False


class TaskCreate(TaskBase):
    goal_id: UUID | None = None

    roadmap_step_id: UUID | None = None


class TaskUpdate(SchemaBase):
    title: str | None = None

    description: str | None = None

    priority: TaskPriority | None = None

    status: TaskStatus | None = None

    due_date: datetime | None = None

    estimated_minutes: int | None = None

    actual_minutes: int | None = None

    xp_reward: int | None = None

    order_index: int | None = None

    is_ai_generated: bool | None = None


class TaskResponse(BaseResponse):
    user_id: UUID

    goal_id: UUID | None

    roadmap_step_id: UUID | None

    title: str

    description: str | None

    priority: TaskPriority

    status: TaskStatus

    due_date: datetime | None

    estimated_minutes: int | None

    actual_minutes: int | None

    xp_reward: int

    order_index: int

    is_ai_generated: bool