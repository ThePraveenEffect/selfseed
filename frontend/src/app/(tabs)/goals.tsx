import { useCallback, useState } from "react";
import {
  FlatList,
  Pressable,
  RefreshControl,
  Text,
  TextInput,
  View,
  Modal,
  ActivityIndicator,
  Alert,
} from "react-native";
import { router } from "expo-router";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import Screen from "@/components/ui/Screen";
import Card from "@/components/ui/Card";
import Loading from "@/components/ui/Loading";
import { GoalService } from "@/services/goal.service";
import { Colors } from "@/constants/theme";

const CATEGORIES = ["career", "fitness", "health", "learning", "finance", "personal"];
const PRIORITIES = ["low", "medium", "high"];

export default function GoalsScreen() {
  const queryClient = useQueryClient();
  const [modalVisible, setModalVisible] = useState(false);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [category, setCategory] = useState(CATEGORIES[0]);
  const [priority, setPriority] = useState(PRIORITIES[1]);

  const { data: goals = [], isLoading, refetch, isRefetching } = useQuery({
    queryKey: ["goals"],
    queryFn: GoalService.getGoals,
  });

  const createMutation = useMutation({
    mutationFn: (payload: any) => GoalService.createGoal(payload),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["goals"] });
      setModalVisible(false);
      setTitle("");
      setDescription("");
      Alert.alert("Goal created", "Your AI roadmap is being generated.");
    },
    onError: (e: any) => {
      Alert.alert("Failed to create goal", e?.message ?? "Unknown error");
    },
  });

  const onCreate = useCallback(() => {
    if (!title.trim()) {
      Alert.alert("Title required", "Please enter a goal title.");
      return;
    }
    createMutation.mutate({
      title: title.trim(),
      description: description.trim() || undefined,
      category,
      priority,
      status: "active",
    });
  }, [title, description, category, priority]);

  if (isLoading) return <Loading />;

  return (
    <Screen>
      <View
        style={{
          flexDirection: "row",
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <Text style={{ fontSize: 30, fontWeight: "700", color: Colors.light.text }}>
          🌱 Your Goals
        </Text>
        <Pressable
          onPress={() => setModalVisible(true)}
          style={{
            backgroundColor: Colors.light.primary,
            paddingHorizontal: 16,
            paddingVertical: 10,
            borderRadius: 14,
          }}
        >
          <Text style={{ color: "white", fontWeight: "700" }}>+ New</Text>
        </Pressable>
      </View>

      <FlatList
        data={goals}
        keyExtractor={(item) => item.id}
        showsVerticalScrollIndicator={false}
        contentContainerStyle={{ paddingTop: 16 }}
        refreshControl={
          <RefreshControl refreshing={isRefetching} onRefresh={refetch} />
        }
        ListEmptyComponent={
          <View style={{ alignItems: "center", marginTop: 60 }}>
            <Text style={{ fontSize: 18, fontWeight: "600", color: Colors.light.text }}>
              No goals yet 🚀
            </Text>
            <Text style={{ color: Colors.light.subtitle, marginTop: 8 }}>
              Create your first goal to begin your SelfSeed journey.
            </Text>
          </View>
        }
        renderItem={({ item }) => (
          <Pressable
            onPress={() => router.push(`/goals/${item.id}`)}
          >
            <Card>
              <Text style={{ fontSize: 20, fontWeight: "700", color: Colors.light.text }}>
                {item.title}
              </Text>
              {item.description ? (
                <Text numberOfLines={2} style={{ color: Colors.light.subtitle, marginTop: 6 }}>
                  {item.description}
                </Text>
              ) : null}
              <View
                style={{
                  marginTop: 12,
                  flexDirection: "row",
                  gap: 8,
                }}
              >
                <Tag label={item.category} color={Colors.light.primary} />
                <Tag label={item.status} color={Colors.light.success} />
              </View>
            </Card>
          </Pressable>
        )}
      />

      <Modal
        visible={modalVisible}
        animationType="slide"
        transparent
        onRequestClose={() => setModalVisible(false)}
      >
        <View
          style={{
            flex: 1,
            backgroundColor: "rgba(0,0,0,0.4)",
            justifyContent: "flex-end",
          }}
        >
          <View
            style={{
              backgroundColor: Colors.light.background,
              borderTopLeftRadius: 28,
              borderTopRightRadius: 28,
              padding: 24,
              paddingBottom: 40,
            }}
          >
            <Text style={{ fontSize: 22, fontWeight: "700", color: Colors.light.text }}>
              New Goal
            </Text>

            <TextInput
              placeholder="Goal title"
              value={title}
              onChangeText={setTitle}
              style={inputStyle}
            />
            <TextInput
              placeholder="Description (optional)"
              value={description}
              onChangeText={setDescription}
              multiline
              style={[inputStyle, { height: 80, textAlignVertical: "top" }]}
            />

            <Text style={labelStyle}>Category</Text>
            <View style={chipRow}>
              {CATEGORIES.map((c) => (
                <Chip
                  key={c}
                  label={c}
                  active={category === c}
                  onPress={() => setCategory(c)}
                />
              ))}
            </View>

            <Text style={labelStyle}>Priority</Text>
            <View style={chipRow}>
              {PRIORITIES.map((p) => (
                <Chip
                  key={p}
                  label={p}
                  active={priority === p}
                  onPress={() => setPriority(p)}
                />
              ))}
            </View>

            <Pressable
              onPress={onCreate}
              disabled={createMutation.isPending}
              style={{
                backgroundColor: Colors.light.primary,
                padding: 16,
                borderRadius: 16,
                alignItems: "center",
                marginTop: 16,
                opacity: createMutation.isPending ? 0.6 : 1,
              }}
            >
              {createMutation.isPending ? (
                <ActivityIndicator color="white" />
              ) : (
                <Text style={{ color: "white", fontWeight: "700" }}>
                  Create Goal
                </Text>
              )}
            </Pressable>
            <Pressable
              onPress={() => setModalVisible(false)}
              style={{ alignItems: "center", marginTop: 12 }}
            >
              <Text style={{ color: Colors.light.subtitle }}>Cancel</Text>
            </Pressable>
          </View>
        </View>
      </Modal>
    </Screen>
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
      <Text style={{ color, fontWeight: "600", fontSize: 12, textTransform: "capitalize" }}>
        {label}
      </Text>
    </View>
  );
}

function Chip({
  label,
  active,
  onPress,
}: {
  label: string;
  active: boolean;
  onPress: () => void;
}) {
  return (
    <Pressable
      onPress={onPress}
      style={{
        paddingHorizontal: 14,
        paddingVertical: 8,
        borderRadius: 14,
        backgroundColor: active ? Colors.light.primary : "#E5E7EB",
        marginRight: 8,
        marginBottom: 8,
      }}
    >
      <Text
        style={{
          color: active ? "white" : Colors.light.subtitle,
          fontWeight: "600",
          textTransform: "capitalize",
        }}
      >
        {label}
      </Text>
    </Pressable>
  );
}

const inputStyle = {
  backgroundColor: Colors.light.card,
  borderRadius: 14,
  padding: 14,
  marginTop: 14,
  fontSize: 16,
  color: Colors.light.text,
  borderWidth: 1,
  borderColor: Colors.light.border,
} as const;

const labelStyle = {
  marginTop: 16,
  fontWeight: "700",
  color: Colors.light.text,
} as const;

const chipRow = { flexDirection: "row", flexWrap: "wrap" } as const;
