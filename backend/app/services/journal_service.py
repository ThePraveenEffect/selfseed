from app.repositories.journal_repository import JournalRepository
from app.models.journal.journal import JournalEntry
from app.services.base import BaseService


class JournalService(BaseService[JournalRepository]):
    async def list(self, user_id=None):
        items = await self.repository.get_all()
        if user_id is None:
            return items
        return [e for e in items if str(e.user_id) == str(user_id)]

    async def create(self, data: dict):
        cols = {c.name for c in JournalEntry.__table__.columns}
        obj = JournalEntry(**{k: v for k, v in data.items() if k in cols and v is not None})
        return await self.repository.create(obj)
