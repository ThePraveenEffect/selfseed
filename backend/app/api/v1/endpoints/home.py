from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db
from app.models.identity.user import User

from app.repositories.goal_repository import GoalRepository

router = APIRouter()


@router.get("/")
async def home(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    goals = await GoalRepository(db).get_by_user(current_user.id)
    goal = goals[0] if goals else None

    return {
        "user": {
            "name": current_user.name,
            "level": current_user.level,
            "xp": current_user.xp,
            "life_score": current_user.life_score,
            "current_streak": current_user.current_streak,
        },
        "active_goal": {
            "id": str(goal.id),
            "title": goal.title,
            "description": goal.description,
        }
        if goal
        else None,
        "stats": {
            "goals": len(goals),
            "level": current_user.level,
            "streak": current_user.current_streak,
        },
    }
