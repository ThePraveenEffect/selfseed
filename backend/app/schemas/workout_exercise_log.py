from uuid import UUID

from app.schemas.common import BaseResponse, SchemaBase


class WorkoutExerciseLogBase(SchemaBase):
    completed_sets: int = 0

    completed_reps: int | None = None

    weight: float | None = None

    duration_seconds: int | None = None

    calories_burned: int | None = None

    form_score: float | None = None

    ai_feedback: str | None = None


class WorkoutExerciseLogCreate(WorkoutExerciseLogBase):
    session_id: UUID
    workout_exercise_id: UUID
    exercise_id: UUID


class WorkoutExerciseLogUpdate(SchemaBase):
    completed_sets: int | None = None
    completed_reps: int | None = None
    weight: float | None = None
    duration_seconds: int | None = None
    calories_burned: int | None = None
    form_score: float | None = None
    ai_feedback: str | None = None


class WorkoutExerciseLogResponse(BaseResponse):
    session_id: UUID
    workout_exercise_id: UUID
    exercise_id: UUID

    completed_sets: int
    completed_reps: int | None
    weight: float | None
    duration_seconds: int | None
    calories_burned: int | None
    form_score: float | None
    ai_feedback: str | None