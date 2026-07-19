import { useMemo } from "react";
import {
  View,
  Text,
  FlatList,
  Pressable,
  StyleSheet,
  RefreshControl,
  ActivityIndicator,
} from "react-native";
import { useRouter } from "expo-router";
import { useQuery } from "@tanstack/react-query";
import {
  ArrowRight,
  Target,
  Flame,
  CircleCheckBig,
  Sparkles,
  Dumbbell,
} from "lucide-react-native";

import Header from "@/components/ui/Header";
import ProgressBar from "@/components/ui/ProgressBar";
import Card from "@/components/ui/Card";
import EmptyList from "@/components/ui/EmptyList";
import { GoalService } from "@/services/goal.service";
import { HomeService } from "@/services/home.service";
import { Goal } from "@/types/goal";
import { Colors } from "@/constants/theme";

export default function HomeScreen() {
  const router = useRouter();

  const { data: home } = useQuery({
    queryKey: ["home"],
    queryFn: HomeService.getHome,
  });

  const {
    data: goals = [],
    isLoading,
    refetch,
    isRefetching,
  } = useQuery<Goal[]>({
    queryKey: ["goals"],
    queryFn: GoalService.getGoals,
  });

  const greeting = useMemo(() => {
    const hour = new Date().getHours();
    if (hour < 12) return "Good Morning ☀️";
    if (hour < 17) return "Good Afternoon 🌤";
    return "Good Evening 🌙";
  }, []);

  const activeGoal = goals[0];

  return (
    <View style={styles.root}>
      <FlatList
        data={goals}
        keyExtractor={(item) => item.id}
        showsVerticalScrollIndicator={false}
        contentContainerStyle={styles.container}
        onRefresh={refetch}
        refreshing={isRefetching}
        ListHeaderComponent={
          <>
            <Header title={greeting} subtitle="Small progress every day compounds into something extraordinary." />

            <Pressable
              onPress={() =>
                activeGoal &&
                router.push({ pathname: "/goals/[id]", params: { id: activeGoal.id } })
              }
              disabled={!activeGoal}
            >
              <Card>
                <View style={styles.heroTop}>
                  <View style={styles.heroIcon}>
                    <Target size={24} color="white" />
                  </View>
                  <View style={{ flex: 1 }}>
                    <Text style={styles.heroLabel}>ACTIVE JOURNEY</Text>
                    <Text style={styles.heroTitle}>
                      {activeGoal?.title ?? "Create your first goal"}
                    </Text>
                    <Text numberOfLines={2} style={styles.heroDescription}>
                      {activeGoal?.description ??
                        "Start building your AI-powered roadmap today."}
                    </Text>
                  </View>
                </View>

                <View style={{ marginTop: 18 }}>
                  <View style={styles.progressRow}>
                    <Text style={styles.progressText}>Progress</Text>
                    <Text style={styles.progressPercent}>
                      {activeGoal?.progress ?? 0}%
                    </Text>
                  </View>
                  <ProgressBar progress={activeGoal?.progress ?? 0} />
                </View>

                <View style={{ marginTop: 18 }}>
                  <View style={styles.cta}>
                    <Text style={styles.ctaText}>Continue Journey</Text>
                    <ArrowRight size={18} color="white" />
                  </View>
                </View>
              </Card>
            </Pressable>

            <View style={styles.statsRow}>
              <View style={styles.statCard}>
                <Target size={22} color={Colors.light.primary} />
                <Text style={styles.statValue}>{goals.length}</Text>
                <Text style={styles.statLabel}>Goals</Text>
              </View>
              <View style={styles.statCard}>
                <CircleCheckBig size={22} color={Colors.light.success} />
                <Text style={styles.statValue}>
                  {goals.filter((g) => g.status === "completed").length}
                </Text>
                <Text style={styles.statLabel}>Done</Text>
              </View>
              <View style={styles.statCard}>
                <Flame size={22} color="#F97316" />
                <Text style={styles.statValue}>
                  {home?.user?.current_streak ?? 0}
                </Text>
                <Text style={styles.statLabel}>Streak</Text>
              </View>
            </View>

            <View style={styles.quoteCard}>
              <Sparkles size={20} color={Colors.light.primary} />
              <Text style={styles.quoteTitle}>Daily Motivation</Text>
              <Text style={styles.quoteText}>
                Success isn't built in a day. It's built by showing up every
                single day.
              </Text>
            </View>

            <View style={styles.quickRow}>
              <Pressable
                style={[styles.quickBtn, { backgroundColor: "#EEF2FF" }]}
                onPress={() => router.push("/workout")}
              >
                <Dumbbell size={18} color={Colors.light.primary} />
                <Text style={styles.quickText}>Workout</Text>
              </Pressable>
              <Pressable
                style={[styles.quickBtn, { backgroundColor: "#ECFDF5" }]}
                onPress={() => router.push("/goals")}
              >
                <Target size={18} color={Colors.light.success} />
                <Text style={styles.quickText}>Goals</Text>
              </Pressable>
            </View>

            <Text style={styles.sectionTitle}>Your Goals</Text>
          </>
        }
        renderItem={({ item }) => (
          <Pressable
            onPress={() =>
              router.push({ pathname: "/goals/[id]", params: { id: item.id } })
            }
            style={styles.goalCard}
          >
            <View style={styles.goalHeader}>
              <View style={styles.goalIcon}>
                <Target size={18} color={Colors.light.primary} />
              </View>
              <ArrowRight size={18} color="#94A3B8" />
            </View>
            <Text numberOfLines={1} style={styles.goalTitle}>
              {item.title}
            </Text>
            <Text numberOfLines={2} style={styles.goalDescription}>
              {item.description}
            </Text>
            <View style={{ marginTop: 14 }}>
              <ProgressBar progress={item.progress ?? 0} />
            </View>
            <View style={styles.goalFooter}>
              <Text style={styles.goalStatus}>In Progress</Text>
              <Text style={styles.goalLink}>Open Goal</Text>
            </View>
          </Pressable>
        )}
        ListEmptyComponent={
          isLoading ? (
            <View style={styles.center}>
              <ActivityIndicator size="large" color={Colors.light.primary} />
            </View>
          ) : (
            <EmptyList
              icon="🌱"
              title="No goals yet"
              subtitle="Create your first goal and let AI build a roadmap for you."
              actionLabel="Create Goal"
              onAction={() => router.push("/goals")}
            />
          )
        }
      />
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: Colors.light.background },
  container: { padding: 20, paddingBottom: 100 },
  heroTop: { flexDirection: "row", alignItems: "flex-start", gap: 16 },
  heroIcon: {
    width: 56,
    height: 56,
    borderRadius: 18,
    backgroundColor: Colors.light.primary,
    justifyContent: "center",
    alignItems: "center",
  },
  heroLabel: {
    color: Colors.light.subtitle,
    fontWeight: "700",
    fontSize: 12,
    letterSpacing: 1,
  },
  heroTitle: {
    color: Colors.light.text,
    fontSize: 22,
    fontWeight: "700",
    marginTop: 6,
  },
  heroDescription: {
    color: Colors.light.subtitle,
    marginTop: 8,
    lineHeight: 22,
  },
  progressRow: {
    flexDirection: "row",
    justifyContent: "space-between",
    marginBottom: 10,
  },
  progressText: { color: Colors.light.text, fontWeight: "600" },
  progressPercent: { color: Colors.light.text, fontWeight: "700" },
  cta: {
    backgroundColor: Colors.light.primary,
    borderRadius: 16,
    paddingVertical: 16,
    flexDirection: "row",
    justifyContent: "center",
    alignItems: "center",
    gap: 8,
  },
  ctaText: { color: "white", fontWeight: "700", fontSize: 16 },
  statsRow: {
    flexDirection: "row",
    justifyContent: "space-between",
    marginTop: 16,
  },
  statCard: {
    width: "31%",
    backgroundColor: Colors.light.card,
    borderRadius: 22,
    paddingVertical: 18,
    alignItems: "center",
    shadowColor: "#000",
    shadowOpacity: 0.06,
    shadowRadius: 12,
    shadowOffset: { width: 0, height: 4 },
    elevation: 3,
  },
  statValue: {
    marginTop: 10,
    fontSize: 22,
    fontWeight: "700",
    color: Colors.light.text,
  },
  statLabel: { marginTop: 4, color: Colors.light.subtitle },
  quoteCard: {
    backgroundColor: "#EEF2FF",
    borderRadius: 24,
    padding: 22,
    marginTop: 16,
    marginBottom: 16,
  },
  quoteTitle: {
    marginTop: 10,
    fontWeight: "700",
    fontSize: 18,
    color: Colors.light.text,
  },
  quoteText: {
    marginTop: 8,
    color: Colors.light.subtitle,
    lineHeight: 22,
  },
  quickRow: { flexDirection: "row", gap: 12 },
  quickBtn: {
    flex: 1,
    flexDirection: "row",
    gap: 8,
    alignItems: "center",
    justifyContent: "center",
    paddingVertical: 14,
    borderRadius: 16,
  },
  quickText: { fontWeight: "700", color: Colors.light.text },
  sectionTitle: {
    fontSize: 22,
    fontWeight: "700",
    color: Colors.light.text,
    marginTop: 24,
    marginBottom: 16,
  },
  goalCard: {
    backgroundColor: Colors.light.card,
    borderRadius: 24,
    padding: 20,
    marginBottom: 16,
    shadowColor: "#000",
    shadowOpacity: 0.06,
    shadowRadius: 12,
    shadowOffset: { width: 0, height: 4 },
    elevation: 3,
  },
  goalHeader: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
  },
  goalIcon: {
    width: 42,
    height: 42,
    borderRadius: 14,
    backgroundColor: "#EEF2FF",
    justifyContent: "center",
    alignItems: "center",
  },
  goalTitle: {
    fontSize: 20,
    fontWeight: "700",
    marginTop: 16,
    color: Colors.light.text,
  },
  goalDescription: {
    marginTop: 8,
    color: Colors.light.subtitle,
    lineHeight: 22,
  },
  goalFooter: {
    marginTop: 16,
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
  },
  goalStatus: { color: Colors.light.success, fontWeight: "600" },
  goalLink: { color: Colors.light.primary, fontWeight: "700" },
  center: { paddingVertical: 40, alignItems: "center" },
});
