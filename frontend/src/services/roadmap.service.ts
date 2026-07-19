import { api } from "./api";

export interface RoadmapStep {
  id: string;
  roadmap_id?: string;
  title: string;
  description: string | null;
  position: number;
  status?: string;
  progress?: number;
  estimated_days?: number | null;
  xp_reward?: number;
  life_score_reward?: number;
}

export interface RoadmapData {
  id: string;
  goal_id: string;
  title: string;
  summary: string | null;
  estimated_duration_days: number | null;
  steps: RoadmapStep[];
}

export const RoadmapService = {
  getByGoal: async (goalId: string): Promise<RoadmapData> => {
    const { data } = await api.get(`/roadmaps/goals/${goalId}`);
    return data;
  },
  getStep: async (stepId: string): Promise<RoadmapStep> => {
    const { data } = await api.get(`/roadmaps/steps/${stepId}`);
    return data;
  },
  updateStep: async (
    stepId: string,
    payload: { status?: string; progress?: number }
  ): Promise<RoadmapStep> => {
    const { data } = await api.patch(`/roadmaps/steps/${stepId}`, payload);
    return data;
  },
};
