from app.models.learning.learning_path import LearningPath
from app.repositories.base import BaseRepository
from sqlalchemy.ext.asyncio import AsyncSession


class LearningRepository(BaseRepository[LearningPath]):
    def __init__(self, db: AsyncSession):
        super().__init__(db, LearningPath)


# learning_repository = LearningRepository()