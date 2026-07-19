from app.repositories.workout_repository import WorkoutRepository
from app.models.fitness.workout import Workout
from app.models.enums import WorkoutType
from app.services.base import BaseService


class WorkoutService(BaseService[WorkoutRepository]):
    async def list(self, user_id=None):
        items = await self.repository.get_all()
        if user_id is None:
            return items
        return [w for w in items if str(w.user_id) == str(user_id)]

    async def create(self, data: dict):
        data = dict(data)
        cols = {c.name for c in Workout.__table__.columns}
        data = {k: v for k, v in data.items() if k in cols and v is not None}
        if "type" not in data:
            data["type"] = WorkoutType.STRENGTH
        obj = Workout(**data)
        return await self.repository.create(obj)
