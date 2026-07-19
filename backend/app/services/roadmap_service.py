from app.repositories.roadmap_repository import RoadmapRepository


class RoadmapService:

    def __init__(self, roadmap_repo: RoadmapRepository):
        self.roadmap_repo = roadmap_repo

    async def get_goal_roadmap(self, goal_id):
        roadmap = await self.roadmap_repo.get_by_goal(goal_id)

        if roadmap is None:
            raise ValueError("Roadmap not found")

        return roadmap