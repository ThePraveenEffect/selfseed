import { useLocalSearchParams, useRouter } from "expo-router";
import {
  View,
  Text,
  Pressable,
  ActivityIndicator,
  Alert,
} from "react-native";
import { useQuery } from "@tanstack/react-query";
import { Check, ChevronRight } from "lucide-react-native";

import AppScreen from "@/components/ui/AppScreen";
import { RoadmapService } from "@/services/roadmap.service";
import { Colors } from "@/constants/theme";

export default function RoadmapScreen() {
  const { goalId } = useLocalSearchParams<{ goalId: string }>();
  const router = useRouter();
  const id = Array.isArray(goalId) ? goalId[0] : goalId;

  const { data: roadmap, isLoading } = useQuery({
    queryKey: ["roadmap", id],
    queryFn: () => RoadmapService.getByGoal(id),
    enabled: !!id,
  });

  if (isLoading || !roadmap) {
    return (
      <AppScreen>
        <View style={{ flex: 1, alignItems: "center", justifyContent: "center" }}>
          <ActivityIndicator size="large" color={Colors.light.primary} />
        </View>
      </AppScreen>
    );
  }

  const done =
    roadmap.steps?.filter((s) => s.status === "completed").length ?? 0;

  return (
    <AppScreen>
      <Text style={{ fontSize: 26, fontWeight: "800", color: Colors.light.text }}>
        {roadmap.title}
      </Text>
      {roadmap.summary ? (
        <Text style={{ color: Colors.light.subtitle, marginTop: 8, lineHeight: 22 }}>
          {roadmap.summary}
        </Text>
      ) : null}
      {roadmap.estimated_duration_days ? (
        <Text style={{ color: Colors.light.subtitle, marginTop: 6 }}>
          ⏱ ~{roadmap.estimated_duration_days} days
        </Text>
      ) : null}

      <Text style={{ marginTop: 20, marginBottom: 8, fontWeight: "700", color: Colors.light.text }}>
        Steps ({done}/{roadmap.steps?.length ?? 0})
      </Text>

      {roadmap.steps?.map((step, i) => (
        <Pressable
          key={step.id}
          onPress={() => router.push(`/step/${step.id}`)}
          style={{
            backgroundColor: Colors.light.card,
            borderRadius: 16,
            padding: 16,
            marginBottom: 12,
            flexDirection: "row",
            alignItems: "center",
            gap: 12,
          }}
        >
          <View
            style={{
              width: 30,
              height: 30,
              borderRadius: 15,
              backgroundColor:
                step.status === "completed" ? Colors.light.success : "#E5E7EB",
              alignItems: "center",
              justifyContent: "center",
            }}
          >
            {step.status === "completed" ? (
              <Check size={16} color="white" />
            ) : (
              <Text style={{ fontWeight: "700", color: Colors.light.subtitle }}>
                {i + 1}
              </Text>
            )}
          </View>
          <View style={{ flex: 1 }}>
            <Text style={{ fontWeight: "600", color: Colors.light.text }}>
              {step.title}
            </Text>
            {step.description ? (
              <Text numberOfLines={1} style={{ color: Colors.light.subtitle, fontSize: 13 }}>
                {step.description}
              </Text>
            ) : null}
          </View>
          <ChevronRight size={18} color={Colors.light.subtitle} />
        </Pressable>
      ))}
    </AppScreen>
  );
}
