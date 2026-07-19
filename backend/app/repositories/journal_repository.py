from app.models.journal.journal import JournalEntry
from app.repositories.base import BaseRepository
from sqlalchemy.ext.asyncio import AsyncSession

class JournalRepository(BaseRepository[JournalEntry]):
    def __init__(self, db: AsyncSession):
        super().__init__(db, JournalEntry)


# journal_repository = JournalRepository()