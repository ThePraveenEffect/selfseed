import { useState } from "react";
import {
  View,
  Text,
  Pressable,
  ActivityIndicator,
  Alert,
  StyleSheet,
} from "react-native";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { useMutation } from "@tanstack/react-query";
import {
  Trophy,
  Flame,
  Sparkles,
  RotateCcw,
  Zap,
} from "lucide-react-native";

import AppScreen from "@/components/ui/AppScreen";
import Card from "@/components/ui/Card";
import { ProfileService } from "@/services/profile.service";
import { Colors } from "@/constants/theme";

export default function ProfileScreen() {
  const queryClient = useQueryClient();
  const { data: profile, isLoading } = useQuery({
    queryKey: ["profile"],
    queryFn: ProfileService.getProfile,
  });

  const boost = useMutation({
    mutationFn: ProfileService.boost,
    onSuccess: (data) => {
      queryClient.setQueryData(["profile"], data);
    },
    onError: (e: any) => Alert.alert("Error", e?.message ?? "Failed"),
  });

  const reset = useMutation({
    mutationFn: ProfileService.reset,
    onSuccess: (data) => {
      queryClient.setQueryData(["profile"], data);
    },
    onError: (e: any) => Alert.alert("Error", e?.message ?? "Failed"),
  });

  if (isLoading || !profile) {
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
      <View style={styles.avatar}>
        <Text style={{ fontSize: 40, fontWeight: "800", color: "white" }}>
          {profile.name.charAt(0).toUpperCase()}
        </Text>
      </View>
      <Text style={styles.name}>{profile.name}</Text>
      <Text style={styles.email}>{profile.email}</Text>

      <Card>
        <View style={styles.statRow}>
          <Stat icon={<Trophy size={22} color={Colors.light.warning} />} label="Level" value={profile.level} />
          <Stat icon={<Zap size={22} color={Colors.light.primary} />} label="XP" value={profile.xp} />
        </View>
        <View style={styles.statRow}>
          <Stat icon={<Sparkles size={22} color={Colors.light.success} />} label="Life Score" value={profile.life_score} />
          <Stat icon={<Flame size={22} color="#F97316" />} label="Streak" value={profile.current_streak} />
        </View>
        {profile.seed_stage && (
          <View style={{ marginTop: 8 }}>
            <Text style={styles.seed}>🌱 Seed Stage: {profile.seed_stage}</Text>
          </View>
        )}
      </Card>

      <Pressable
        onPress={() => boost.mutate()}
        disabled={boost.isPending}
        style={[styles.action, { backgroundColor: Colors.light.primary }]}
      >
        {boost.isPending ? (
          <ActivityIndicator color="white" />
        ) : (
          <Text style={styles.actionText}>⚡ Boost Demo Progress</Text>
        )}
      </Pressable>

      <Pressable
        onPress={() => reset.mutate()}
        disabled={reset.isPending}
        style={[styles.action, { backgroundColor: "#E5E7EB" }]}
      >
        <Text style={[styles.actionText, { color: Colors.light.text }]}>
          <RotateCcw size={16} color={Colors.light.text} /> Reset Demo
        </Text>
      </Pressable>
    </AppScreen>
  );
}

function Stat({ icon, label, value }: any) {
  return (
    <View style={{ flex: 1, alignItems: "center" }}>
      {icon}
      <Text style={styles.statValue}>{value}</Text>
      <Text style={styles.statLabel}>{label}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  avatar: {
    width: 88,
    height: 88,
    borderRadius: 44,
    backgroundColor: Colors.light.primary,
    alignItems: "center" as const,
    justifyContent: "center" as const,
    alignSelf: "center" as const,
    marginTop: 10,
  },
  name: {
    fontSize: 26,
    fontWeight: "800",
    color: Colors.light.text,
    textAlign: "center" as const,
    marginTop: 16,
  },
  email: {
    color: Colors.light.subtitle,
    textAlign: "center" as const,
    marginTop: 4,
  },
  statRow: {
    flexDirection: "row" as const,
    justifyContent: "space-around" as const,
    paddingVertical: 12,
  },
  statValue: { fontSize: 24, fontWeight: "700", color: Colors.light.text, marginTop: 8 },
  statLabel: { color: Colors.light.subtitle, marginTop: 2 },
  seed: { textAlign: "center" as const, color: Colors.light.subtitle, marginTop: 8 },
  action: {
    padding: 16,
    borderRadius: 16,
    alignItems: "center" as const,
    marginTop: 14,
  },
  actionText: { color: "white", fontWeight: "700", fontSize: 16 },
});
