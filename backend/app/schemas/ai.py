from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from app.schemas.common import BaseResponse, SchemaBase


# =========================
# Conversation
# =========================

class AIConversationResponse(BaseResponse):
    user_id: UUID
    title: str
    summary: str | None = None


# =========================
# Message
# =========================

class AIMessageCreate(SchemaBase):
    role: str
    content: str


class AIMessageResponse(BaseResponse):
    conversation_id: UUID
    role: str
    content: str
    created_at: datetime


# =========================
# Plan
# =========================

class AIPlanCreate(SchemaBase):
    title: str
    plan_type: str
    content: dict


class AIPlanResponse(BaseResponse):
    user_id: UUID
    title: str
    plan_type: str
    content: dict
    active: bool

class RoadmapItem(BaseModel):
    title: str
    description: str
    week: int


class GoalPlanResponse(BaseModel):
    summary: str
    estimated_days: int
    roadmap: list[RoadmapItem]
    habits: list[str]