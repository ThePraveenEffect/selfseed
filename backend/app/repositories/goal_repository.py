from sqlalchemy.ext.asyncio import AsyncSession
from app.models.goals.goal import Goal
from app.repositories.base import BaseRepository

from uuid import UUID
from sqlalchemy import select

class GoalRepository(BaseRepository[Goal]):
    def __init__(self, db: AsyncSession):
        super().__init__(db, Goal)

    async def get_by_user(self, user_id: UUID):
        result = await self.db.execute(
            select(Goal).where(Goal.user_id == user_id)
        )
        return result.scalars().all()
