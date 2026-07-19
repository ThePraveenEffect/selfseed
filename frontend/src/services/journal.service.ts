import { api } from "./api";

export interface JournalEntry {
  id: string;
  user_id: string;
  title: string;
  content: string;
  mood: string;
  gratitude: string | null;
  lessons: string | null;
  ai_summary: string | null;
  ai_reflection: string | null;
  is_private: boolean;
}

export const JournalService = {
  list: async (): Promise<JournalEntry[]> => {
    const { data } = await api.get("/journal/");
    return data;
  },
  create: async (payload: Partial<JournalEntry>): Promise<JournalEntry> => {
    const { data } = await api.post("/journal/", payload);
    return data;
  },
  update: async (
    id: string,
    payload: Partial<JournalEntry>
  ): Promise<JournalEntry> => {
    const { data } = await api.patch(`/journal/${id}`, payload);
    return data;
  },
  remove: async (id: string): Promise<void> => {
    await api.delete(`/journal/${id}`);
  },
};
