# app/services/goal_service.py
from uuid import UUID

from app.services.base import BaseService
from app.models.goals.goal import Goal
from app.schemas.goal import GoalCreate
from app.repositories.goal_repository import GoalRepository

class GoalService(BaseService[GoalRepository]):
    async def list(self, user_id: UUID):
        return await self.repository.get_by_user(user_id)


    async def create(self, user_id, payload: GoalCreate):
        payload_data = payload.model_dump()
        
        # 1. Inspect the SQLAlchemy model's actual table columns
        valid_columns = Goal.__table__.columns.keys()
        
        # 2. Extract only matching keys to prevent TypeError crashes
        model_kwargs = {k: v for k, v in payload_data.items() if k in valid_columns}
        
        # 3. Explicitly map known name variants if your DB columns use a different naming convention
        # For example, if your DB columns are named 'current' and 'target' instead of *_value:
        if "current" in valid_columns and "current_value" in payload_data:
            model_kwargs["current"] = payload_data["current_value"]
        if "target" in valid_columns and "target_value" in payload_data:
            model_kwargs["target"] = payload_data["target_value"]

        # 4. Bind the user association and create the database entity
        db_obj = Goal(
            **model_kwargs,
            user_id=user_id
        )
        
        return await self.repository.create(db_obj)
