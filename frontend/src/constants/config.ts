// Centralized, environment-driven API configuration.
// Expo exposes EXPO_PUBLIC_* vars at build time; falls back to localhost for dev.

export const API_URL =
  process.env.EXPO_PUBLIC_API_URL || "http://192.168.1.8:8080/api/v1";

export const API_BASE_URL =
  process.env.EXPO_PUBLIC_API_URL?.replace(/\/api\/v1$/, "") ||
  "http://192.168.1.8:8080/api/v1";
