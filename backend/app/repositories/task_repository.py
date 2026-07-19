from app.models.tasks.task import Task
from app.repositories.base import BaseRepository
from sqlalchemy.ext.asyncio import AsyncSession


class TaskRepository(BaseRepository[Task]):
    def __init__(self, db: AsyncSession):
        super().__init__(db, Task)


# task_repository = TaskRepository()