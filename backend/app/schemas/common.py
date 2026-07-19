from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class SchemaBase(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        extra="ignore",
    )


class TimestampSchema(SchemaBase):
    created_at: datetime
    updated_at: datetime


class BaseResponse(TimestampSchema):
    id: UUID


class MessageResponse(SchemaBase):
    message: str


class SuccessResponse(MessageResponse):
    success: bool = True


class PaginationMeta(SchemaBase):
    page: int
    size: int
    total: int
    pages: int