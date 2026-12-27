// A daily reminder to study, planned on the phone itself: no server and no personal data.
import * as Notifications from 'expo-notifications';
import { useEffect, useState } from 'react';
import { Alert, Linking, Pressable, Text } from 'react-native';

const TIMES = [
  { hour: 8, label: '8 صباحاً' },
  { hour: 17, label: '5 مساءً' },
  { hour: 20, label: '8 مساءً' },
];

Notifications.setNotificationHandler({
  handleNotification: async () => ({
    shouldShowBanner: true, shouldShowList: true, shouldPlaySound: false, shouldSetBadge: false,
  }),
});

export function Reminder({ dark }: { dark: boolean }) {
  const [hour, setHour] = useState<number | null>(null);

  useEffect(() => {
    // the phone keeps the plan, so ask it what is set
    Promise.all([Notifications.getAllScheduledNotificationsAsync(), Notifications.getPermissionsAsync()])
      .then(([plans, permission]) => {
        const kept = plans[0]?.content.data?.hour;
        if (permission.granted && typeof kept === 'number') setHour(kept);
      })
      .catch(() => {});
  }, []);

  const set = async (at: number) => {
    try {
      const permission = await Notifications.requestPermissionsAsync();
      if (!permission.granted) {
        Alert.alert('التنبيهات متوقفة', 'اسمح بالتنبيهات من إعدادات الهاتف.', [
          { text: 'لاحقاً', style: 'cancel' },
          { text: 'فتح الإعدادات', onPress: () => Linking.openSettings() },
        ]);
        return;
      }
      await Notifications.cancelAllScheduledNotificationsAsync();
      await Notifications.scheduleNotificationAsync({
        content: { title: 'حان وقت الإنكليزية', body: 'دقائق قليلة اليوم تكفي. هيا نراجع ونتعلم كلمات جديدة.', sound: true, data: { hour: at } },
        trigger: { type: Notifications.SchedulableTriggerInputTypes.DAILY, hour: at, minute: 0 },
      });
      setHour(at);
    } catch {
      Alert.alert('تعذر ضبط التذكير', 'حاول مرة أخرى.');
    }
  };
  const stop = () => {
    Notifications.cancelAllScheduledNotificationsAsync().then(() => setHour(null)).catch(() => {});
  };
  const ask = () =>
    Alert.alert('متى نذكّرك بالدرس؟', undefined, [
      ...TIMES.map((t) => ({ text: t.label, onPress: () => void set(t.hour) })),
      ...(hour === null ? [] : [{ text: 'إيقاف التذكير', style: 'destructive' as const, onPress: stop }]),
      { text: 'إلغاء', style: 'cancel' as const },
    ]);

  const label = TIMES.find((t) => t.hour === hour)?.label;
  return (
    <Pressable
      accessibilityRole="button"
      onPress={ask}
      style={({ pressed }) => ({
        minHeight: 48, justifyContent: 'center', borderTopWidth: 2, borderTopColor: dark ? '#f6f2ff' : '#1d1440', opacity: pressed ? 0.6 : 1,
      })}
    >
      <Text maxFontSizeMultiplier={1.5} style={{ textAlign: 'center', writingDirection: 'rtl', fontSize: 16, fontWeight: '700', color: dark ? '#f6f2ff' : '#1d1440' }}>
        {label ? `🔔 التذكير اليومي: ${label}` : '🔕 ذكّرني بالدرس كل يوم'}
      </Text>
    </Pressable>
  );
}
