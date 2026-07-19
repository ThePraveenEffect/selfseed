import { View, Text, StyleSheet, Pressable } from "react-native";
import Card from "./ui/Card";
import ProgressBar from "./ui/ProgressBar";
import { Colors } from "@/constants/theme";

export default function GoalCard({
  goal,
  onPress,
}: any) {
  return (
    <Pressable onPress={onPress}>
      <Card>
        <Text style={styles.emoji}>🎯</Text>

        <Text style={styles.title}>
          {goal.title}
        </Text>

        {!!goal.description && (
          <Text
            style={styles.description}
            numberOfLines={2}
          >
            {goal.description}
          </Text>
        )}

        <View style={{ marginTop: 18 }}>
          <ProgressBar
            progress={goal.progress ?? 0}
          />
        </View>

        <View style={styles.footer}>
          <Text style={styles.progress}>
            {goal.progress ?? 0}% Complete
          </Text>

          <Text style={styles.open}>
            Open →
          </Text>
        </View>
      </Card>
    </Pressable>
  );
}

const styles = StyleSheet.create({
  emoji: {
    fontSize: 28,
  },

  title: {
    marginTop: 12,

    fontSize: 22,

    fontWeight: "700",

    color: Colors.light.text,
  },

  description: {
    marginTop: 8,

    color: Colors.light.subtitle,

    lineHeight: 22,
  },

  footer: {
    marginTop: 16,

    flexDirection: "row",

    justifyContent: "space-between",

    alignItems: "center",
  },

  progress: {
    fontWeight: "600",

    color: Colors.light.primary,
  },

  open: {
    fontWeight: "700",

    color: Colors.light.primary,
  },
});