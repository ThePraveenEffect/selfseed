
from enum import Enum


class GoalCategory(str, Enum):
    BODY = "body"
    MIND = "mind"
    CAREER = "career"
    LIFE = "life"





class GoalPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class RoadmapStatus(str, Enum):
    ACTIVE = "active"
    ARCHIVED = "archived"


class TaskStatus(str, Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    SKIPPED = "skipped"

class TaskPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class TaskDifficulty(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class HabitFrequency(str, Enum):
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"

class HabitCategory(str, Enum):
    HEALTH = "health"
    PRODUCTIVITY = "productivity"
    FITNESS = "fitness"

class JournalMood(str, Enum):
    AMAZING = "amazing"
    GOOD = "good"
    NORMAL = "normal"
    BAD = "bad"
    TERRIBLE = "terrible"


class AIMessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class NotificationType(str, Enum):
    INFO = "info"
    REMINDER = "reminder"
    ACHIEVEMENT = "achievement"
    SYSTEM = "system"


class SeedStage(str, Enum):
    SEED = "seed"
    SPROUT = "sprout"
    SAPLING = "sapling"
    TREE = "tree"
    FOREST = "forest"

class ConversationType(str, Enum):
    GENERAL = "general"
    GOAL = "goal"
    DAILY_PLANNER = "daily_planner"
    WORKOUT = "workout"
    JOURNAL = "journal"
    CAREER = "career"
    COACHING = "coaching"


class MessageRole(str, Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"


class AIPlanType(str, Enum):
    ROADMAP = "roadmap"
    DAILY_PLAN = "daily_plan"
    WORKOUT = "workout"
    LEARNING = "learning"
    WEEKLY_REVIEW = "weekly_review"
    MONTHLY_REVIEW = "monthly_review"
    JOURNAL_FEEDBACK = "journal_feedback"


class AIPlanStatus(str, Enum):
    GENERATING = "generating"
    READY = "ready"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    FAILED = "failed"

class GoalCategory(str, Enum):
    CAREER = "career"
    FITNESS = "fitness"
    LEARNING = "learning"
    HEALTH = "health"
    PRODUCTIVITY = "productivity"
    PERSONAL = "personal"
    FINANCE = "finance"


class GoalPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class GoalStatus(str, Enum):
    NOT_STARTED = "not_started"
    DRAFT = "draft"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class RoadmapStatus(str, Enum):
    NOT_STARTED = "not_started"
    DRAFT = "draft"
    ACTIVE = "active"
    COMPLETED = "completed"
    ARCHIVED = "archived"

class StepStatus(str, Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    SKIPPED = "skipped"

class WorkoutType(str, Enum):
    STRENGTH = "strength"
    CARDIO = "cardio"
    HIIT = "hiit"
    YOGA = "yoga"
    MOBILITY = "mobility"
    STRETCHING = "stretching"
    CUSTOM = "custom"

class WorkoutDifficulty(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"

class WorkoutStatus(str, Enum):
    ACTIVE = "active"
    ARCHIVED = "archived"

class WorkoutSessionStatus(str, Enum):
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    IN_PROGRESS = "in_progress"


class ExerciseDifficulty(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"

class ExerciseEquipment(str, Enum):
    BODYWEIGHT = "bodyweight"
    DUMBBELL = "dumbbell"
    BARBELL = "barbell"
    KETTLEBELL = "kettlebell"
    MACHINE = "machine"
    CABLE = "cable"
    RESISTANCE_BAND = "resistance_band"
    MEDICINE_BALL = "medicine_ball"
    OTHER = "other"

class MuscleGroup(str, Enum):
    CHEST = "chest"
    BACK = "back"
    SHOULDERS = "shoulders"
    BICEPS = "biceps"
    TRICEPS = "triceps"
    LEGS = "legs"
    GLUTES = "glutes"
    CORE = "core"
    FULL_BODY = "full_body"
    CARDIO = "cardio"


class XPSource(str, Enum):
    TASK = "task"
    HABIT = "habit"
    GOAL = "goal"
    WORKOUT = "workout"


class AchievementCategory(str, Enum):
    MILESTONE = "milestone"
    STREAK = "streak"
    CHALLENGE = "challenge"
    SPECIAL = "special"