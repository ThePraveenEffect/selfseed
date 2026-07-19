from uuid import UUID

from pydantic import BaseModel


class GoalSummary(BaseModel):
    id: UUID
    title: str

    model_config = {"from_attributes": True}


class NextStep(BaseModel):
    id: UUID
    title: str | None

    model_config = {"from_attributes": True}


class DashboardResponse(BaseModel):
    goal: GoalSummary

    completed_steps: int

    total_steps: int

    progress: float

    next_step: NextStep | None