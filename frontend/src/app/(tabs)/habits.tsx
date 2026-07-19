import { useState } from "react";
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
  StyleSheet,
} from "react-native";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { Check, Plus } from "lucide-react-native";

import Screen from "@/components/ui/Screen";
import Card from "@/components/ui/Card";
import Loading from "@/components/ui/Loading";
import { HabitService, Habit } from "@/services/habit.service";
import { Colors } from "@/constants/theme";

const CATEGORIES = ["health", "productivity", "fitness"];

export default function HabitsScreen() {
  const qc = useQueryClient();
  const [modal, setModal] = useState(false);
  const [title, setTitle] = useState("");
  const [category, setCategory] = useState(CATEGORIES[0]);

  const { data: habits = [], isLoading, refetch, isRefetching } = useQuery({
    queryKey: ["habits"],
    queryFn: HabitService.list,
  });

  const create = useMutation({
    mutationFn: () =>
      HabitService.create({
        title: title.trim(),
        category,
        frequency: "daily",
        target_count: 1,
      }),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["habits"] });
      setModal(false);
      setTitle("");
    },
    onError: (e: any) => Alert.alert("Error", e?.message ?? "Failed"),
  });

  const toggle = useMutation({
    mutationFn: (h: Habit) =>
      HabitService.update(h.id, { active: !h.active }),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["habits"] }),
  });

  if (isLoading) return <Loading />;

  return (
    <Screen>
      <View style={{ flexDirection: "row", justifyContent: "space-between", alignItems: "center" }}>
        <Text style={{ fontSize: 30, fontWeight: "800", color: Colors.light.text }}>
          ✅ Habits
        </Text>
        <Pressable
          onPress={() => setModal(true)}
          style={{ backgroundColor: Colors.light.primary, paddingHorizontal: 14, paddingVertical: 10, borderRadius: 14 }}
        >
          <Plus size={18} color="white" />
        </Pressable>
      </View>

      <FlatList
        data={habits}
        keyExtractor={(i) => i.id}
        showsVerticalScrollIndicator={false}
        contentContainerStyle={{ paddingTop: 16 }}
        refreshControl={<RefreshControl refreshing={isRefetching} onRefresh={refetch} />}
        ListEmptyComponent={
          <Text style={{ textAlign: "center", marginTop: 60, color: Colors.light.subtitle }}>
            No habits yet. Tap + to add one.
          </Text>
        }
        renderItem={({ item }) => (
          <Pressable onPress={() => toggle.mutate(item)}>
            <Card>
              <View style={{ flexDirection: "row", alignItems: "center", gap: 12 }}>
                <View
                  style={{
                    width: 28, height: 28, borderRadius: 14,
                    backgroundColor: item.active ? Colors.light.success : "#E5E7EB",
                    alignItems: "center", justifyContent: "center",
                  }}
                >
                  {item.active ? <Check size={16} color="white" /> : null}
                </View>
                <View style={{ flex: 1 }}>
                  <Text style={{ fontSize: 17, fontWeight: "700", color: Colors.light.text }}>
                    {item.title}
                  </Text>
                  <Text style={{ color: Colors.light.subtitle, textTransform: "capitalize" }}>
                    {item.category} · {item.frequency}
                  </Text>
                </View>
              </View>
            </Card>
          </Pressable>
        )}
      />

      <Modal visible={modal} transparent animationType="slide" onRequestClose={() => setModal(false)}>
        <View style={{ flex: 1, backgroundColor: "rgba(0,0,0,0.4)", justifyContent: "flex-end" }}>
          <View style={{ backgroundColor: Colors.light.background, borderTopLeftRadius: 28, borderTopRightRadius: 28, padding: 24, paddingBottom: 40 }}>
            <Text style={{ fontSize: 22, fontWeight: "800", color: Colors.light.text }}>New Habit</Text>
            <TextInput
              placeholder="Habit title"
              value={title}
              onChangeText={setTitle}
              style={inputStyle}
            />
            <Text style={labelStyle}>Category</Text>
            <View style={{ flexDirection: "row", flexWrap: "wrap" }}>
              {CATEGORIES.map((c) => (
                <Pressable
                  key={c}
                  onPress={() => setCategory(c)}
                  style={{
                    paddingHorizontal: 14, paddingVertical: 8, borderRadius: 14,
                    backgroundColor: category === c ? Colors.light.primary : "#E5E7EB",
                    marginRight: 8, marginTop: 8,
                  }}
                >
                  <Text style={{ color: category === c ? "white" : Colors.light.subtitle, fontWeight: "600", textTransform: "capitalize" }}>{c}</Text>
                </Pressable>
              ))}
            </View>
            <Pressable
              onPress={() => create.mutate()}
              disabled={create.isPending || !title.trim()}
              style={{ backgroundColor: Colors.light.primary, padding: 16, borderRadius: 16, alignItems: "center", marginTop: 16, opacity: create.isPending ? 0.6 : 1 }}
            >
              {create.isPending ? <ActivityIndicator color="white" /> : <Text style={{ color: "white", fontWeight: "700" }}>Add Habit</Text>}
            </Pressable>
            <Pressable onPress={() => setModal(false)} style={{ alignItems: "center", marginTop: 12 }}>
              <Text style={{ color: Colors.light.subtitle }}>Cancel</Text>
            </Pressable>
          </View>
        </View>
      </Modal>
    </Screen>
  );
}

const inputStyle = StyleSheet.create({ base: { backgroundColor: Colors.light.card, borderRadius: 14, padding: 14, marginTop: 14, fontSize: 16, color: Colors.light.text, borderWidth: 1, borderColor: Colors.light.border } }).base;
const labelStyle = StyleSheet.create({ base: { marginTop: 16, fontWeight: "700", color: Colors.light.text } }).base;
