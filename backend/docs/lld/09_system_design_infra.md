# 📘 LLD-09 — System Design & Infrastructure

**Project:** SelfSeed

**Version:** 1.0

---

# 1. Objective

This document defines the deployment architecture, infrastructure components, networking, security, monitoring, and operational practices for SelfSeed.

The system is designed for:

* Fast hackathon deployment
* Reliable production foundations
* AI-heavy workloads
* Easy scalability
* Low operational complexity

---

# 2. High-Level Infrastructure

```text
                    React Native (Expo)
                            │
                    HTTPS / REST API
                            │
                    FastAPI Backend
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
   PostgreSQL         OpenAI API         Firebase Auth
        │
     Alembic
```

Future additions:

* Redis
* Background Workers
* Object Storage
* Push Notification Service

---

# 3. Infrastructure Components

## Mobile

* React Native
* Expo
* NativeWind

Responsibilities:

* UI
* Local cache
* Offline support

---

## Backend

* FastAPI

Responsibilities:

* Business logic
* AI orchestration
* Authentication
* Database access

---

## Database

PostgreSQL

Stores:

* User data
* Goals
* Habits
* Workouts
* Journals
* Analytics

Source of truth for all persistent business data.

---

## AI

OpenAI Responses API

Responsibilities:

* Goal planning
* Daily planning
* Coaching
* Workout generation
* Journal reflection
* Weekly review

All AI traffic passes through the AI Orchestrator.

---

## Authentication

Firebase Authentication

Responsibilities:

* Sign in
* Identity verification
* Token generation

Backend validates every incoming token.

---

# 4. Deployment Topology

```text
Mobile App
      │
HTTPS
      │
FastAPI Server
      │
 PostgreSQL
      │
 OpenAI
```

All communication uses HTTPS.

---

# 5. Environment Variables

Required variables:

```text
DATABASE_URL

OPENAI_API_KEY

FIREBASE_PROJECT_ID

FIREBASE_PRIVATE_KEY

JWT_SECRET

ENVIRONMENT

LOG_LEVEL

API_BASE_URL
```

No secrets should be committed to the repository.

---

# 6. Docker

Backend container includes:

* Python
* FastAPI
* SQLAlchemy
* Alembic

Database runs in a separate PostgreSQL container during local development.

Example services:

```yaml
backend

postgres
```

Future:

```yaml
redis

worker
```

---

# 7. Deployment Strategy

## Development

* Local Docker
* Local PostgreSQL
* Expo Development Server

## Hackathon Demo

* Backend: Railway / Render
* Database: Railway PostgreSQL / Neon
* Mobile: Expo EAS Build

## Production

* Kubernetes or managed container platform
* Managed PostgreSQL
* CDN for static assets

---

# 8. Networking

Mobile communicates only with FastAPI.

FastAPI communicates with:

* PostgreSQL
* Firebase
* OpenAI

The mobile app never communicates directly with OpenAI or PostgreSQL.

---

# 9. Security

Authentication:

Firebase ID Token verification.

Authorization:

User-scoped resources only.

Sensitive information:

* Stored securely
* Never logged
* Never exposed to the client

API keys remain server-side.

---

# 10. Logging

Every request includes:

* Request ID
* User ID
* Endpoint
* Response time
* Status code

AI requests additionally log:

* Model
* Latency
* Token usage
* Validation result

---

# 11. Monitoring

Track:

* API latency
* Error rates
* Database performance
* AI response times
* Prompt validation failures
* Cache hit rate

Health endpoint:

```text
GET /health
```

Returns:

* API status
* Database connectivity
* AI availability (basic check)

---

# 12. Database Operations

Migration tool:

Alembic

Rules:

* One migration per schema change
* Never modify applied migrations
* Seed initial reference data separately

Regular backups should be enabled in production.

---

# 13. CI/CD Pipeline

Pipeline stages:

1. Install dependencies
2. Run linting
3. Execute tests
4. Build backend
5. Build Expo application
6. Deploy backend
7. Publish mobile update (when applicable)

GitHub Actions is recommended.

---

# 14. Background Processing

Hackathon MVP:

FastAPI BackgroundTasks.

Future:

* Celery
* Redis Queue
* Scheduled workers

Background jobs:

* Weekly AI review
* Notification scheduling
* Analytics recalculation
* Cleanup tasks

---

# 15. Caching Strategy

Client:

* TanStack Query
* SQLite

Server:

Future Redis support for:

* AI context fragments
* Frequently requested dashboard data
* Rate limiting

PostgreSQL remains the authoritative data store.

---

# 16. Backup & Recovery

Production recommendations:

* Automated PostgreSQL backups
* Environment configuration backup
* Prompt version history in Git
* Database migration history

Recovery should prioritize restoring the database before application services.

---

# 17. Scaling Plan

Current architecture:

* Single FastAPI instance
* Single PostgreSQL database

Future scaling:

* Horizontal API scaling
* Read replicas
* Redis cache
* Dedicated AI workers
* Event-driven processing

The API contract should remain stable as infrastructure evolves.

---

# 18. Failure Scenarios

The system should gracefully handle:

* Database unavailable
* OpenAI timeout
* Firebase outage
* Slow network
* Partial synchronization
* Offline mobile usage

Fallback behavior should prioritize preserving user progress.

---

# 19. Operational Checklist

Before deployment:

* Database migrations applied
* Environment variables configured
* Health endpoint verified
* OpenAI connectivity tested
* Firebase credentials validated
* Mobile API URL configured

---

# 20. Summary

The infrastructure is intentionally simple for the hackathon while following production-oriented principles.

FastAPI acts as the central orchestration layer, PostgreSQL stores structured business data, Firebase manages identity, and OpenAI powers intelligent workflows. The architecture minimizes operational complexity while remaining ready for future scaling.
