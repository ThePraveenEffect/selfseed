import { api } from "./api";

export interface DashboardData {
  goal: { id: string; title: string };
  completed_steps: number;
  total_steps: number;
  progress: number;
  next_step: { id: string; title: string | null } | null;
}

export const DashboardService = {
  getDashboard: async (goalId: string): Promise<DashboardData> => {
    const { data } = await api.get(`/dashboard/${goalId}`);
    return data;
  },
};
