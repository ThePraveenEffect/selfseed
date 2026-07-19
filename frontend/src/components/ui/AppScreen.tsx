// src/components/ui/AppScreen.tsx

import { SafeAreaView } from "react-native-safe-area-context";
import { ScrollView } from "react-native";

export default function AppScreen({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <SafeAreaView
      style={{
        flex: 1,
        backgroundColor: "#F6F8FB",
      }}
    >
      <ScrollView
        showsVerticalScrollIndicator={false}
        contentContainerStyle={{
          padding: 20,
          paddingBottom: 100,
        }}
      >
        {children}
      </ScrollView>
    </SafeAreaView>
  );
}