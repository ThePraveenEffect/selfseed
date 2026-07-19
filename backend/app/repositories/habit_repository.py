from app.models.habits.habit import Habit
from app.repositories.base import BaseRepository
from sqlalchemy.ext.asyncio import AsyncSession


class HabitRepository(BaseRepository[Habit]):
    def __init__(self, db: AsyncSession):
        super().__init__(db, Habit)


# habit_repository = HabitRepository()