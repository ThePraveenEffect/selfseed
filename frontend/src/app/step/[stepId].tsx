import { useLocalSearchParams, useRouter } from "expo-router";
import { useState } from "react";
import {
  View,
  Text,
  Pressable,
  ActivityIndicator,
  Alert,
} from "react-native";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { Check } from "lucide-react-native";

import AppScreen from "@/components/ui/AppScreen";
import { RoadmapService } from "@/services/roadmap.service";
import { Colors } from "@/constants/theme";

export default function StepScreen() {
  const { stepId } = useLocalSearchParams<{ stepId: string }>();
  const router = useRouter();
  const queryClient = useQueryClient();
  const id = Array.isArray(stepId) ? stepId[0] : stepId;

  const { data: step, isLoading } = useQuery({
    queryKey: ["step", id],
    queryFn: () => RoadmapService.getStep(id),
    enabled: !!id,
  });

  const completeMutation = useMutation({
    mutationFn: () =>
      RoadmapService.updateStep(id, { status: "completed", progress: 100 }),
    onSuccess: (data) => {
      queryClient.setQueryData(["step", id], data);
      queryClient.invalidateQueries({ queryKey: ["roadmap"] });
      Alert.alert("Step completed! 🎉");
    },
    onError: (e: any) => Alert.alert("Error", e?.message ?? "Failed"),
  });

  if (isLoading || !step) {
    return (
      <AppScreen>
        <View style={{ flex: 1, alignItems: "center", justifyContent: "center" }}>
          <ActivityIndicator size="large" color={Colors.light.primary} />
        </View>
      </AppScreen>
    );
  }

  const isComplete = step.status === "completed";

  return (
    <AppScreen>
      <Text style={{ fontSize: 26, fontWeight: "800", color: Colors.light.text }}>
        {step.title}
      </Text>
      {step.description ? (
        <Text style={{ color: Colors.light.subtitle, marginTop: 10, lineHeight: 22 }}>
          {step.description}
        </Text>
      ) : null}

      <View
        style={{
          backgroundColor: Colors.light.card,
          borderRadius: 16,
          padding: 16,
          marginTop: 16,
        }}
      >
        <Text style={{ fontWeight: "700", color: Colors.light.text }}>Progress</Text>
        <Text style={{ color: Colors.light.subtitle, marginTop: 8 }}>
          {Math.round(step.progress ?? 0)}% complete
        </Text>
      </View>

      <Pressable
        onPress={() => {
          if (isComplete) {
            router.back();
            return;
          }
          completeMutation.mutate();
        }}
        disabled={completeMutation.isPending}
        style={{
          backgroundColor: isComplete ? Colors.light.success : Colors.light.primary,
          padding: 16,
          borderRadius: 16,
          alignItems: "center",
          marginTop: 20,
          flexDirection: "row",
          justifyContent: "center",
          gap: 8,
          opacity: completeMutation.isPending ? 0.6 : 1,
        }}
      >
        {completeMutation.isPending ? (
          <ActivityIndicator color="white" />
        ) : (
          <>
            <Check size={18} color="white" />
            <Text style={{ color: "white", fontWeight: "700" }}>
              {isComplete ? "Completed" : "Mark Complete"}
            </Text>
          </>
        )}
      </Pressable>
    </AppScreen>
  );
}
