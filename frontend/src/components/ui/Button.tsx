import { Pressable, Text } from "react-native";

interface Props {
  title: string;
  onPress: () => void;
}

export default function Button({
  title,
  onPress,
}: Props) {
  return (
    <Pressable
      onPress={onPress}
      className="bg-indigo-600 h-14 rounded-2xl justify-center items-center active:opacity-80"
    >
      <Text className="text-white text-lg font-semibold">
        {title}
      </Text>
    </Pressable>
  );
}