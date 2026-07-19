import { Tabs } from 'expo-router';
import { Dumbbell, House, Target, Trophy, User, CheckSquare, BookOpen } from 'lucide-react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';

export default function TabLayout() {
  const insets = useSafeAreaInsets();

  return (
    <Tabs
      screenOptions={{
        headerShown: false,
        tabBarActiveTintColor: '#4F46E5',
        tabBarInactiveTintColor: '#9CA3AF',
        tabBarStyle: {
          height: 70 + insets.bottom,
          paddingBottom: insets.bottom,
          paddingTop: 10,
          borderTopWidth: 0,
          elevation: 15,
        },
      }}
    >
      <Tabs.Screen
        name="index"
        options={{
          title: 'Home',
          tabBarIcon: ({ color, size }) => <House color={color} size={size} />,
        }}
      />
      <Tabs.Screen
        name="goals"
        options={{
          title: 'Goals',
          tabBarIcon: ({ color, size }) => <Target color={color} size={size} />,
        }}
      />
        <Tabs.Screen
    name="habits"
    options={{
        title: "Habits",
        tabBarIcon: ({ color, size }) => (
        <CheckSquare color={color} size={size}  />
        ),
    }}
    />
        <Tabs.Screen
    name="journal"
    options={{
        title: "Journal",
        tabBarIcon: ({ color, size }) => (
        <BookOpen color={color} size={size}  />
        ),
    }}
    />
      <Tabs.Screen
    name="workout"
    options={{
        title: "Workout",
        tabBarIcon: ({ color, size }) => (
        <Dumbbell color={color} size={size}  />
        ),
    }}
    />
      <Tabs.Screen
        name="profile"
        options={{
          title: 'Profile',
          tabBarIcon: ({ color, size }) => <User color={color} size={size} />,
        }}
      />
    </Tabs>
  );
}
