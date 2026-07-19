from pydantic import BaseModel


class AIHabit(BaseModel):
    title: str
    description: str | None = None


class AIStep(BaseModel):
    title: str
    description: str
    estimated_days: int
    tasks: list[str]


class AIPlan(BaseModel):
    roadmap_title: str
    summary: str
    estimated_duration_days: int

    steps: list[AIStep]

    habits: list[AIHabit]