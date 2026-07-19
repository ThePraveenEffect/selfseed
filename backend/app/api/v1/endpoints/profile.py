from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.models.identity.user import User

router = APIRouter()


@router.get("/me")
async def get_profile(
    current_user: User = Depends(get_current_user),
):
    return {
        "id": str(current_user.id),
        "name": current_user.name,
        "email": current_user.email,
        "level": current_user.level,
        "xp": current_user.xp,
        "life_score": current_user.life_score,
        "current_streak": current_user.current_streak,
        "longest_streak": current_user.longest_streak,
        "seed_stage": current_user.seed_stage.value
        if current_user.seed_stage
        else None,
        "is_demo": current_user.is_demo,
    }
