# SelfSeed

SelfSeed is a cross-platform self-improvement app that turns personal goals into
actionable roadmaps, then keeps you accountable with habits, journaling, guided
workouts (with on-device pose feedback), and progress analytics. It pairs a
React Native / Expo mobile frontend with a FastAPI backend that uses LLMs to
generate personalized plans and MediaPipe for real-time exercise form tracking.

## Tech Stack

- Frontend: Expo (React Native) + React 19, Expo Router (file-based routing),
  TanStack Query, Zustand, React Hook Form, TypeScript.
- Backend: FastAPI (Python 3.14), SQLAlchemy (async), Alembic, MediaPipe
  (pose landmark detection), pluggable LLM providers (Mistral, Groq, NVIDIA,
  OpenRouter).

## Repository Layout

    selfseed/
    ├── frontend/   # Expo mobile app (iOS / Android / Web)
    └── backend/    # FastAPI service: REST API, AI planning, pose tracking

## Features

- Goal setting with AI-generated roadmaps and step-by-step plans.
- Habit tracking and daily journaling.
- Guided workouts with real-time pose/form feedback (push-ups, etc.).
- Body scan and progress analytics / dashboard.
- Auth, user profiles, notifications, and home feed.

## Getting Started

### Backend (FastAPI)

    cd backend
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload
    # API docs: http://localhost:8000/docs

Configure environment variables (see backend/.env.example if present) for the
database and LLM provider keys.

### Frontend (Expo)

    cd frontend
    npm install
    npx expo start
    # open in Expo Go, an emulator, or a development build

The app expects the backend reachable at the URL configured in
frontend/src/constants/config.ts (or your API base config).

## Development

- Backend API routes live under backend/app/api/v1/endpoints.
- Business logic is split into services (app/services) and repositories
  (app/repositories); AI providers live under app/ai/providers.
- Frontend screens use Expo Router under frontend/src/app; API calls live in
  frontend/src/services.

## License

See individual component READMEs (frontend/README.md, backend/README.md) for
module-specific details.
