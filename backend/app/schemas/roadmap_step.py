from uuid import UUID

from pydantic import BaseModel

from app.models.enums import StepStatus


class RoadmapStepResponse(BaseModel):
    id: UUID
    roadmap_id: UUID

    title: str
    description: str | None

    position: int

    status: StepStatus

    progress: float

    estimated_days: int | None

    xp_reward: int

    life_score_reward: int

    model_config = {
        "from_attributes": True
    }

class UpdateRoadmapStep(BaseModel):
    status: StepStatus | None = None
    progress: float | None = None

