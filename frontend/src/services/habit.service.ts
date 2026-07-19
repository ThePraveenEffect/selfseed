import { api } from "./api";

export interface Habit {
  id: string;
  user_id: string;
  title: string;
  description: string | null;
  category: string;
  frequency: string;
  target_count: number;
  reminder_time: string | null;
  color: string | null;
  icon: string | null;
  xp_reward: number;
  active: boolean;
}

export const HabitService = {
  list: async (): Promise<Habit[]> => {
    const { data } = await api.get("/habits/");
    return data;
  },
  create: async (payload: Partial<Habit>): Promise<Habit> => {
    const { data } = await api.post("/habits/", payload);
    return data;
  },
  update: async (id: string, payload: Partial<Habit>): Promise<Habit> => {
    const { data } = await api.patch(`/habits/${id}`, payload);
    return data;
  },
  remove: async (id: string): Promise<void> => {
    await api.delete(`/habits/${id}`);
  },
};
