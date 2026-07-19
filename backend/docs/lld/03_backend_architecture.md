📘 LLD-03 — Backend Architecture

Project: SelfSeed
Version: 1.0

1. Objective

This document defines the internal architecture of the FastAPI backend, including project organization, request lifecycle, dependency injection, service interactions, AI orchestration, and coding responsibilities.

The goals are:

Clear separation of concerns
Testability
Maintainability
AI-first architecture
Rapid feature development
2. Architecture Pattern

The backend follows Clean Architecture with a Modular Monolith implementation.

                Client (Android)
                      │
                 FastAPI Router
                      │
               Request Validation
                      │
                 Service Layer
                      │
      ┌───────────────┼────────────────┐
      │               │                │
 Repository      AI Orchestrator   External Services
      │               │                │
 PostgreSQL      OpenAI API      Firebase/Auth

Layer responsibilities:

Routers → HTTP only
Services → Business logic
Repositories → Database access
AI → Prompt creation and model interaction
Core → Configuration, security, logging
3. Backend Folder Structure
backend/
│
├── app/
│   ├── api/
│   │   ├── router.py
│   │   ├── dependencies.py
│   │   └── routes/
│   │       ├── auth.py
│   │       ├── goals.py
│   │       ├── home.py
│   │       ├── habits.py
│   │       ├── workouts.py
│   │       ├── journal.py
│   │       ├── analytics.py
│   │       ├── ai.py
│   │       └── profile.py
│   │
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── schemas/
│   ├── repositories/
│   ├── services/
│   ├── ai/
│   ├── middleware/
│   ├── exceptions/
│   ├── workers/
│   └── main.py
│
└── tests/
4. Request Lifecycle

Every request follows the same pipeline.

Android Request
        │
        ▼
FastAPI Router
        │
        ▼
Authentication
        │
        ▼
Input Validation
        │
        ▼
Service Layer
        │
        ├──────────────┐
        ▼              ▼
Repository      AI Orchestrator
        │              │
        ▼              ▼
 PostgreSQL      OpenAI Responses API
        │              │
        └──────┬───────┘
               ▼
        Response Mapping
               ▼
          JSON Response
5. Router Layer

Responsibilities:

Define endpoints
Validate request bodies
Inject authenticated user
Call services
Return standardized responses

Routers must never:

Write SQL
Build AI prompts
Contain business rules

Example flow:

POST /goals
       │
GoalRouter
       │
GoalService.create_goal()
       │
Return GoalResponse
6. Service Layer

The service layer owns all business logic.

Example services:

GoalService

HabitService

WorkoutService

JournalService

AnalyticsService

HomeService

AIService

Each service:

Validates business rules
Coordinates repositories
Calls AI when needed
Returns domain objects

Services should not know about HTTP.

7. Repository Layer

Repositories isolate database access.

Example:

GoalRepository

HabitRepository

WorkoutRepository

JournalRepository

UserRepository

Responsibilities:

CRUD operations
Query optimization
Transactions
Pagination

Repositories should not:

Generate AI
Apply business rules
Format API responses
8. Dependency Injection

FastAPI dependencies provide shared resources.

Request
   │
   ├── Database Session
   ├── Current User
   ├── AI Orchestrator
   ├── Config
   └── Logger

Benefits:

Easier testing
Loose coupling
Centralized lifecycle management
9. AI Orchestrator

All AI interactions go through a single component.

Service
   │
   ▼
AI Orchestrator
   │
   ├── Context Builder
   ├── Prompt Manager
   ├── OpenAI Client
   ├── Response Validator
   └── Output Mapper

No service should call the OpenAI SDK directly.

10. Context Builder

Before every AI request:

Collect:

Active goals
Today's plan
Habit streaks
Workout history
Journal summary
Life Score
User preferences

Produce:

{
  "user": {},
  "goals": [],
  "today": {},
  "analytics": {}
}

This structured context becomes the basis for AI prompts.

11. Prompt Management

Prompts are stored separately from business logic.

prompts/
│
├── goal_planner.md
├── daily_planner.md
├── workout.md
├── journal.md
├── future_you.md
└── weekly_review.md

Advantages:

Easier iteration
Version control
Better prompt testing
12. Response Validation

Every AI response must match a predefined schema.

Example:

{
  "roadmap": [],
  "daily_tasks": [],
  "motivation": ""
}

If validation fails:

Retry once
Log error
Return graceful fallback

Never trust raw AI output.

13. Home Aggregation Service

Instead of many mobile requests:

Android calls:

GET /home

Backend aggregates:

User
Today's Plan
Habits
Workout Progress
Life Score
Seed Growth
Notifications

Returns one optimized payload.

This improves mobile performance and simplifies UI.

14. Authentication

Flow:

Android
   │
Firebase Login
   │
ID Token
   │
FastAPI Verification
   │
Find/Create User
   │
Attach Current User

Protected routes always receive the authenticated user through dependency injection.

15. Error Handling

All exceptions derive from a common base.

AppException
│
├── ValidationException
├── AuthenticationException
├── AuthorizationException
├── ResourceNotFoundException
├── AIServiceException
└── DatabaseException

Standard response:

{
  "success": false,
  "error": {
    "code": "RESOURCE_NOT_FOUND",
    "message": "Goal not found."
  }
}
16. Background Jobs

Certain tasks should not block API responses.

Examples:

Weekly AI review generation
Notification scheduling
Analytics recalculation
Cleanup jobs

For the MVP:

Use FastAPI background tasks.

Future:

Move to Celery or another job queue.

17. Logging Strategy

Log:

Request ID
Endpoint
Response time
AI latency
Database query failures

Do not log:

Secrets
API keys
Sensitive journal content
18. API Response Standard

Success:

{
  "success": true,
  "data": {}
}

Failure:

{
  "success": false,
  "error": {
    "code": "...",
    "message": "..."
  }
}

All endpoints follow the same envelope.

19. Internal Service Communication

Services communicate through interfaces, not direct database access.

Example:

AnalyticsService
      │
      ▼
GoalService
      │
      ▼
GoalRepository

Avoid service-to-service circular dependencies.

20. Scalability Considerations

Current architecture:

Modular monolith
Shared PostgreSQL database
Stateless API servers

Future-ready upgrades:

Redis caching
Event bus
Dedicated AI service
Separate analytics worker
Object storage for media

The public API should remain stable as internals evolve.

21. Coding Rules

Every new backend feature must include:

SQLAlchemy model (if needed)
Pydantic request/response schemas
Repository
Service
Router
Unit tests (where practical)
Documentation update
22. Example Feature Flow

AI Goal Planner

POST /goals
      │
GoalRouter
      │
GoalService
      │
Save Goal
      │
AI Orchestrator
      │
Generate Roadmap
      │
Save Milestones
      │
Generate Daily Plan
      │
Return Response

This illustrates the complete end-to-end workflow for a core feature.

23. Summary

The backend architecture emphasizes:

Clear layer boundaries
Centralized AI interactions
Reusable business services
Consistent API behavior
Modular domain organization
Scalability without sacrificing hackathon velocity

The result is a backend that is simple enough to build quickly yet structured enough to evolve into a production system.