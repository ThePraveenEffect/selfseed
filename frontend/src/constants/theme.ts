import { Platform } from "react-native";

export const Colors = {
  light: {
    background: "#F6F8FB",
    card: "#FFFFFF",

    primary: "#4F46E5",
    secondary: "#8B5CF6",

    success: "#10B981",
    warning: "#F59E0B",

    text: "#111827",
    subtitle: "#6B7280",

    border: "#E5E7EB",
  },

  dark: {
    background: "#0F172A",
    card: "#1E293B",

    primary: "#6366F1",
    secondary: "#8B5CF6",

    success: "#22C55E",
    warning: "#FBBF24",

    text: "#F8FAFC",
    subtitle: "#94A3B8",

    border: "#334155",
  },
} as const;

export type Theme = keyof typeof Colors;

export const Fonts = Platform.select({
  ios: {
    sans: "system-ui",
    serif: "ui-serif",
    rounded: "ui-rounded",
    mono: "ui-monospace",
  },

  web: {
    sans: "system-ui",
    serif: "serif",
    rounded: "system-ui",
    mono: "monospace",
  },

  default: {
    sans: "normal",
    serif: "serif",
    rounded: "normal",
    mono: "monospace",
  },
});

export const Spacing = {
  xs: 4,
  sm: 8,
  md: 16,
  lg: 24,
  xl: 32,
  xxl: 48,
} as const;

export const Radius = {
  sm: 8,
  md: 12,
  lg: 18,
  xl: 24,
} as const;

export const Shadow = {
  card: {
    shadowColor: "#000",
    shadowOpacity: 0.08,
    shadowRadius: 12,
    shadowOffset: {
      width: 0,
      height: 4,
    },
    elevation: 4,
  },
};

export const BottomTabInset =
  Platform.select({
    ios: 50,
    android: 80,
  }) ?? 0;

export const MaxContentWidth = 800;