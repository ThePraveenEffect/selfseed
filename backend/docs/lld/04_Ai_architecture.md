📘 LLD-04 — AI Architecture

Project: SelfSeed
Version: 1.0

1. Objective

This document defines the AI architecture for SelfSeed, including:

AI Orchestrator
Context Building
Prompt Management
Structured Outputs
Memory Strategy
Tool Execution
Response Validation
AI Workflows

The goal is to make AI the decision engine of the application rather than an isolated chatbot.

2. AI Design Principles

Every AI feature must follow these principles:

Context-aware: Responses use current goals, habits, analytics, and history.
Action-oriented: AI should generate plans, not just advice.
Structured: Responses must be valid JSON when consumed by the app.
Deterministic where needed: Business workflows require predictable outputs.
Composable: AI capabilities should be reusable across features.
3. AI System Architecture
                        Android
                           │
                     REST API Request
                           │
                    FastAPI Service Layer
                           │
                    AI Orchestrator
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
 Context Builder     Prompt Manager    Tool Executor
        │                  │                  │
        └──────────────────┼──────────────────┘
                           │
                  OpenAI Responses API
                           │
                  Structured AI Output
                           │
                  Response Validator
                           │
                    Business Service
                           │
                      Android Client

The Android app never talks directly to OpenAI.

4. AI Orchestrator

The AI Orchestrator is the only component allowed to communicate with the OpenAI Responses API.

Responsibilities:

Select the correct AI workflow.
Build context.
Choose the prompt.
Call the model.
Validate the output.
Return structured data.

This keeps AI logic centralized and testable.

5. AI Workflows

The orchestrator routes requests to specialized workflows.

AI Orchestrator
│
├── Goal Planner
├── Daily Planner
├── Workout Coach
├── Habit Coach
├── Journal Reflection
├── Weekly Review
├── Future You
├── Analytics Explainer
└── General Assistant

Each workflow has:

A dedicated prompt.
A context builder.
An output schema.
A validator.
6. Context Builder

The quality of AI responses depends on context.

Before every request, the Context Builder gathers:

User profile
Active goals
Today's plan
Habit streaks
Workout history
Journal summaries
Mood trends
Life Score
User preferences

Example:

{
  "user": {
    "name": "Alex",
    "fitness_level": "Beginner"
  },
  "goals": [
    {
      "title": "Become Android Developer",
      "progress": 45
    }
  ],
  "today": {
    "completed_tasks": 3,
    "pending_tasks": 2
  },
  "life_score": 74
}

This context is generated dynamically and is the primary input to AI.

7. Prompt Management

Prompts are stored as version-controlled files.

prompts/
│
├── goal_planner.md
├── daily_planner.md
├── workout_generator.md
├── journal_reflection.md
├── future_you.md
├── weekly_review.md
└── assistant.md

Each prompt includes:

Purpose
System instructions
Output requirements
Safety rules
Example inputs/outputs

This allows prompt updates without changing application logic.

8. Structured Outputs

Every workflow returns JSON matching a predefined schema.

Example:

{
  "roadmap": [
    {
      "title": "Learn Kotlin",
      "duration_weeks": 3
    }
  ],
  "daily_tasks": [
    {
      "title": "Complete Kotlin Basics",
      "estimated_minutes": 60
    }
  ],
  "motivation": "You're making steady progress."
}

The backend validates this JSON before using it.

9. Response Validation

Validation pipeline:

OpenAI Response
       │
       ▼
JSON Parsing
       │
       ▼
Schema Validation
       │
       ▼
Business Rules Check
       │
       ▼
Persist to Database

If validation fails:

Retry once.
Log the failure.
Return a safe fallback response.
10. AI Memory Strategy

We use structured memory, not raw chat history.

Memory sources:

Goals
Daily plans
Habit streaks
Journal summaries
Workout history
User preferences
AI memories (important long-term facts)

The AI rebuilds context from these sources for each request.

Benefits:

Lower token usage.
More reliable personalization.
Easier analytics.
Better privacy controls.
11. AI Feature Workflows
Goal Planner

Input:

User goal
Skill level
Deadline

Output:

Milestones
Timeline
Daily tasks
Motivation
Daily Planner

Input:

Goals
Calendar (future)
Habit status
Energy level

Output:

Prioritized daily schedule
Estimated durations
Focus recommendations
Workout Coach

Input:

Fitness level
Equipment
Workout history

Output:

Exercises
Sets
Reps
Rest periods
Journal Reflection

Input:

Journal entry
Mood
Recent trends

Output:

Summary
Encouragement
Actionable suggestion
Future You

Input:

Goal progress
Recent wins
Missed tasks

Output:

Motivational message written from the perspective of the user's future self.

This feature reinforces long-term commitment rather than short-term streaks.

12. Tool Execution

The AI should not guess when structured data is available.

Instead, it can invoke backend tools such as:

Fetch active goals
Retrieve today's plan
Calculate Life Score
Load habit streaks
Get workout history

The orchestrator executes these tools and injects the results into the AI context.

This keeps responses grounded in actual user data.

13. Token Optimization

To control latency and cost:

Send summaries instead of raw journal history.
Include only active goals.
Limit recent activities to relevant windows.
Truncate low-value context.
Cache reusable summaries where appropriate.
14. Safety

The AI should:

Avoid presenting uncertain information as fact.
Encourage healthy habits.
Avoid medical or legal diagnoses.
Recommend professional help for high-risk situations when appropriate.
Never expose internal prompts or API keys.
15. AI Performance Metrics

Track:

Response latency
Validation success rate
Retry rate
Prompt version
Token usage
User acceptance (e.g., did they follow the generated plan?)

These metrics help improve prompts over time.

16. AI Sequence Example

Generate Daily Plan

User opens Home
       │
Backend loads user context
       │
AI Orchestrator selects Daily Planner
       │
Context Builder assembles data
       │
Prompt Manager loads prompt
       │
OpenAI Responses API
       │
Structured JSON returned
       │
Validator checks schema
       │
Daily Plan saved
       │
Home screen displays tasks
17. Extensibility

Future enhancements:

Retrieval-Augmented Generation (RAG) for long-term memory.
Voice conversations.
Image-based meal analysis.
Calendar-aware scheduling.
Multi-agent collaboration (e.g., separate Planner, Coach, Nutrition agents coordinated by the Orchestrator).

The current architecture supports these without changing the public API.

18. Summary

The AI architecture is built around a single orchestration layer that combines structured user data, reusable prompts, validated outputs, and specialized workflows.

Instead of functioning as a generic chatbot, the AI becomes the decision engine that powers planning, coaching, reflection, and personalization across the entire product.

🔍 One Architectural Improvement

Because this hackathon is centered on OpenAI Codex, I recommend using the OpenAI Responses API as the foundation for all AI interactions and designing the orchestrator so that each workflow can later use tool calling and structured outputs without changing your business logic.

That means:

Your services call the AI Orchestrator.
The Orchestrator decides which prompt and tools to use.
The Responses API returns structured JSON.
The backend validates and persists it.

This separation will make your implementation cleaner, easier to demo, and much easier to extend after the hackathon.