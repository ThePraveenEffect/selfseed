from uuid import UUID
from pydantic import BaseModel


class RoadmapStepResponse(BaseModel):
    id: UUID
    title: str
    description: str | None
    position: int
    estimated_days: int | None

    model_config = {
        "from_attributes": True
    }


class RoadmapResponse(BaseModel):
    id: UUID
    goal_id: UUID
    title: str
    summary: str | None
    estimated_duration_days: int | None

    steps: list[RoadmapStepResponse]

    model_config = {
        "from_attributes": True
    }