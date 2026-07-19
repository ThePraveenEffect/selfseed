from typing import Generic, TypeVar

from app.repositories.base import BaseRepository

RepositoryType = TypeVar("RepositoryType", bound=BaseRepository)


class BaseService(Generic[RepositoryType]):
    def __init__(self, repository: RepositoryType):
        self.repository = repository

    # REMOVED 'db' parameter from all methods below:

    async def create(self, data, user_id=None):
        # If your BaseRepository.create needs a user_id, pass it here
        return await self.repository.create(data)

    async def get(self, obj_id):
        return await self.repository.get(obj_id)

    async def list(self):
        # Adjust arguments if your repository filters by user
        return await self.repository.get_all()

    async def update(self, obj_id, data):
        return await self.repository.update(obj_id, data)

    async def delete(self, obj_id):
        return await self.repository.delete(obj_id)
