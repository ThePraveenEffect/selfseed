from app.ai.client import AIClient
from app.ai.prompts import GOAL_PLANNER_PROMPT

from app.models.goals.roadmap import Roadmap
from app.models.goals.roadmap_step import RoadmapStep

from app.repositories.goal_repository import GoalRepository
from app.repositories.roadmap_repository import RoadmapRepository
from app.repositories.roadmap_step_repository import RoadmapStepRepository

from app.schemas.ai_goal_plan import AIPlan


class AIService:
    def __init__(
        self,
        goal_repo: GoalRepository,
        roadmap_repo: RoadmapRepository,
        roadmap_step_repo: RoadmapStepRepository,
    ):
        self.goal_repo = goal_repo
        self.roadmap_repo = roadmap_repo
        self.roadmap_step_repo = roadmap_step_repo
        self.ai = AIClient()

    async def generate_goal_plan(self, goal_id):
        goal = await self.goal_repo.get(goal_id)

        if goal is None:
            raise ValueError("Goal not found")

        prompt = GOAL_PLANNER_PROMPT.format(
            title=goal.title,
            description=goal.description,
            category=goal.category.value,
            target_date=goal.target_date,
        )

        response = await self.ai.generate(prompt)

        plan = AIPlan.model_validate_json(response)

        # Save Roadmap
        roadmap = Roadmap(
            goal_id=goal.id,
            title=plan.roadmap_title,
            summary=plan.summary,
            estimated_duration_days=plan.estimated_duration_days,
        )

        roadmap = await self.roadmap_repo.create(roadmap)

        # Save Roadmap Steps
        for index, step in enumerate(plan.steps, start=1):
            roadmap_step = RoadmapStep(
                roadmap_id=roadmap.id,
                title=step.title,
                description=step.description,
                estimated_days=step.estimated_days,
                position=index,
            )

            await self.roadmap_step_repo.create(roadmap_step)

        return plan