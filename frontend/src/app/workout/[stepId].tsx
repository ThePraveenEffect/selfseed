import { useLocalSearchParams, useRouter } from "expo-router";
import {
  View,
  Text,
  Pressable,
  ActivityIndicator,
} from "react-native";
import { useQuery } from "@tanstack/react-query";
import { Check } from "lucide-react-native";

import AppScreen from "@/components/ui/AppScreen";
import { RoadmapService } from "@/services/roadmap.service";
import { Colors } from "@/constants/theme";

export default function WorkoutStepScreen() {
  const { stepId } = useLocalSearchParams<{ stepId: string }>();
  const router = useRouter();
  const id = Array.isArray(stepId) ? stepId[0] : stepId;

  const { data: step, isLoading } = useQuery({
    queryKey: ["step", id],
    queryFn: () => RoadmapService.getStep(id),
    enabled: !!id,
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

  return (
    <AppScreen>
      <Text style={{ fontSize: 24, fontWeight: "800", color: Colors.light.text }}>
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
        <View style={{ flexDirection: "row", alignItems: "center", gap: 8 }}>
          <Check size={18} color={Colors.light.success} />
          <Text style={{ fontWeight: "600", color: Colors.light.text }}>
            Follow this step, then track your workout in the Workout tab.
          </Text>
        </View>
      </View>

      <Pressable
        onPress={() => router.push("/workout")}
        style={{
          backgroundColor: Colors.light.primary,
          padding: 16,
          borderRadius: 16,
          alignItems: "center",
          marginTop: 20,
        }}
      >
        <Text style={{ color: "white", fontWeight: "700" }}>Go to Workout</Text>
      </Pressable>
    </AppScreen>
  );
}
