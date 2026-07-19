# app/models/journal.py

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
from app.models.enums import GoalCategory


class JournalEntry(BaseModel):
    __tablename__ = "journal_entries"

    user_id = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
    )

    title: Mapped[str] = mapped_column(String(200))

    content: Mapped[str] = mapped_column(Text)

    category: Mapped[GoalCategory | None]

    gratitude: Mapped[str | None] = mapped_column(Text)

    reflection: Mapped[str | None] = mapped_column(Text)

    ai_summary: Mapped[str | None] = mapped_column(Text)

    ai_feedback: Mapped[str | None] = mapped_column(Text)

    sentiment_score: Mapped[float | None]

    user = relationship(
        "User",
        back_populates="journal_entries",
    )