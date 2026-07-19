from app.models.notifications.notification import Notification
from app.repositories.base import BaseRepository
from sqlalchemy.ext.asyncio import AsyncSession


class NotificationRepository(BaseRepository[Notification]):
    def __init__(self, db: AsyncSession):
        super().__init__(db, Notification)


# notification_repository = NotificationRepository()