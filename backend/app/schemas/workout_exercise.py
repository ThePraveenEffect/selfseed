from uuid import UUID

from app.schemas.common import BaseResponse, SchemaBase


class WorkoutExerciseBase(SchemaBase):
    sets: int

    reps: int | None = None

    duration_seconds: int | None = None

    rest_seconds: int = 60

    order_index: int


class WorkoutExerciseCreate(WorkoutExerciseBase):
    workout_id: UUID
    exercise_id: UUID


class WorkoutExerciseUpdate(SchemaBase):
    sets: int | None = None
    reps: int | None = None
    duration_seconds: int | None = None
    rest_seconds: int | None = None
    order_index: int | None = None


class WorkoutExerciseResponse(BaseResponse):
    workout_id: UUID
    exercise_id: UUID

    sets: int
    reps: int | None
    duration_seconds: int | None
    rest_seconds: int
    order_index: int