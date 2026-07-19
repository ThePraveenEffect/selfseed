// src/components/ui/AppHeader.tsx

import { View, Text } from "react-native";

export default function AppHeader({
  title,
  subtitle,
}: {
  title: string;
  subtitle?: string;
}) {
  return (
    <View
      style={{
        marginBottom: 28,
      }}
    >
      <Text
        style={{
          fontSize: 30,
          fontWeight: "700",
          color: "#111827",
        }}
      >
        {title}
      </Text>

      {subtitle && (
        <Text
          style={{
            color: "#6B7280",
            marginTop: 6,
            fontSize: 15,
          }}
        >
          {subtitle}
        </Text>
      )}
    </View>
  );
}