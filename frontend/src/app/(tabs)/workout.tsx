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
import { Dumbbell, Plus } from "lucide-react-native";

import Screen from "@/components/ui/Screen";
import Card from "@/components/ui/Card";
import Loading from "@/components/ui/Loading";
import { WorkoutService, Workout } from "@/services/workout.service";
import { Colors } from "@/constants/theme";

const DIFFICULTIES = ["beginner", "intermediate", "advanced"];

export default function WorkoutScreen() {
  const qc = useQueryClient();
  const [modal, setModal] = useState(false);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [difficulty, setDifficulty] = useState(DIFFICULTIES[0]);

  const { data: workouts = [], isLoading, refetch, isRefetching } = useQuery({
    queryKey: ["workouts"],
    queryFn: WorkoutService.list,
  });

  const create = useMutation({
    mutationFn: () =>
      WorkoutService.create({
        title: title.trim(),
        description,
        difficulty,
        estimated_minutes: 20,
      }),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["workouts"] });
      setModal(false);
      setTitle("");
      setDescription("");
    },
    onError: (e: any) => Alert.alert("Error", e?.message ?? "Failed"),
  });

  if (isLoading) return <Loading />;

  return (
    <Screen>
      <View style={{ flexDirection: "row", justifyContent: "space-between", alignItems: "center" }}>
        <Text style={{ fontSize: 30, fontWeight: "800", color: Colors.light.text }}>
          🏋️ Workouts
        </Text>
        <Pressable
          onPress={() => setModal(true)}
          style={{ backgroundColor: Colors.light.primary, paddingHorizontal: 14, paddingVertical: 10, borderRadius: 14 }}
        >
          <Plus size={18} color="white" />
        </Pressable>
      </View>

      <FlatList
        data={workouts}
        keyExtractor={(i) => i.id}
        showsVerticalScrollIndicator={false}
        contentContainerStyle={{ paddingTop: 16 }}
        refreshControl={<RefreshControl refreshing={isRefetching} onRefresh={refetch} />}
        ListEmptyComponent={
          <View style={{ alignItems: "center", marginTop: 60 }}>
            <Dumbbell size={40} color={Colors.light.subtitle} />
            <Text style={{ textAlign: "center", marginTop: 12, color: Colors.light.subtitle }}>
              No workouts yet. Tap + to add a routine.
            </Text>
          </View>
        }
        renderItem={({ item }: { item: Workout }) => (
          <Card>
            <View style={{ flexDirection: "row", alignItems: "center", gap: 12 }}>
              <Dumbbell size={20} color={Colors.light.primary} />
              <View style={{ flex: 1 }}>
                <Text style={{ fontSize: 17, fontWeight: "700", color: Colors.light.text }}>{item.title}</Text>
                {item.description ? (
                  <Text numberOfLines={1} style={{ color: Colors.light.subtitle }}>{item.description}</Text>
                ) : null}
              </View>
              <Text style={{ color: Colors.light.subtitle, textTransform: "capitalize" }}>{item.difficulty}</Text>
            </View>
          </Card>
        )}
      />

      <Modal visible={modal} transparent animationType="slide" onRequestClose={() => setModal(false)}>
        <View style={{ flex: 1, backgroundColor: "rgba(0,0,0,0.4)", justifyContent: "flex-end" }}>
          <View style={{ backgroundColor: Colors.light.background, borderTopLeftRadius: 28, borderTopRightRadius: 28, padding: 24, paddingBottom: 40 }}>
            <Text style={{ fontSize: 22, fontWeight: "800", color: Colors.light.text }}>New Workout</Text>
            <TextInput placeholder="Workout title" value={title} onChangeText={setTitle} style={inputStyle} />
            <TextInput placeholder="Description (optional)" value={description} onChangeText={setDescription} style={[inputStyle, { height: 70, textAlignVertical: "top" }]} />
            <Text style={labelStyle}>Difficulty</Text>
            <View style={{ flexDirection: "row", flexWrap: "wrap" }}>
              {DIFFICULTIES.map((d) => (
                <Pressable
                  key={d}
                  onPress={() => setDifficulty(d)}
                  style={{ paddingHorizontal: 14, paddingVertical: 8, borderRadius: 14, backgroundColor: difficulty === d ? Colors.light.primary : "#E5E7EB", marginRight: 8, marginTop: 8 }}
                >
                  <Text style={{ color: difficulty === d ? "white" : Colors.light.subtitle, fontWeight: "600", textTransform: "capitalize" }}>{d}</Text>
                </Pressable>
              ))}
            </View>
            <Pressable
              onPress={() => create.mutate()}
              disabled={create.isPending || !title.trim()}
              style={{ backgroundColor: Colors.light.primary, padding: 16, borderRadius: 16, alignItems: "center", marginTop: 16, opacity: create.isPending ? 0.6 : 1 }}
            >
              {create.isPending ? <ActivityIndicator color="white" /> : <Text style={{ color: "white", fontWeight: "700" }}>Add Workout</Text>}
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
