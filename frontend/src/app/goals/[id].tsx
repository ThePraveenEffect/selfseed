import { useLocalSearchParams, useRouter } from "expo-router";
import { useState } from "react";
import {
  View,
  Text,
  Pressable,
  ActivityIndicator,
  Alert,
} from "react-native";
import { useQuery } from "@tanstack/react-query";
import { ArrowRight } from "lucide-react-native";

import AppScreen from "@/components/ui/AppScreen";
import Card from "@/components/ui/Card";
import ProgressBar from "@/components/ui/ProgressBar";
import { GoalService } from "@/services/goal.service";
import { DashboardService } from "@/services/dashboard.service";
import { Colors } from "@/constants/theme";

export default function GoalDetailsScreen() {
  const { id } = useLocalSearchParams<{ id: string }>();
  const router = useRouter();
  const goalId = Array.isArray(id) ? id[0] : id;

  const { data: goal, isLoading } = useQuery({
    queryKey: ["goal", goalId],
    queryFn: () => GoalService.getGoal(goalId),
    enabled: !!goalId,
  });

  const { data: dashboard } = useQuery({
    queryKey: ["dashboard", goalId],
    queryFn: () => DashboardService.getDashboard(goalId),
    enabled: !!goalId,
  });

  if (isLoading || !goal) {
    return (
      <AppScreen>
        <View style={{ flex: 1, alignItems: "center", justifyContent: "center" }}>
          <ActivityIndicator size="large" color={Colors.light.primary} />
        </View>
      </AppScreen>
    );
  }

  return (
    <AppScreen>
      <Text style={{ fontSize: 28, fontWeight: "800", color: Colors.light.text }}>
        {goal.title}
      </Text>
      {goal.description ? (
        <Text style={{ color: Colors.light.subtitle, marginTop: 8, lineHeight: 22 }}>
          {goal.description}
        </Text>
      ) : null}

      <View style={{ marginTop: 8, flexDirection: "row", gap: 8 }}>
        <Tag label={goal.category} color={Colors.light.primary} />
        <Tag label={goal.status} color={Colors.light.success} />
      </View>

      <Card>
        <Text style={{ fontWeight: "700", color: Colors.light.text }}>Progress</Text>
        <View style={{ marginTop: 12 }}>
          <ProgressBar progress={goal.progress ?? 0} />
        </View>
        <Text style={{ marginTop: 8, color: Colors.light.subtitle }}>
          {goal.progress ?? 0}% complete
        </Text>
      </Card>

      {dashboard ? (
        <Card>
          <Text style={{ fontWeight: "700", color: Colors.light.text }}>
            Roadmap Stats
          </Text>
          <Text style={{ color: Colors.light.subtitle, marginTop: 8 }}>
            {dashboard.completed_steps}/{dashboard.total_steps} steps done
          </Text>
          {dashboard.next_step ? (
            <Text style={{ color: Colors.light.subtitle, marginTop: 4 }}>
              Next: {dashboard.next_step.title}
            </Text>
          ) : null}
        </Card>
      ) : null}

      <Pressable
        onPress={() => router.push(`/roadmap/${goalId}`)}
        style={{
          backgroundColor: Colors.light.primary,
          padding: 16,
          borderRadius: 16,
          alignItems: "center",
          marginTop: 12,
          flexDirection: "row",
          justifyContent: "center",
          gap: 8,
        }}
      >
        <Text style={{ color: "white", fontWeight: "700" }}>View Roadmap</Text>
        <ArrowRight size={16} color="white" />
      </Pressable>
    </AppScreen>
  );
}

function Tag({ label, color }: { label: string; color: string }) {
  return (
    <View
      style={{
        backgroundColor: color + "18",
        paddingHorizontal: 12,
        paddingVertical: 6,
        borderRadius: 12,
      }}
    >
      <Text
        style={{
          color,
          fontWeight: "600",
          fontSize: 12,
          textTransform: "capitalize",
        }}
      >
        {label}
      </Text>
    </View>
  );
}
