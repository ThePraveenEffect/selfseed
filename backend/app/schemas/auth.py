from __future__ import annotations

from app.schemas.common import SchemaBase
from app.schemas.user import UserResponse


class DemoLoginRequest(SchemaBase):
    name: str


class DemoLoginResponse(SchemaBase):
    user: UserResponse