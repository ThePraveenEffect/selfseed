from uuid import UUID
from datetime import datetime, date

from pydantic import BaseModel, ConfigDict

from app.models.enums import (
    XPSource,
    AchievementCategory,
)


# ==========================
# XP TRANSACTION
# ==========================

class XPTransactionBase(BaseModel):
    amount: int
    source: XPSource
    description: str | None = None
    reference_id: UUID | None = None


class XPTransactionRead(XPTransactionBase):
    id: UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)




# ==========================
# LIFE SCORE
# ==========================

class LifeScoreHistoryRead(BaseModel):
    id: UUID

    productivity_score: int
    fitness_score: int
    learning_score: int
    mindfulness_score: int
    consistency_score: int

    total_score: int

    calculated_for: date
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================
# ACHIEVEMENTS
# ==========================

class AchievementRead(BaseModel):
    id: UUID

    code: str
    name: str
    description: str

    category: AchievementCategory

    icon: str | None

    xp_reward: int

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================
# USER ACHIEVEMENTS
# ==========================

class UserAchievementRead(BaseModel):
    id: UUID

    achievement_id: UUID

    earned_at: datetime

    model_config = ConfigDict(from_attributes=True)