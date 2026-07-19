# app/models/user.py

from typing import TYPE_CHECKING

from sqlalchemy import Boolean
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Enum
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base import BaseModel
from app.models.enums import SeedStage
if TYPE_CHECKING:
    from app.models.progress.xp_transaction import XPTransaction
    from app.models.notifications.notification import Notification
    from app.models.progress.life_score_history import LifeScoreHistory
    from app.models.progress.user_achievement import UserAchievement
    from app.models.learning.learning_path import LearningPath



class User(BaseModel):
    __tablename__ = "users"

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False,
    )

    avatar: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    timezone: Mapped[str] = mapped_column(
        String(50),
        default="UTC",
    )

    country: Mapped[str | None] = mapped_column(
        String(100),
    )

    level: Mapped[int] = mapped_column(
        Integer,
        default=1,
    )

    xp: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    life_score: Mapped[int] = mapped_column(
        Integer,
        default=50,
    )

    current_streak: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    longest_streak: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    seed_stage: Mapped[SeedStage] = mapped_column(
        Enum(SeedStage),
        default=SeedStage.SEED,
    )

    is_demo: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    # Relationships
    goals = relationship(
        "Goal",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    habits = relationship(
        "Habit",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    journal_entries = relationship(
        "JournalEntry",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    daily_checkins = relationship(
        "DailyCheckin",
        back_populates="user",
        cascade="all, delete-orphan",
    )



    ai_conversations = relationship(
        "AIConversation",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    notifications: Mapped[list["Notification"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )

    xp_transactions: Mapped[list["XPTransaction"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )

    life_score_history: Mapped[list["LifeScoreHistory"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )

    ai_conversations = relationship(
       "AIConversation",
       back_populates="user",
       cascade="all, delete-orphan",
    )

    ai_plans = relationship(
        "AIPlan",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    workouts = relationship(
        "Workout",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    workout_sessions = relationship(
        "WorkoutSession",
        back_populates="user",
        cascade="all, delete-orphan",
    )
    
    achievements: Mapped[list["UserAchievement"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )

    learning_paths: Mapped[list["LearningPath"]] = relationship(
        "LearningPath",
        back_populates="user",
        cascade="all, delete-orphan",
    )