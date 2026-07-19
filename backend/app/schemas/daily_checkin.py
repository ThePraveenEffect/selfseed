from __future__ import annotations

from datetime import date

from app.schemas.common import BaseResponse, SchemaBase


class DailyCheckinBase(SchemaBase):
    mood: int
    energy: int
    stress: int
    sleep_hours: float
    notes: str | None = None


class DailyCheckinCreate(DailyCheckinBase):
    pass


class DailyCheckinUpdate(SchemaBase):
    mood: int | None = None
    energy: int | None = None
    stress: int | None = None
    sleep_hours: float | None = None
    notes: str | None = None


class DailyCheckinResponse(BaseResponse):
    checkin_date: date
    mood: int
    energy: int
    stress: int
    sleep_hours: float
    notes: str | None = None