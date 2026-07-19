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
import { BookOpen, Plus } from "lucide-react-native";

import Screen from "@/components/ui/Screen";
import Card from "@/components/ui/Card";
import Loading from "@/components/ui/Loading";
import { JournalService, JournalEntry } from "@/services/journal.service";
import { Colors } from "@/constants/theme";

const MOODS = ["amazing", "good", "normal", "bad", "terrible"];

export default function JournalScreen() {
  const qc = useQueryClient();
  const [modal, setModal] = useState(false);
  const [title, setTitle] = useState("");
  const [content, setContent] = useState("");
  const [mood, setMood] = useState(MOODS[1]);

  const { data: entries = [], isLoading, refetch, isRefetching } = useQuery({
    queryKey: ["journal"],
    queryFn: JournalService.list,
  });

  const create = useMutation({
    mutationFn: () =>
      JournalService.create({ title: title.trim(), content, mood }),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["journal"] });
      setModal(false);
      setTitle("");
      setContent("");
    },
    onError: (e: any) => Alert.alert("Error", e?.message ?? "Failed"),
  });

  if (isLoading) return <Loading />;

  return (
    <Screen>
      <View style={{ flexDirection: "row", justifyContent: "space-between", alignItems: "center" }}>
        <Text style={{ fontSize: 30, fontWeight: "800", color: Colors.light.text }}>
          📓 Journal
        </Text>
        <Pressable
          onPress={() => setModal(true)}
          style={{ backgroundColor: Colors.light.primary, paddingHorizontal: 14, paddingVertical: 10, borderRadius: 14 }}
        >
          <Plus size={18} color="white" />
        </Pressable>
      </View>

      <FlatList
        data={entries}
        keyExtractor={(i) => i.id}
        showsVerticalScrollIndicator={false}
        contentContainerStyle={{ paddingTop: 16 }}
        refreshControl={<RefreshControl refreshing={isRefetching} onRefresh={refetch} />}
        ListEmptyComponent={
          <Text style={{ textAlign: "center", marginTop: 60, color: Colors.light.subtitle }}>
            No entries yet. Tap + to write one.
          </Text>
        }
        renderItem={({ item }: { item: JournalEntry }) => (
          <Card>
            <View style={{ flexDirection: "row", alignItems: "center", gap: 8 }}>
              <BookOpen size={18} color={Colors.light.primary} />
              <Text style={{ fontSize: 17, fontWeight: "700", color: Colors.light.text, flex: 1 }} numberOfLines={1}>
                {item.title}
              </Text>
              <Text style={{ color: Colors.light.subtitle, textTransform: "capitalize" }}>{item.mood}</Text>
            </View>
            {item.content ? (
              <Text numberOfLines={2} style={{ color: Colors.light.subtitle, marginTop: 6 }}>
                {item.content}
              </Text>
            ) : null}
          </Card>
        )}
      />

      <Modal visible={modal} transparent animationType="slide" onRequestClose={() => setModal(false)}>
        <View style={{ flex: 1, backgroundColor: "rgba(0,0,0,0.4)", justifyContent: "flex-end" }}>
          <View style={{ backgroundColor: Colors.light.background, borderTopLeftRadius: 28, borderTopRightRadius: 28, padding: 24, paddingBottom: 40 }}>
            <Text style={{ fontSize: 22, fontWeight: "800", color: Colors.light.text }}>New Entry</Text>
            <TextInput placeholder="Title" value={title} onChangeText={setTitle} style={inputStyle} />
            <TextInput
              placeholder="How was your day?"
              value={content}
              onChangeText={setContent}
              multiline
              style={[inputStyle, { height: 90, textAlignVertical: "top" }]}
            />
            <Text style={labelStyle}>Mood</Text>
            <View style={{ flexDirection: "row", flexWrap: "wrap" }}>
              {MOODS.map((m) => (
                <Pressable
                  key={m}
                  onPress={() => setMood(m)}
                  style={{
                    paddingHorizontal: 14, paddingVertical: 8, borderRadius: 14,
                    backgroundColor: mood === m ? Colors.light.primary : "#E5E7EB",
                    marginRight: 8, marginTop: 8,
                  }}
                >
                  <Text style={{ color: mood === m ? "white" : Colors.light.subtitle, fontWeight: "600", textTransform: "capitalize" }}>{m}</Text>
                </Pressable>
              ))}
            </View>
            <Pressable
              onPress={() => create.mutate()}
              disabled={create.isPending || !title.trim()}
              style={{ backgroundColor: Colors.light.primary, padding: 16, borderRadius: 16, alignItems: "center", marginTop: 16, opacity: create.isPending ? 0.6 : 1 }}
            >
              {create.isPending ? <ActivityIndicator color="white" /> : <Text style={{ color: "white", fontWeight: "700" }}>Save Entry</Text>}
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
