from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import EmailStr

from app.models.enums import SeedStage
from app.schemas.common import BaseResponse, SchemaBase


class UserBase(SchemaBase):
    full_name: str
    email: EmailStr
    avatar_url: str | None = None
    bio: str | None = None
    timezone: str
    country: str
    is_demo: bool = True


class UserUpdate(SchemaBase):
    full_name: str | None = None
    avatar_url: str | None = None
    bio: str | None = None
    timezone: str | None = None
    country: str | None = None


class UserStatsResponse(SchemaBase):
    total_xp: int
    level: int
    current_streak: int
    longest_streak: int
    life_score: float


class UserProfileResponse(BaseResponse):
    full_name: str
    email: EmailStr
    avatar_url: str | None = None
    bio: str | None = None

    timezone: str
    country: str

    total_xp: int
    level: int

    current_streak: int
    longest_streak: int

    seed_stage: SeedStage
    is_demo: bool

    onboarding_completed: bool

    last_active_at: datetime | None = None


class UserResponse(UserProfileResponse):
    pass