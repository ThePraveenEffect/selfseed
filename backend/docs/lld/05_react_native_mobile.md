# 📘 LLD-05 — React Native Mobile Architecture

**Project:** SelfSeed

**Version:** 1.0

---

# 1. Objective

This document defines the complete mobile architecture for SelfSeed.

The architecture prioritizes:

* Rapid development
* Scalability
* Maintainability
* Offline support
* AI-first experience
* Beautiful UI
* Feature isolation

The application is built using **React Native with Expo** and follows a feature-first architecture with clear separation between UI, state management, networking, and local storage.

---

# 2. Technology Stack

## Framework

* React Native
* Expo SDK

## Styling

* NativeWind
* Tailwind CSS

## Navigation

* Expo Router

## State Management

* Zustand

## Server State

* TanStack Query

## Forms

* React Hook Form

## Validation

* Zod

## Networking

* Axios

## Local Database

* SQLite (expo-sqlite)

## Animations

* React Native Reanimated
* Moti (optional)

## Charts

* Victory Native XL / React Native SVG

---

# 3. Mobile Architecture

The mobile application follows a layered architecture.

```text
UI Layer
│
Feature Layer
│
Hooks Layer
│
Repository Layer
│
API Layer
│
FastAPI Backend
```

Each layer has a single responsibility.

---

# 4. Project Structure

```
apps/mobile/

app/
src/

assets/

components/

features/

hooks/

api/

db/

store/

services/

lib/

utils/

constants/

types/

theme/

providers/

config/
```

---

# 5. Folder Responsibilities

## app/

Contains Expo Router routes.

Only routing logic.

No business logic.

---

## components/

Reusable UI components.

Examples

Button

Card

Avatar

Progress Bar

Input

Modal

Skeleton

Bottom Sheet

These components never call APIs.

---

## features/

Every feature lives inside its own folder.

Example

```
features/

home/

goal/

habit/

workout/

journal/

analytics/

profile/

ai/
```

Each feature contains

```
components/

hooks/

types/

repository/

api/

utils/

constants/
```

Features remain isolated.

---

## hooks/

Global reusable hooks.

Examples

```
useNetwork()

useTheme()

useDebounce()

useKeyboard()

useCurrentLocation()
```

---

## api/

HTTP clients.

```
goal.api.ts

habit.api.ts

ai.api.ts

analytics.api.ts

profile.api.ts
```

Only Axios code belongs here.

---

## services/

Shared services.

Examples

Authentication

Notification

Storage

Deep Linking

Analytics

---

## db/

SQLite implementation.

Includes

Schema

Queries

Migrations

Offline Cache

---

## store/

Zustand stores.

Each store owns only UI state.

---

# 6. State Management Strategy

The application has three independent state systems.

---

## A. Server State

Managed by

TanStack Query

Stores

Goals

Habits

Workouts

Analytics

Life Score

Daily Plan

Journal History

AI Responses

This data always comes from the 

---

## B. Client State

Managed by

Zustand

Stores

Current Theme

Bottom Navigation

Selected Goal

Workout Session

Modal States

Temporary Filters

Draft Forms

Never store backend data here.

---

## C. Persistent Cache

Managed by

SQLite

Stores

Cached User

Today's Dashboard

Cached Goals

Cached Habits

Journal Drafts

App Settings

Offline Queue

SQLite exists to improve performance, not to replace PostgreSQL.

---

# 7. Data Flow

Every request follows the same pipeline.

```
Screen

↓

Custom Hook

↓

TanStack Query

↓

Repository

↓

Axios API

↓

FastAPI

↓

PostgreSQL

↓

Response

↓

TanStack Cache

↓

SQLite Sync

↓

UI Update
```

The UI never communicates directly with Axios.

---

# 8. Feature Structure

Example

Goal Feature

```
goal/

components/

GoalCard.tsx

GoalProgress.tsx

hooks/

useGoals.ts

useCreateGoal.ts

repository/

goal.repository.ts

api/

goal.api.ts

types/

goal.ts

constants/

goal.constants.ts

utils/

goal.mapper.ts
```

Every feature follows this structure.

---

# 9. Navigation Architecture

Navigation uses Expo Router.

```
(Tabs)

Home

Growth

AI

Analytics

Profile
```

Nested navigation

```
Growth

↓

Goal Details

↓

Roadmap

↓

Milestones

↓

Daily Tasks
```

Navigation is file-based.

---

# 10. Screen Architecture

Every screen contains

```
Layout

↓

Feature Components

↓

Reusable Components

↓

Primitive Components
```

Example

```
Home

↓

DailyPlanCard

↓

TaskItem

↓

Checkbox
```

---

# 11. Design System

The application follows a unified design system.

Typography

Spacing

Radius

Elevation

Colors

Animations

Icons

Everything comes from design tokens.

Never hardcode colors.

---

# 12. Theme

Support

Light

Dark

System

The theme is managed globally.

---

# 13. Component Classification

Primitive Components

Button

Text

Input

Card

Divider

---

Composite Components

Goal Card

Workout Card

Life Score Card

Journal Card

Habit Card

---

Feature Components

Home Dashboard

Analytics Summary

AI Chat

Workout Session

---

# 14. Forms

Every form uses

React Hook Form

*

Zod

Validation occurs

Client Side

↓

Server Side

No manual validation inside components.

---

# 15. API Layer

Each feature owns its API implementation.

Example

```
Goal API

Create Goal

Get Goals

Update Goal

Delete Goal

Generate Roadmap
```

Components never import Axios directly.

---

# 16. Repository Pattern

Repositories hide networking.

```
Goal Screen

↓

Goal Repository

↓

Goal API

↓

Backend
```

Repositories are responsible for:

Mapping

Caching

Transformations

---

# 17. Offline Strategy

Application startup

```
Launch

↓

SQLite

↓

Render Cached UI

↓

Background Sync

↓

TanStack Update

↓

SQLite Update
```

The application becomes usable immediately.

---

# 18. Error Handling

Every screen supports

Loading

Success

Empty

Error

Offline

These states must be designed for every feature.

---

# 19. Performance

Lazy Loading

Image Caching

Memoization

Query Caching

Background Fetch

Optimistic Updates

List Virtualization

Avoid unnecessary re-renders.

---

# 20. Security

Tokens stored securely.

No API Keys inside mobile.

Authentication handled through backend-issued verification.

Sensitive data never stored in plain SQLite.

---

# 21. Notifications

Future architecture

Push Notifications

↓

Notification Service

↓

Deep Link

↓

Specific Screen

---

# 22. AI Integration

AI screens never communicate directly with OpenAI.

Flow

```
AI Screen

↓

AI Repository

↓

Backend

↓

AI Orchestrator

↓

OpenAI

↓

Structured Response

↓

UI
```

This keeps prompts, API keys, and orchestration secure.

---

# 23. Engineering Guidelines

Every feature must include:

* Screen
* Components
* Hooks
* Repository
* API module
* Types
* Validation
* Loading state
* Error state
* Empty state

No feature is considered complete without these elements.

---

# 24. Summary

The React Native architecture emphasizes feature isolation, predictable state management, offline-friendly caching, and a clean separation between UI and business logic.

By combining Expo Router, NativeWind, TanStack Query, Zustand, and SQLite, SelfSeed achieves fast development without sacrificing maintainability. PostgreSQL remains the source of truth, while SQLite acts as a local cache to deliver a responsive user experience even under poor network conditions.

This architecture is designed to support the hackathon MVP while remaining scalable for future production development.
