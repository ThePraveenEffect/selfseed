import { View, Text } from "react-native";
import { Colors } from "@/constants/theme";

export default function EmptyList({
  icon,
  title,
  subtitle,
  actionLabel,
  onAction,
}: {
  icon?: string;
  title: string;
  subtitle?: string;
  actionLabel?: string;
  onAction?: () => void;
}) {
  return (
    <View
      style={{
        alignItems: "center",
        paddingVertical: 56,
        paddingHorizontal: 24,
      }}
    >
      {icon ? <Text style={{ fontSize: 44, marginBottom: 12 }}>{icon}</Text> : null}
      <Text
        style={{
          fontSize: 20,
          fontWeight: "700",
          color: Colors.light.text,
          textAlign: "center",
        }}
      >
        {title}
      </Text>
      {subtitle ? (
        <Text
          style={{
            marginTop: 8,
            color: Colors.light.subtitle,
            textAlign: "center",
            lineHeight: 22,
          }}
        >
          {subtitle}
        </Text>
      ) : null}
      {actionLabel ? (
        <View
          style={{
            marginTop: 18,
            backgroundColor: Colors.light.primary,
            paddingHorizontal: 20,
            paddingVertical: 12,
            borderRadius: 14,
          }}
        >
          <Text
            style={{ color: "white", fontWeight: "700" }}
            onPress={onAction}
          >
            {actionLabel}
          </Text>
        </View>
      ) : null}
    </View>
  );
}
