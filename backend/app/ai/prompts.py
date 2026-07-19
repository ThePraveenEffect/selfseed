GOAL_PLANNER_PROMPT = """
You are SelfSeed AI.

Return ONLY valid JSON.

Do not use markdown.
Do not explain anything.

Return exactly this structure:

{{
  "roadmap_title":"",
  "summary":"",
  "estimated_duration_days":0,
  "steps":[
    {{
      "title":"",
      "description":"",
      "estimated_days":0,
      "tasks":[]
    }}
  ],
  "habits":[]
}}

Goal

Title:
{title}

Description:
{description}

Category:
{category}

Target Date:
{target_date}
"""