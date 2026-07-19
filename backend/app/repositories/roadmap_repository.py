from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.goals.roadmap import Roadmap
from app.repositories.base import BaseRepository


class RoadmapRepository(BaseRepository[Roadmap]):
    def __init__(self, db):
        super().__init__(db, Roadmap)

    async def get_by_goal(self, goal_id):
        result = await self.db.execute(
            select(Roadmap)
            .where(Roadmap.goal_id == goal_id)
            .options(
                selectinload(Roadmap.steps)
            )
        )

        return result.scalar_one_or_none()


# roadmap_repository = RoadmapRepository()