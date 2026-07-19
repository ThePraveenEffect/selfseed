📘 High-Level Design (HLD)

Project: SelfSeed
Version: 1.0

1. Purpose

This document describes the overall architecture of the SelfSeed platform, including system components, communication flow, technology stack, deployment architecture, and integration with AI services.

It serves as the primary technical blueprint for backend, Android, and AI development.

2. Design Principles

The architecture follows these principles:

AI First
Modular Design
API First
Mobile First
Cloud Native
Scalable
Secure
Clean Architecture
Offline Friendly (Future)
Extensible
3. Overall Architecture
                        +----------------------+
                        |   Android App        |
                        | Jetpack Compose      |
                        +----------+-----------+
                                   |
                             HTTPS / REST
                                   |
                        +----------v-----------+
                        | FastAPI Backend      |
                        | API Gateway          |
                        +----------+-----------+
                                   |
        -------------------------------------------------------
        |          |            |            |                |
        |          |            |            |                |
   Goal Service Habit Service Workout Service AI Service Analytics
        |          |            |            |                |
        ------------------- Shared Database -------------------
                                   |
                           PostgreSQL (SQLAlchemy)
                                   |
                           OpenAI Responses API
4. Technology Stack
Mobile
Kotlin
Jetpack Compose
MVVM
Navigation Compose
Hilt
Retrofit
Kotlinx Serialization
Coil
Material 3
Backend
FastAPI
SQLAlchemy 2.0
Alembic
PostgreSQL
Pydantic
Uvicorn
AI
OpenAI Responses API
Structured Outputs
Prompt Templates
Context Builder
AI Orchestrator
Authentication
Firebase Authentication (or Supabase Auth)
JWT Verification
Deployment
Railway / Render
Supabase PostgreSQL
GitHub Actions (optional)
5. System Components
Android Client

Responsibilities:

User Interface
State Management
API Calls
Local Cache (future)
Notifications
API Gateway (FastAPI)

Responsibilities:

Authentication
Validation
Request Routing
Error Handling
Rate Limiting (future)
Business Services

The backend is divided into domain services.

Goal Service

Responsible for:

Goals
Milestones
Daily Plans
Workout Service

Responsible for:

Exercises
Workout Plans
Workout History
Habit Service

Responsible for:

Habit Creation
Habit Tracking
Streak Calculation
Journal Service

Responsible for:

Journal Entries
Mood Tracking
Reflection Storage
Analytics Service

Responsible for:

Life Score
Weekly Reports
Progress Charts
Achievements
AI Service

Responsible for:

Prompt Creation
Context Building
Calling OpenAI
Response Parsing
Structured Output Validation
6. AI Architecture

The AI layer is intentionally separated from business logic.

User Request
      |
      v
AI Orchestrator
      |
      +-----------------------------+
      |                             |
Context Builder                Prompt Manager
      |                             |
      +-------------+---------------+
                    |
            OpenAI Responses API
                    |
           Structured JSON Response
                    |
           Business Logic Validation
                    |
                API Response
Responsibilities

AI Orchestrator

Routes requests to the correct AI workflow.

Context Builder

Collects user goals, habits, history, and today's plan.

Prompt Manager

Loads system prompts.

Validator

Ensures AI output matches expected schema.
7. Authentication Flow
Android Login
       |
Firebase Auth
       |
ID Token
       |
FastAPI Verification
       |
User Record
       |
JWT Session (optional)

Only authenticated users can access protected APIs.

8. Request Flow Example
Create Goal
Android
   |
POST /goals
   |
FastAPI
   |
Goal Service
   |
PostgreSQL
   |
AI Orchestrator
   |
OpenAI
   |
Roadmap Generated
   |
Stored in Database
   |
Response to Android
Daily Dashboard
Android
      |
GET /home
      |
Backend
      |
Fetch
Goals
Habits
Workout
Life Score
Today's Plan
      |
Merge Data
      |
Return Single JSON

The Home screen should use a single aggregated endpoint to reduce network calls.

9. Database Architecture

The database is organized by domains.

Users
│
├── Goals
│      ├── Milestones
│      └── DailyPlans
│
├── Habits
│      └── HabitLogs
│
├── Workouts
│      └── WorkoutExercises
│
├── JournalEntries
│
├── MoodEntries
│
├── LifeScores
│
├── FocusSessions
│
├── Notifications
│
└── AIConversations
10. Module Interaction
Goal Service
      |
      |----> AI Service

Workout Service
      |
      |----> AI Service

Journal Service
      |
      |----> AI Service

Analytics Service
      |
      |----> AI Service

Every module can request AI capabilities through the AI Service rather than calling the OpenAI API directly.

11. Security
HTTPS only
JWT validation
Input validation with Pydantic
SQL injection prevention through SQLAlchemy ORM
Secrets stored in environment variables
API key isolation on the backend
Client never accesses OpenAI directly
12. Scalability Strategy

The architecture supports future growth through:

Independent service modules
Stateless API servers
PostgreSQL as the source of truth
Optional Redis caching
Background jobs for reports and notifications
AI prompt versioning

While the hackathon uses a modular monolith, the design allows future extraction into microservices if needed.

13. Deployment Architecture
Android App
      |
Internet
      |
Railway / Render
      |
FastAPI
      |
Supabase PostgreSQL
      |
OpenAI API
14. Logging & Monitoring
Structured logging
Request IDs
Error tracking (future: Sentry)
API latency monitoring
AI response time monitoring
15. Design Decisions
Decision	Rationale
FastAPI	Rapid development and strong AI ecosystem
PostgreSQL	Reliable relational storage
SQLAlchemy	Mature ORM with migrations
Jetpack Compose	Modern Android UI
Modular Monolith	Faster for hackathon, scalable later
AI Orchestrator	Centralizes AI logic and prompt management
Aggregated Home API	Reduces mobile network requests
16. Future Architecture Extensions

Potential enhancements after the MVP:

Health Connect integration
Calendar synchronization
Push notification scheduler
Wearable device support
RAG-based long-term memory
Multi-agent AI workflows
Real-time collaboration
Offline synchronization
Recommendation engine
17. Summary

The HLD establishes a clean, modular architecture centered around an AI orchestration layer. The Android app communicates exclusively with the FastAPI backend, which owns all business logic, data persistence, and AI interactions. This separation keeps the mobile app lightweight, protects API keys, and ensures that AI responses remain consistent, contextual, and validated.