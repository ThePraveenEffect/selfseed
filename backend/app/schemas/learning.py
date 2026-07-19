from __future__ import annotations

from datetime import datetime
from uuid import UUID

from app.schemas.common import BaseResponse, SchemaBase


# =========================
# Learning Path
# =========================

class LearningPathBase(SchemaBase):
    title: str
    description: str | None = None
    category: str
    difficulty: str
    estimated_hours: int


class LearningPathCreate(LearningPathBase):
    pass


class LearningPathUpdate(SchemaBase):
    title: str | None = None
    description: str | None = None
    category: str | None = None
    difficulty: str | None = None
    estimated_hours: int | None = None
    completed: bool | None = None


class LearningPathResponse(BaseResponse):
    title: str
    description: str | None
    category: str
    difficulty: str
    estimated_hours: int
    completed: bool


# =========================
# Learning Topic
# =========================

class LearningTopicBase(SchemaBase):
    title: str
    description: str | None = None
    position: int
    estimated_minutes: int


class LearningTopicCreate(LearningTopicBase):
    path_id: UUID


class LearningTopicUpdate(SchemaBase):
    title: str | None = None
    description: str | None = None
    position: int | None = None
    estimated_minutes: int | None = None
    completed: bool | None = None


class LearningTopicResponse(BaseResponse):
    path_id: UUID
    title: str
    description: str | None
    position: int
    estimated_minutes: int
    completed: bool


# =========================
# Learning Session
# =========================

class LearningSessionBase(SchemaBase):
    duration_minutes: int
    notes: str | None = None


class LearningSessionCreate(LearningSessionBase):
    topic_id: UUID


class LearningSessionUpdate(SchemaBase):
    duration_minutes: int | None = None
    notes: str | None = None
    completed: bool | None = None


class LearningSessionResponse(BaseResponse):
    topic_id: UUID
    duration_minutes: int
    notes: str | None
    completed: bool
    started_at: datetime
    completed_at: datetime | None