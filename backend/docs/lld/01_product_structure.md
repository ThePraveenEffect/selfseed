📘 LLD-01 — Project Structure & Engineering Standards

Project: SelfSeed

Version: 1.0

1. Objective

This document defines the engineering standards, repository layout, coding conventions, dependency management, configuration strategy, and development workflow for the SelfSeed project.

The objective is to ensure:

Clean codebase
Easy onboarding
Clear ownership
Consistent naming
High maintainability
Fast feature development
2. Architecture Style

We will use a Modular Monolith architecture.

Why?

For a hackathon, microservices introduce unnecessary deployment and communication overhead.

A modular monolith gives us:

Faster development
Easier debugging
Shared database
Clean separation of domains
Future scalability

Every feature is isolated into its own module but runs within one FastAPI application.

3. Repository Layout
selfseed/
│
├── backend/
│
├── android/
│
├── docs/
│
├── prompts/
│
├── diagrams/
│
├── scripts/
│
├── assets/
│
├── .github/
│
├── docker/
│
├── .env.example
│
├── docker-compose.yml
│
├── README.md
│
└── LICENSE
4. Backend Folder Structure
backend/
│
├── app/
│   │
│   ├── api/
│   │    ├── routes/
│   │    ├── dependencies.py
│   │    └── router.py
│   │
│   ├── core/
│   │    ├── config.py
│   │    ├── security.py
│   │    ├── logging.py
│   │    └── constants.py
│   │
│   ├── database/
│   │    ├── base.py
│   │    ├── session.py
│   │    └── migrations/
│   │
│   ├── models/
│   │
│   ├── schemas/
│   │
│   ├── repositories/
│   │
│   ├── services/
│   │
│   ├── ai/
│   │
│   ├── utils/
│   │
│   ├── middleware/
│   │
│   ├── exceptions/
│   │
│   ├── workers/
│   │
│   └── main.py
│
├── tests/
│
└── requirements.txt
5. Android Folder Structure
android/
│
├── app/
│
├── core/
│    ├── theme/
│    ├── navigation/
│    ├── components/
│    ├── utils/
│    └── extensions/
│
├── data/
│    ├── api/
│    ├── repository/
│    ├── datasource/
│    ├── models/
│    └── mapper/
│
├── domain/
│    ├── model/
│    ├── repository/
│    └── usecase/
│
├── features/
│
│    ├── home/
│    ├── goals/
│    ├── ai/
│    ├── workout/
│    ├── habits/
│    ├── analytics/
│    ├── journal/
│    └── profile/
│
└── MainActivity.kt
6. Backend Layer Responsibilities
API Layer

Responsibilities

HTTP endpoints
Request validation
Authentication
Response formatting

Never:

Business logic
SQL queries
AI calls
Service Layer

Responsibilities

Business rules
Workflow
Validation
AI orchestration

Never:

HTTP concerns
Raw SQL
Repository Layer

Responsibilities

Database access
CRUD operations
Query optimization

Never:

Business logic
AI Layer

Responsibilities

Prompt management
Context building
OpenAI communication
Output validation

Never:

Database writes
HTTP routing
7. Feature Organization

Each feature owns its models, services, and endpoints conceptually, even if files live in shared folders.

Example:

Goal Feature

Goal Model

Goal Repository

Goal Service

Goal Routes

Goal Schemas

Goal Prompt

No feature should directly manipulate another feature's internals.

Communication happens through service interfaces.

8. Naming Conventions
Python Files
goal_service.py

goal_repository.py

goal_schema.py

goal_model.py

Never:

GoalService.py

GoalRepo.py

service_goal.py
Classes
GoalService

GoalRepository

WorkoutService

LifeScoreCalculator
Variables
goal_id

user_profile

daily_plan

current_workout
Constants
MAX_DAILY_TASKS

DEFAULT_WORKOUT_DURATION

AI_TIMEOUT
9. Environment Variables

No secrets in code.

DATABASE_URL

OPENAI_API_KEY

JWT_SECRET

ENVIRONMENT

LOG_LEVEL

Access only through a central configuration module.

10. Configuration Management

Create a single configuration source.

core/config.py

All services must read configuration from here.

No direct os.getenv() calls outside the config layer.

11. Error Handling

Custom exceptions:

NotFoundException

ValidationException

AuthenticationException

AIServiceException

DatabaseException

Every API returns a consistent error structure.

{
  "success": false,
  "error": {
    "code": "GOAL_NOT_FOUND",
    "message": "Goal does not exist."
  }
}
12. Logging

Every request gets a Request ID.

Log:

API calls
AI latency
Database errors
Authentication failures

Never log:

Passwords
API keys
Sensitive journal content
13. Dependency Injection

Use FastAPI dependencies for:

Database sessions
Current user
AI services
Configuration

Avoid global mutable state.

14. Coding Standards

General principles:

Small, focused functions
Single Responsibility Principle
Clear naming
Early returns
Type hints everywhere
Docstrings for public functions

Limit business methods to roughly 30–50 lines where practical. Break larger workflows into smaller private methods.

15. Git Workflow

Branch naming:

feature/goal-planner

feature/ai-coach

bugfix/home-dashboard

hotfix/login

Commit message style:

feat: add goal creation endpoint

fix: correct streak calculation

refactor: simplify ai context builder

docs: update PRD
16. API Design Standards
RESTful endpoints
JSON only
Consistent naming
Pagination for lists
ISO-8601 timestamps
UUIDs for public IDs

Example:

GET    /goals
POST   /goals
GET    /goals/{goal_id}
PATCH  /goals/{goal_id}
DELETE /goals/{goal_id}
17. Database Standards
UUID primary keys
created_at and updated_at on all entities
Soft deletes only if needed (not for MVP)
Foreign keys for relationships
Enums instead of free-form status strings
Migrations through Alembic only
18. AI Development Standards

Every AI feature must include:

Dedicated system prompt
Context builder
Structured output schema
Response validator
Retry strategy
Token budget

Never call the OpenAI API directly from business services. All requests go through the AI Orchestrator.

19. Testing Strategy

Priority order:

Service layer
API endpoints
Repository layer
AI response validation

For the hackathon, focus on smoke tests for critical flows:

Login
Goal creation
AI roadmap generation
Daily plan retrieval
20. Definition of Done

A feature is complete only when:

Business logic implemented
API documented
Database migration added
Android integration complete
AI prompt finalized (if applicable)
Error handling implemented
Basic testing completed
21. Code Review Checklist

Before merging:

No hardcoded secrets
No duplicated logic
Uses correct layer
Type hints added
Naming follows conventions
Error handling included
Logs added where appropriate
Documentation updated if architecture changed
22. Engineering Principles

Every engineer working on SelfSeed should follow these rules:

Keep business logic out of routes.
Never let the mobile app call OpenAI directly.
Repositories only access the database.
Services own workflows and rules.
AI interactions go through a single orchestrator.
Prefer composition over duplication.
Build for readability first, optimization second.
Keep features loosely coupled.
Treat AI output as untrusted until validated.
Every new feature should fit naturally into the existing architecture.