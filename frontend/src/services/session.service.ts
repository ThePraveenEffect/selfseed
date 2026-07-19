import { api } from "./api";

export interface SessionUser {
  id: string;
  name: string;
  email: string;
  level: number;
  xp: number;
  life_score: number;
  current_streak?: number;
  longest_streak?: number;
  is_demo: boolean;
}

export const SessionService = {
  me: async (): Promise<SessionUser> => {
    const { data } = await api.get("/session/me");
    return data;
  },
};
