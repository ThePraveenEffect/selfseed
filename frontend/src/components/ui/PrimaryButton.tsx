// src/components/ui/PrimaryButton.tsx

import {
  TouchableOpacity,
  Text,
} from "react-native";

export default function PrimaryButton({
  title,
  onPress,
}: {
  title: string;
  onPress: () => void;
}) {
  return (
    <TouchableOpacity
      onPress={onPress}
      style={{
        backgroundColor: "#4F46E5",
        padding: 18,
        borderRadius: 18,
        alignItems: "center",
        marginTop: 20,
      }}
    >
      <Text
        style={{
          color: "white",
          fontSize: 16,
          fontWeight: "700",
        }}
      >
        {title}
      </Text>
    </TouchableOpacity>
  );
}