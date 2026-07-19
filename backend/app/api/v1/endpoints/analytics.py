from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db
from app.models.identity.user import User
from app.models.goals.goal import Goal
from app.models.habits.habit import Habit
from app.models.journal.journal import JournalEntry

router = APIRouter()


@router.get("/")
async def analytics(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    goals = (
        await db.scalar(
            select(func.count()).select_from(Goal).where(Goal.user_id == current_user.id)
        )
        or 0
    )
    habits = (
        await db.scalar(
            select(func.count()).select_from(Habit).where(Habit.user_id == current_user.id)
        )
        or 0
    )
    entries = (
        await db.scalar(
            select(func.count())
            .select_from(JournalEntry)
            .where(JournalEntry.user_id == current_user.id)
        )
        or 0
    )

    return {
        "level": current_user.level,
        "xp": current_user.xp,
        "life_score": current_user.life_score,
        "current_streak": current_user.current_streak,
        "counts": {
            "goals": goals,
            "habits": habits,
            "journal_entries": entries,
        },
    }
