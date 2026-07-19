import { api } from "./api";

export interface ProfileData {
  id: string;
  name: string;
  email: string;
  level: number;
  xp: number;
  life_score: number;
  current_streak: number;
  longest_streak: number;
  seed_stage?: string;
  is_demo: boolean;
}

export const ProfileService = {
  getProfile: async (): Promise<ProfileData> => {
    const { data } = await api.get("/profile/me");
    return data;
  },
  boost: async (): Promise<ProfileData> => {
    const { data } = await api.post("/session/boost");
    return data.user ?? data;
  },
  reset: async (): Promise<ProfileData> => {
    const { data } = await api.post("/session/reset");
    return data.user ?? data;
  },
};
