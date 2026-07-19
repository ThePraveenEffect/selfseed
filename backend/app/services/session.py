from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.user_repository import UserRepository


class SessionService:

    def __init__(self):
        self.repo = UserRepository()

    async def get_or_create_demo_user(self, db):
        user = await self.repo.get_demo_user(db)

        if user:
            return user

        return await self.repo.create_demo_user(db)