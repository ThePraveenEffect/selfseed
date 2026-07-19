import { View, Text, StyleSheet } from "react-native";
import { Colors } from "@/constants/theme";

type Props = {
  title: string;
  subtitle?: string;
};

export default function Header({ title, subtitle }: Props) {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>{title}</Text>

      {subtitle && (
        <Text style={styles.subtitle}>
          {subtitle}
        </Text>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    marginBottom: 24,
  },

  title: {
    fontSize: 30,
    fontWeight: "800",
    color: Colors.light.text,
  },

  subtitle: {
    marginTop: 6,
    color: Colors.light.subtitle,
    fontSize: 15,
  },
});