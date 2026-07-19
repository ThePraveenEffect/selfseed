from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from app.api.deps import get_db

from app.repositories.goal_repository import GoalRepository
from app.repositories.roadmap_repository import RoadmapRepository

from app.schemas.dashboard import DashboardResponse

from app.services.dashboard_service import DashboardService

router = APIRouter()


def get_dashboard_service(
    db: AsyncSession = Depends(get_db),
):
    return DashboardService(
        GoalRepository(db),
        RoadmapRepository(db),
    )


@router.get(
    "/{goal_id}",
    response_model=DashboardResponse,
)
async def dashboard(
    goal_id: UUID,
    service: DashboardService = Depends(get_dashboard_service),
):
    return await service.get_dashboard(goal_id)
