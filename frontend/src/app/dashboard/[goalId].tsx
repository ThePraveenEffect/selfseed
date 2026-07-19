import { useLocalSearchParams, useRouter } from "expo-router";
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
import { DashboardService } from "@/services/dashboard.service";
import { Colors } from "@/constants/theme";

export default function DashboardScreen() {
  const { goalId } = useLocalSearchParams<{ goalId: string }>();
  const router = useRouter();
  const id = Array.isArray(goalId) ? goalId[0] : goalId;

  const { data, isLoading } = useQuery({
    queryKey: ["dashboard", id],
    queryFn: () => DashboardService.getDashboard(id),
    enabled: !!id,
  });

  if (isLoading || !data) {
    return (
      <AppScreen>
        <View style={{ flex: 1, alignItems: "center", justifyContent: "center" }}>
          <ActivityIndicator size="large" color={Colors.light.primary} />
        </View>
      </AppScreen>
    );
  }

  const pct = Math.round(data.progress ?? 0);

  return (
    <AppScreen>
      <Text style={{ fontSize: 26, fontWeight: "800", color: Colors.light.text }}>
        📊 Dashboard
      </Text>
      <Text style={{ color: Colors.light.subtitle, marginTop: 6 }}>
        {data.goal.title}
      </Text>

      <Card>
        <Text style={{ fontWeight: "700", color: Colors.light.text }}>
          Overall Progress
        </Text>
        <View style={{ marginTop: 12 }}>
          <ProgressBar progress={pct} />
        </View>
        <Text style={{ marginTop: 8, color: Colors.light.subtitle }}>
          {data.completed_steps}/{data.total_steps} steps · {pct}%
        </Text>
      </Card>

      {data.next_step ? (
        <Pressable
          onPress={() => router.push(`/step/${data.next_step!.id}`)}
          style={{
            backgroundColor: Colors.light.card,
            borderRadius: 16,
            padding: 16,
            flexDirection: "row",
            alignItems: "center",
            justifyContent: "space-between",
          }}
        >
          <View>
            <Text style={{ fontSize: 12, color: Colors.light.subtitle, fontWeight: "700" }}>
              NEXT STEP
            </Text>
            <Text style={{ fontWeight: "600", color: Colors.light.text, marginTop: 4 }}>
              {data.next_step.title}
            </Text>
          </View>
          <ArrowRight size={18} color={Colors.light.primary} />
        </Pressable>
      ) : (
        <Text style={{ color: Colors.light.subtitle, textAlign: "center", marginTop: 24 }}>
          🎉 All steps complete — great work!
        </Text>
      )}

      <Pressable
        onPress={() => router.push(`/roadmap/${id}`)}
        style={{
          backgroundColor: Colors.light.primary,
          padding: 16,
          borderRadius: 16,
          alignItems: "center",
          marginTop: 20,
        }}
      >
        <Text style={{ color: "white", fontWeight: "700" }}>Open Full Roadmap</Text>
      </Pressable>
    </AppScreen>
  );
}
