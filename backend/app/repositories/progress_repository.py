from app.models.progress.xp_transaction import XPTransaction
from app.repositories.base import BaseRepository
from sqlalchemy.ext.asyncio import AsyncSession


class ProgressRepository(BaseRepository[XPTransaction]):
    def __init__(self, db: AsyncSession):
        super().__init__(db, XPTransaction)


# progress_repository = ProgressRepository()