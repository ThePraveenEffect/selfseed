from app.models.enums import StepStatus
from app.repositories.goal_repository import GoalRepository
from app.repositories.roadmap_repository import RoadmapRepository
from app.schemas.dashboard import DashboardResponse


class DashboardService:

    def __init__(
        self,
        goal_repo: GoalRepository,
        roadmap_repo: RoadmapRepository,
    ):
        self.goal_repo = goal_repo
        self.roadmap_repo = roadmap_repo

    async def get_dashboard(self, goal_id):

        goal = await self.goal_repo.get(goal_id)

        roadmap = await self.roadmap_repo.get_by_goal(goal_id)

        if roadmap is None:
            return DashboardResponse(
                progress=0,
                completed_steps=0,
                total_steps=0,
                next_step=None,
            )

        steps = roadmap.steps

        total_steps = len(steps)

        completed_steps = sum(
            1
            for step in steps
            if step.status == StepStatus.COMPLETED
        )

        progress = (
            completed_steps / total_steps * 100
            if total_steps
            else 0
        )

        next_step = next(
            (
                step
                for step in steps
                if step.status != StepStatus.COMPLETED
            ),
            None,
        )

        return DashboardResponse(
            goal=goal,
            completed_steps=completed_steps,
            total_steps=total_steps,
            progress=progress,
            next_step=next_step,
        )