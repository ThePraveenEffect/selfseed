📘 LLD-02 — Database Design

Project: SelfSeed

Version 1.0

1. Database Overview

Database

PostgreSQL 17

ORM

SQLAlchemy 2.0

Migration

Alembic

Primary Key

UUID

Naming Convention

snake_case

Timezone

UTC

Soft Delete

No (Hackathon)
2. Domain Breakdown

Instead of random tables

Identity
│
├── users
├── user_preferences
└── user_devices

Planning
│
├── goals
├── milestones
├── daily_plans
└── daily_tasks

Growth
│
├── habits
├── habit_logs
├── journals
└── mood_logs

Health
│
├── workouts
├── workout_exercises
├── exercise_logs
├── water_logs
├── sleep_logs
└── weight_logs

AI
│
├── ai_conversations
├── ai_messages
├── ai_memories
└── ai_feedback

Analytics
│
├── life_scores
├── achievements
├── user_achievements
└── statistics_cache

System
│
└── notifications
3. Entity Relationship
User
│
├── Goals
│     ├── Milestones
│     └── Daily Plans
│            └── Daily Tasks
│
├── Habits
│      └── Habit Logs
│
├── Journals
│
├── Mood Logs
│
├── Workouts
│      └── Workout Exercises
│
├── AI Conversations
│      └── AI Messages
│
├── Life Scores
│
├── Notifications
│
└── Achievements
4. Identity Domain
Users
id UUID PK

firebase_uid

email

full_name

avatar_url

age

gender

height_cm

weight_kg

fitness_level

timezone

xp

level

created_at

updated_at

Indexes

firebase_uid

email
User Preferences
id

user_id

theme

language

notifications_enabled

preferred_workout

preferred_learning_time

daily_goal_minutes
5. Planning Domain
Goals
id

user_id

title

description

category

status

priority

target_date

progress

seed_stage

created_at

updated_at

Enums

BODY

MIND

CAREER

LIFE

Status

ACTIVE

COMPLETED

PAUSED

ARCHIVED
Milestones
id

goal_id

title

description

order_index

completed

completed_at
Daily Plans

One plan per day.

id

user_id

date

life_score_target

status

generated_by_ai

created_at
Daily Tasks
id

daily_plan_id

goal_id

category

title

description

estimated_minutes

priority

completed

completed_at
6. Growth Domain
Habits
id

user_id

title

category

frequency

color

icon

streak

created_at
Habit Logs
id

habit_id

date

completed

completed_at
Journal Entries
id

user_id

title

content

mood

ai_summary

ai_feedback

created_at
Mood Logs
id

user_id

mood

stress

energy

created_at
7. Health Domain
Exercises

Master table

id

name

body_part

equipment

difficulty

instructions
Workouts
id

user_id

title

goal

duration_minutes

calories

started_at

completed_at
Workout Exercises
id

workout_id

exercise_id

order_index

sets

reps

weight

rest_seconds
Water Logs
id

user_id

amount_ml

logged_at
Sleep Logs
id

user_id

sleep_hours

quality

date
Weight Logs
id

user_id

weight

date
8. AI Domain
AI Conversations
id

user_id

conversation_type

created_at

Types

Coach

Workout

Journal

Career

Planner

FutureYou
AI Messages
id

conversation_id

role

content

token_count

created_at

Role

USER

ASSISTANT

SYSTEM
AI Memories

Very important.

Instead of storing prompts,

Store user state.

id

user_id

memory_key

memory_value

importance

last_used

Examples

favorite_workout

career_goal

preferred_study_time

sleep_pattern
AI Feedback

Stores AI-generated summaries.

id

user_id

type

summary

created_at
9. Analytics Domain
Life Scores
id

user_id

date

overall_score

health_score

mind_score

career_score

life_score

summary
Achievements
id

title

description

icon

xp_reward
User Achievements
id

user_id

achievement_id

earned_at
Statistics Cache
id

user_id

week

month

payload_json

updated_at

Caches expensive analytics.

10. System Domain
Notifications
id

user_id

title

body

read

type

created_at
11. Relationships
User

1 → N Goals

1 → N Habits

1 → N Journals

1 → N Workouts

1 → N Conversations

1 → N Life Scores

1 → N Notifications
Goal

1 → N Milestones

1 → N Daily Tasks
Workout

N → N Exercises

through

WorkoutExercise
12. Database Indexes
users.email

users.firebase_uid

goals.user_id

daily_plans.user_id

daily_tasks.daily_plan_id

habits.user_id

workouts.user_id

journal_entries.user_id

life_scores.user_id

notifications.user_id
13. Migration Strategy
001_users

002_preferences

003_goals

004_daily_plan

005_habits

006_workouts

007_journals

008_ai

009_analytics

010_notifications

Never edit old migrations.

Always create new ones.

14. Future Tables

Not for MVP

meal_logs

community_posts

friends

leaderboards

shared_goals

calendar_events

voice_sessions

wearable_sync

health_connect
15. Database Design Principles

Every table must:

Use UUID primary keys
Include timestamps where appropriate
Enforce foreign keys
Use enums over free-form status strings
Avoid duplicated data
Keep AI state separate from business data
Model one responsibility per table
🛑 One Important Change I Recommend

After designing many AI-backed products, I would not store raw AI conversations as the primary source of truth.

Instead:

❌ Don't make this your main data
Chat History

↓

AI remembers everything
✅ Make structured user state your source of truth
Goals

↓

Daily Plan

↓

Habits

↓

Workout

↓

Journal

↓

Life Score

↓

AI Context Builder

↓

OpenAI

The chat history becomes secondary, used for conversational continuity, while the AI context is rebuilt from structured data every time.

That architecture has three major advantages:

Better personalization because the AI sees the latest user state.
Lower token costs because you don't resend long chat histories.
Reliable analytics because business data lives in normalized tables rather than buried inside conversations.