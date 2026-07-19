from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.enums import SeedStage
from app.models.identity.user import User
from app.repositories.base import BaseRepository


class UserRepository(BaseRepository[User]):
    def __init__(self):
        # BaseRepository needs (db, model); the demo user methods receive db
        # as a parameter, so we bind the model here with a placeholder db.
        super().__init__(None, User)

    async def get_demo_user(self, db: AsyncSession) -> User | None:
        result = await db.execute(
            select(User).where(User.is_demo == True)
        )
        return result.scalar_one_or_none()

    async def create_demo_user(self, db: AsyncSession) -> User:
        user = User(
            name="Demo User",
            email="demo@selfseed.ai",
            avatar=None,
            timezone="UTC",
            country="India",
            level=1,
            xp=0,
            life_score=50,
            current_streak=0,
            longest_streak=0,
            seed_stage=SeedStage.SEED,
            is_demo=True,
        )

        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user