import axios from "axios";
import { API_URL } from "@/constants/config";

export const api = axios.create({
  baseURL: API_URL,
});

// Demo mode: the backend auto-resolves a demo user, so no auth header is
// strictly required. This hook is here so real auth can be dropped in later.
api.interceptors.request.use((config) => {
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (__DEV__) {
      console.error("[API]", error?.response?.status, error?.message);
    }
    return Promise.reject(error);
  }
);
