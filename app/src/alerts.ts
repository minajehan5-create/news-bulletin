// Two quiet reminders a day, planned on the phone itself: no server and no personal data.
import AsyncStorage from '@react-native-async-storage/async-storage';
import * as Notifications from 'expo-notifications';
import { useCallback, useEffect, useState } from 'react';
import { Alert, Linking } from 'react-native';
import type { News } from './parse';
import { slots } from './slots';

const KEY = 'alerts.v1';

Notifications.setNotificationHandler({
  handleNotification: async () => ({
    shouldShowBanner: true, shouldShowList: true, shouldPlaySound: false, shouldSetBadge: false,
  }),
});

const enabled = async () => (await AsyncStorage.getItem(KEY)) === 'on';

let last: Promise<void> = Promise.resolve();
/** Replaces the planned reminders. One run at a time, so two refreshes cannot plan them twice. */
export function remind(news: News | null): Promise<void> {
  last = last.catch(() => {}).then(async () => {
    if (!(await enabled())) return;
    await Notifications.cancelAllScheduledNotificationsAsync();
    for (const slot of slots(new Date(), news)) {
      await Notifications.scheduleNotificationAsync({
        content: { title: 'شكو ماكو؟', body: slot.body, sound: true },
        trigger: { type: Notifications.SchedulableTriggerInputTypes.DATE, date: slot.date },
      });
    }
  });
  return last;
}

export function useAlerts(news: News | null) {
  const [on, setOn] = useState(false);
  useEffect(() => {
    // the permission may have been taken back in the phone's settings
    Promise.all([enabled(), Notifications.getPermissionsAsync()])
      .then(([wanted, permission]) => setOn(wanted && permission.granted))
      .catch(() => {});
  }, []);

  const toggle = useCallback(async () => {
    try {
      if (on) {
        await AsyncStorage.setItem(KEY, 'off');
        await last.catch(() => {});
        await Notifications.cancelAllScheduledNotificationsAsync();
        setOn(false);
        return;
      }
      const permission = await Notifications.requestPermissionsAsync();
      if (!permission.granted) {
        Alert.alert('التنبيهات متوقفة', 'اسمح بالتنبيهات من إعدادات الهاتف.', [
          { text: 'لاحقاً', style: 'cancel' },
          { text: 'فتح الإعدادات', onPress: () => Linking.openSettings() },
        ]);
        return;
      }
      await AsyncStorage.setItem(KEY, 'on');
      await remind(news);
      setOn(true);
      Alert.alert('تم تفعيل التنبيهات', 'سيصلك تنبيهان في اليوم: 9 صباحاً و8 مساءً.');
    } catch {
      Alert.alert('تعذر تغيير التنبيهات', 'حاول مرة أخرى.');
    }
  }, [on, news]);

  return { on, toggle };
}
