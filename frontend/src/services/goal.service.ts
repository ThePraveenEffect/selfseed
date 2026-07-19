import { api } from "./api";

export const GoalService = {
  getGoals: async () => {
    const { data } = await api.get("/goals");
    return data;
  },
  getGoal: async (id: string) => {
    const { data } = await api.get(`/goals/${id}`);
    return data;
  },
  createGoal: async (payload: {
    title: string;
    description?: string;
    category: string;
    priority: string;
    status?: string;
  }) => {
    const { data } = await api.post("/goals/", payload);
    return data;
  },
  updateGoal: async (
    id: string,
    payload: { title?: string; description?: string; status?: string }
  ) => {
    const { data } = await api.patch(`/goals/${id}`, payload);
    return data;
  },
  deleteGoal: async (id: string) => {
    await api.delete(`/goals/${id}`);
  },
};
