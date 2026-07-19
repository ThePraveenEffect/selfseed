from sqlalchemy.ext.asyncio import AsyncSession

from app.models.goals.roadmap_step import RoadmapStep
from app.repositories.base import BaseRepository


class RoadmapStepRepository(BaseRepository[RoadmapStep]):
    def __init__(self, db: AsyncSession):
        super().__init__(db, RoadmapStep)