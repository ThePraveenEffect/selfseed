from app.repositories.roadmap_step_repository import RoadmapStepRepository


class RoadmapStepService:

    def __init__(self, repo: RoadmapStepRepository):
        self.repo = repo

    async def get_step(self, step_id):
        step = await self.repo.get(step_id)

        if step is None:
            raise ValueError("Step not found")

        return step
    
    async def update_step(self, step_id, data):
        step = await self.repo.update(step_id, data)

        if step is None:
            raise ValueError("Step not found")

        return step