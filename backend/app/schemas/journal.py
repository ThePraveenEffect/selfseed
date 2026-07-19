from uuid import UUID

from pydantic import Field

from app.models.enums import (
    JournalMood,
)

from app.schemas.common import (
    BaseResponse,
    SchemaBase,
)


class JournalBase(SchemaBase):
    title: str = Field(..., max_length=200)

    content: str

    mood: JournalMood

    gratitude: str | None = None

    lessons: str | None = None

    ai_summary: str | None = None

    ai_reflection: str | None = None

    is_private: bool = True


class JournalCreate(JournalBase):
    pass


class JournalUpdate(SchemaBase):
    title: str | None = None

    content: str | None = None

    mood: JournalMood | None = None

    gratitude: str | None = None

    lessons: str | None = None

    ai_summary: str | None = None

    ai_reflection: str | None = None

    is_private: bool | None = None


class JournalResponse(BaseResponse):
    user_id: UUID

    title: str

    content: str

    mood: JournalMood

    gratitude: str | None

    lessons: str | None

    ai_summary: str | None

    ai_reflection: str | None

    is_private: bool