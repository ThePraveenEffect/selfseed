from sqlalchemy.exc import IntegrityError

from app.repositories.habit_repository import HabitRepository
from app.models.habits.habit import Habit
from app.services.base import BaseService


class HabitService(BaseService[HabitRepository]):
    async def list(self, user_id=None):
        items = await self.repository.get_all()
        if user_id is None:
            return items
        return [h for h in items if str(h.user_id) == str(user_id)]

    async def create(self, data: dict):
        cols = {c.name for c in Habit.__table__.columns}
        obj = Habit(**{k: v for k, v in data.items() if k in cols and v is not None})
        try:
            return await self.repository.create(obj)
        except IntegrityError:
            # e.g. duplicate (user_id, title) — surface a clean conflict
            raise ValueError("A habit with this title already exists.")
