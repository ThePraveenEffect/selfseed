from app.models.ai.ai import AIConversation
from app.repositories.base import BaseRepository
from sqlalchemy.ext.asyncio import AsyncSession

class AIRepository(BaseRepository[AIConversation]):
    def __init__(self, db: AsyncSession):
        super().__init__(db, AIConversation)


