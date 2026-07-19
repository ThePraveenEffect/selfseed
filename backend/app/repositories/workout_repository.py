from app.models.fitness.workout import Workout
from app.repositories.base import BaseRepository
from sqlalchemy.ext.asyncio import AsyncSession


class WorkoutRepository(BaseRepository[Workout]):
    def __init__(self, db: AsyncSession):
        super().__init__(db, Workout)


# workout_repository = WorkoutRepository()