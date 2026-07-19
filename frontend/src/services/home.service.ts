import { api } from "./api";

export interface HomeData {
  user: {
    name: string;
    level: number;
    xp: number;
    life_score: number;
    current_streak: number;
  };
  active_goal: {
    id: string;
    title: string;
    description: string;
  } | null;
  stats: {
    goals: number;
    level: number;
    streak: number;
  };
}

export const HomeService = {
  getHome: async (): Promise<HomeData> => {
    const { data } = await api.get("/home/");
    return data;
  },
};
