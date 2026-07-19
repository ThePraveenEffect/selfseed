from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.identity.user import User
from app.services.session import SessionService


async def get_current_user(
    db: AsyncSession = Depends(get_db)
):
    service = SessionService()
    return await service.get_or_create_demo_user(db)