import { View, StyleSheet } from "react-native";
import { Colors } from "@/constants/theme";

type Props = {
  progress: number;
};

export default function ProgressBar({
  progress,
}: Props) {
  return (
    <View style={styles.bg}>
      <View
        style={[
          styles.fill,
          {
            width: `${Math.min(progress,100)}%`,
          },
        ]}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  bg: {
    height: 10,

    borderRadius: 10,

    backgroundColor: "#ECECEC",

    overflow: "hidden",
  },

  fill: {
    height: "100%",

    backgroundColor: Colors.light.primary,
  },
});