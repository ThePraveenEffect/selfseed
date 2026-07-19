// src/components/ui/StatCard.tsx

import { View, Text } from "react-native";

export default function StatCard({
  title,
  value,
}: {
  title: string;
  value: string | number;
}) {
  return (
    <View
      style={{
        backgroundColor: "white",
        padding: 18,
        borderRadius: 18,
        flex: 1,
        elevation: 3,
      }}
    >
      <Text
        style={{
          color: "#6B7280",
        }}
      >
        {title}
      </Text>

      <Text
        style={{
          fontSize: 24,
          fontWeight: "700",
          marginTop: 10,
        }}
      >
        {value}
      </Text>
    </View>
  );
}