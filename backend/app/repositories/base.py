from typing import Generic, TypeVar
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

ModelType = TypeVar("ModelType")

class BaseRepository(Generic[ModelType]):
    # Accept both the session and the target model class
    def __init__(self, db: AsyncSession, model: type[ModelType]):
        self.db = db
        self.model = model

    async def get(self, obj_id):
        result = await self.db.execute(
            select(self.model).where(self.model.id == obj_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self):
        result = await self.db.execute(select(self.model))
        return result.scalars().all()

    async def create(self, obj: ModelType):
        self.db.add(obj)
        await self.db.commit()
        await self.db.refresh(obj)
        return obj

    async def update(self, obj_id, data):
        obj = await self.get(obj_id)

        if obj is None:
            return None

        update_data = (
            data.model_dump(exclude_unset=True)
            if hasattr(data, "model_dump")
            else data
        )

        for field, value in update_data.items():
            if hasattr(obj, field):
                setattr(obj, field, value)

        await self.db.commit()
        await self.db.refresh(obj)

        return obj

    async def delete(self, obj_id):
        obj = await self.get(obj_id)

        if obj is None:
            return False

        await self.db.delete(obj)
        await self.db.commit()

        return True
