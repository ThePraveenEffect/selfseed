# 📘 LLD-06 — API Design & Contract

**Project:** SelfSeed

**Version:** 1.0

---

# 1. Objective

This document defines the API contract between the React Native application and the FastAPI 

It specifies:

* REST endpoint design
* Authentication
* Request & response models
* Validation
* Error handling
* Versioning
* AI workflow integration
* Caching strategy

The API is the single communication layer between the mobile application and backend services.

---

# 2. API Design Principles

Every endpoint must follow these principles:

* RESTful resource naming
* JSON-only communication
* Stateless requests
* Consistent response envelope
* Idempotent operations where appropriate
* Structured validation using Pydantic
* OpenAPI as the source of truth

Base URL:

```text
/api/v1
```

---

# 3. Authentication

Authentication is based on Firebase Authentication.

Flow:

```text
User Login
      ↓
Firebase ID Token
      ↓
Authorization: Bearer <token>
      ↓
FastAPI verifies token
      ↓
Authenticated User injected
```

All protected endpoints require:

```http
Authorization: Bearer <JWT_OR_FIREBASE_TOKEN>
```

---

# 4. Standard Response Format

## Success

```json
{
  "success": true,
  "data": {},
  "meta": {}
}
```

## Error

```json
{
  "success": false,
  "error": {
    "code": "GOAL_NOT_FOUND",
    "message": "Goal not found."
  }
}
```

Every endpoint returns one of these envelopes.

---

# 5. API Versioning

Current version:

```text
/api/v1
```

Future breaking changes:

```text
/api/v2
```

No breaking changes within a major version.

---

# 6. Endpoint Groups

```text
Authentication

Users

Home

Goals

Habits

Workouts

Journal

AI

Analytics

Notifications

Profile
```

---

# 7. Authentication APIs

## POST /auth/login

Purpose:

Exchange Firebase token and create/update the user.

Request:

```json
{
  "firebase_token": "..."
}
```

Response:

```json
{
  "user": {},
  "access_token": "..."
}
```

Database:

* users
* user_preferences

---

## GET /auth/me

Returns:

* User profile
* Preferences
* XP
* Level

Cache:

SQLite (24 hours)

---

# 8. Home APIs

## GET /home

Purpose:

Return everything needed for the Home screen in a single request.

Returns:

* Greeting
* Today's Plan
* Active Goal
* Habit Progress
* Workout Progress
* Life Score
* Notifications
* Seed Growth

Tables:

* users
* goals
* daily_plans
* habits
* workouts
* notifications

Cache:

SQLite + TanStack Query

Refresh:

App launch

Pull-to-refresh

---

# 9. Goal APIs

## POST /goals

Purpose:

Create a new goal.

Request:

```json
{
  "title": "Become Android Developer",
  "category": "CAREER",
  "target_date": "2027-06-01"
}
```

Workflow:

1. Save Goal
2. Trigger AI Goal Planner
3. Generate milestones
4. Generate roadmap
5. Create initial daily plan

Response:

```json
{
  "goal": {},
  "roadmap": [],
  "milestones": []
}
```

AI Workflow:

Goal Planner

---

## GET /goals

Returns all active goals.

Cache:

10 minutes

---

## GET /goals/{goal_id}

Returns:

* Goal
* Milestones
* Progress
* Analytics

---

## PATCH /goals/{goal_id}

Update goal metadata.

---

## DELETE /goals/{goal_id}

Archive goal.

---

# 10. Habit APIs

## GET /habits

Returns all habits.

---

## POST /habits

Create habit.

---

## POST /habits/{habit_id}/check

Mark completed.

Updates:

* Habit streak
* XP
* Life Score

---

# 11. Workout APIs

## GET /workouts/recommendation

Purpose:

Generate today's AI workout.

Workflow:

Load:

* User profile
* Workout history
* Equipment
* Goal

Trigger:

Workout AI

Response:

```json
{
  "title": "...",
  "duration": 45,
  "exercises": []
}
```

---

## POST /workouts/start

Starts workout session.

---

## POST /workouts/{id}/complete

Stores:

Calories

Duration

Completed exercises

XP earned

---

# 12. Journal APIs

## POST /journal

Creates journal.

Workflow:

Save journal

↓

AI Reflection

↓

Summary

↓

Mood Analysis

Returns:

Reflection

Summary

Suggested action

---

## GET /journal

Returns journal history.

---

# 13. AI APIs

## POST /ai/chat

General AI assistant.

Body:

```json
{
  "message": "...",
  "conversation_id": "..."
}
```

Workflow:

Context Builder

↓

Prompt Manager

↓

OpenAI

↓

Validator

↓

Response

---

## POST /ai/future-you

Generates motivational message.

Uses:

Goals

Habits

Journal

Analytics

---

## POST /ai/weekly-review

Returns:

Achievements

Missed habits

Recommendations

Weekly score

---

# 14. Analytics APIs

## GET /analytics/dashboard

Returns:

Life Score

Charts

XP

Achievements

Streaks

Productivity

Workout Statistics

---

## GET /analytics/life-score

Returns

Historical Life Score

Trend

Recommendations

---

# 15. Notification APIs

## GET /notifications

Returns all notifications.

---

## PATCH /notifications/{id}

Mark read.

---

# 16. Profile APIs

## GET /profile

Returns:

Profile

Preferences

Goals

Statistics

Achievements

---

## PATCH /profile

Update profile.

---

# 17. Validation Rules

Examples:

Goal title

* Required
* Maximum 100 characters

Habit frequency

* Daily
* Weekly
* Monthly

Workout duration

* 5–180 minutes

Journal

* Maximum 5000 characters

All validation is enforced using Pydantic.

---

# 18. Error Codes

Common codes:

```text
AUTHENTICATION_FAILED

INVALID_REQUEST

RESOURCE_NOT_FOUND

GOAL_ALREADY_EXISTS

HABIT_ALREADY_COMPLETED

AI_VALIDATION_FAILED

RATE_LIMIT_EXCEEDED

INTERNAL_SERVER_ERROR
```

---

# 19. Caching Strategy

| Endpoint       | Cache             |
| -------------- | ----------------- |
| /home          | SQLite + TanStack |
| /goals         | TanStack          |
| /profile       | SQLite            |
| /analytics     | TanStack          |
| /notifications | Memory            |

Mutations invalidate relevant queries automatically.

---

# 20. OpenAPI

FastAPI automatically generates:

* Swagger UI
* ReDoc
* OpenAPI JSON

These definitions become the source for generating TypeScript types used by the React Native application.

---

# 21. API Lifecycle Example

**Create Goal**

```text
React Native
      ↓
POST /goals
      ↓
FastAPI Router
      ↓
Goal Service
      ↓
Goal Repository
      ↓
Save Goal
      ↓
AI Orchestrator
      ↓
Generate Roadmap
      ↓
Persist Milestones
      ↓
Return Response
      ↓
TanStack Query Cache
      ↓
SQLite Sync
      ↓
UI Refresh
```

---

# 22. Observability

Every request should capture:

* Request ID
* User ID
* Endpoint
* Response time
* Status code
* AI latency (if applicable)

This data supports debugging and performance monitoring.

---

# 23. Summary

The API contract is designed to be predictable, type-safe, and AI-aware. FastAPI and Pydantic provide the canonical API definition through OpenAPI, while React Native consumes generated types and TanStack Query manages caching and synchronization. This approach minimizes integration errors and enables frontend and backend development to proceed independently without ambiguity.



📌 One improvement I recommend before implementation

For a project this AI-heavy, I would avoid exposing dozens of tiny endpoints where possible.

For example:

Instead of the Home screen making six separate requests (/goals, /habits, /life-score, /notifications, etc.), expose a single aggregated endpoint like:
GET /home/dashboard

Similarly:

GET /analytics/dashboard
GET /growth/overview
GET /profile/overview

These endpoints are BFF (Backend-for-Frontend) style endpoints. They return exactly the data each screen needs in one request, reducing network latency, simplifying the React Native code, and making the UI feel much faster—especially during a live hackathon demo.