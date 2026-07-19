from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db

from app.repositories.goal_repository import GoalRepository
from app.repositories.roadmap_repository import RoadmapRepository
from app.repositories.roadmap_step_repository import RoadmapStepRepository

from app.schemas.ai_goal_plan import AIPlan
from app.services.ai_service import AIService

router = APIRouter()


def get_ai_service(db: AsyncSession = Depends(get_db)):
    return AIService(
        goal_repo=GoalRepository(db),
        roadmap_repo=RoadmapRepository(db),
        roadmap_step_repo=RoadmapStepRepository(db),
    )


@router.post(
    "/goal-planner/{goal_id}",
    response_model=AIPlan,
)
async def goal_planner(
    goal_id: UUID,
    service: AIService = Depends(get_ai_service),
):
    return await service.generate_goal_plan(goal_id)