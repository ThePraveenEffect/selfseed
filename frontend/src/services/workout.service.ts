import { api } from "./api";

export interface Workout {
  id: string;
  user_id: string;
  title: string;
  description: string | null;
  difficulty: string;
  estimated_minutes: number;
  calories_estimate: number | null;
  ai_generated: boolean;
}

export const WorkoutService = {
  list: async (): Promise<Workout[]> => {
    const { data } = await api.get("/workouts/");
    return data;
  },
  create: async (payload: {
    title: string;
    description?: string;
    difficulty: string;
    estimated_minutes: number;
  }): Promise<Workout> => {
    const { data } = await api.post("/workouts/", payload);
    return data;
  },
  update: async (id: string, payload: Partial<Workout>): Promise<Workout> => {
    const { data } = await api.patch(`/workouts/${id}`, payload);
    return data;
  },
  remove: async (id: string): Promise<void> => {
    await api.delete(`/workouts/${id}`);
  },
};
