import uuid

from sqlalchemy import (
    Boolean,
    Enum,
    ForeignKey,
    Integer,
    String,
    Text,
)
from datetime import datetime

from sqlalchemy.dialects.postgresql import JSONB

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.models.base import BaseModel
from app.models.enums import (
    ConversationType,
    MessageRole,
    AIPlanStatus,
    AIPlanType,
)




class AIConversation(BaseModel):
    __tablename__ = "ai_conversations"

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(200),
        default="New Conversation",
    )

    type: Mapped[ConversationType] = mapped_column(
        Enum(ConversationType),
        default=ConversationType.GENERAL,
    )

    summary: Mapped[str | None] = mapped_column(
        Text,
    )

    memory_context: Mapped[dict | None] = mapped_column(
        JSONB,
    )

    pinned: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    archived: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    last_message_at: Mapped[datetime | None]

    user = relationship(
        "User",
        back_populates="ai_conversations",
    )

    messages = relationship(
        "AIMessage",
        back_populates="conversation",
        cascade="all, delete-orphan",
        order_by="AIMessage.created_at",
    )


class AIMessage(BaseModel):
    __tablename__ = "ai_messages"

    conversation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "ai_conversations.id",
            ondelete="CASCADE",
        ),
        index=True,
    )

    role: Mapped[MessageRole] = mapped_column(
        Enum(MessageRole),
    )

    content: Mapped[str] = mapped_column(
        Text,
    )

    model: Mapped[str] = mapped_column(
        String(100),
    )

    temperature: Mapped[float | None]

    prompt_tokens: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    completion_tokens: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    total_tokens: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    response_time_ms: Mapped[int | None]

    response_metadata: Mapped[dict | None] = mapped_column(
        JSONB,
    )

    conversation = relationship(
        "AIConversation",
        back_populates="messages",
    )

class AIPlan(BaseModel):
    __tablename__ = "ai_plans"

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
    )

    goal_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey(
            "goals.id",
            ondelete="SET NULL",
        )
    )

    conversation_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey(
            "ai_conversations.id",
            ondelete="SET NULL",
        )
    )

    type: Mapped[AIPlanType] = mapped_column(
        Enum(AIPlanType),
    )

    status: Mapped[AIPlanStatus] = mapped_column(
        Enum(AIPlanStatus),
        default=AIPlanStatus.GENERATING,
    )

    version: Mapped[int] = mapped_column(
        default=1,
    )

    title: Mapped[str] = mapped_column(
        String(200),
    )

    summary: Mapped[str | None] = mapped_column(
        Text,
    )

    payload: Mapped[dict] = mapped_column(
        JSONB,
    )

    accepted: Mapped[bool] = mapped_column(
        default=False,
    )

    feedback: Mapped[str | None] = mapped_column(
        Text,
    )

    user = relationship(
        "User",
        back_populates="ai_plans",
    )

    conversation = relationship(
        "AIConversation",
    )

    goal = relationship(
        "Goal",
    )

