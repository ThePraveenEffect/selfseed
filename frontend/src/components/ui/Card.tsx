import { View, StyleSheet } from "react-native";
import { Colors, Radius, Shadow } from "@/constants/theme";

export default function Card({ children }: any) {
  return <View style={styles.card}>{children}</View>;
}

const styles = StyleSheet.create({
  card: {
    backgroundColor: Colors.light.card,

    borderRadius: Radius.lg,

    padding: 18,

    marginBottom: 16,

    ...Shadow.card,
  },
});