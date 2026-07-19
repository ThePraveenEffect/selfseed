from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db

from app.repositories.roadmap_repository import RoadmapRepository

from app.schemas.roadmap import RoadmapResponse
from app.services.roadmap_service import RoadmapService
# from app.services.roadmap_step_service import get_service
from app.repositories.roadmap_step_repository import RoadmapStepRepository

from app.schemas.roadmap_step import RoadmapStepResponse, UpdateRoadmapStep

from app.services.roadmap_step_service import RoadmapStepService


router = APIRouter()


def get_roadmap_service(
    db: AsyncSession = Depends(get_db),
):
    return RoadmapService(
        RoadmapRepository(db)
    )

def get_service(
    db: AsyncSession = Depends(get_db),
):
    return RoadmapStepService(
        RoadmapStepRepository(db)
    )

@router.get(
    "/goals/{goal_id}",
    response_model=RoadmapResponse,
)
async def get_goal_roadmap(
    goal_id: UUID,
    service: RoadmapService = Depends(get_roadmap_service),
):
    return await service.get_goal_roadmap(goal_id)


@router.get(
    "/steps/{step_id}",
    response_model=RoadmapStepResponse,
)
async def get_step(
    step_id: UUID,
    service: RoadmapStepService = Depends(get_service),
):
    return await service.get_step(step_id)


@router.patch(
    "/steps/{step_id}",
    response_model=RoadmapStepResponse,
)
async def update_step(
    step_id,
    data: UpdateRoadmapStep,
    service: RoadmapStepService = Depends(get_service),
):
    return await service.update_step(
        step_id,
        data,
    )