import { BalooBhaijaan2_800ExtraBold } from '@expo-google-fonts/baloo-bhaijaan-2/800ExtraBold';
import { IBMPlexSansArabic_400Regular } from '@expo-google-fonts/ibm-plex-sans-arabic/400Regular';
import { IBMPlexSansArabic_700Bold } from '@expo-google-fonts/ibm-plex-sans-arabic/700Bold';
import { useFonts } from 'expo-font';
import { StatusBar } from 'expo-status-bar';
import { useMemo, useRef, useState } from 'react';
import {
  ActivityIndicator, Alert, FlatList, I18nManager, Modal, Pressable, RefreshControl, ScrollView, Share,
  StyleSheet, Text, View, useColorScheme, type TextProps,
} from 'react-native';
import { SafeAreaProvider, SafeAreaView, useSafeAreaInsets } from 'react-native-safe-area-context';
import { useAlerts } from './src/alerts';
import { savePicture } from './src/picture';
import type { Day } from './src/parse';
import { SITE, useNews, useSaved, type Kept } from './src/store';

const INK = '#1d1440';
const PURPLE = '#4a2fe0';
const YELLOW = '#ffd23f';
const LIGHT = { bg: '#fff6e6', card: '#ffffff', ink: INK, soft: '#5d5480' };
const DARK = { bg: '#140f2b', card: '#211a45', ink: '#f6f2ff', soft: '#b9b0dc' };

// Arabic reads right to left whatever the phone's language is.
const ROW = I18nManager.isRTL ? 'row' : 'row-reverse';
const RIGHT = I18nManager.isRTL ? 'left' : 'right'; // iOS mirrors textAlign in right-to-left mode
const START = I18nManager.isRTL ? 'flex-start' : 'flex-end';

function T({ style, ...rest }: TextProps) {
  return <Text maxFontSizeMultiplier={1.6} {...rest} style={[s.text, style]} />;
}

export default function App() {
  const [fonts, fontError] = useFonts({ BalooBhaijaan2_800ExtraBold, IBMPlexSansArabic_400Regular, IBMPlexSansArabic_700Bold });
  if (!fonts && !fontError) return <View style={{ flex: 1, backgroundColor: PURPLE }} />;
  return (
    <SafeAreaProvider>
      <StatusBar style="light" />
      <Home />
    </SafeAreaProvider>
  );
}

function Home() {
  const c = useColorScheme() === 'dark' ? DARK : LIGHT;
  const insets = useSafeAreaInsets();
  const { news, loading, failed, refresh } = useNews();
  const { saved, toggle } = useSaved();
  const alerts = useAlerts(news);
  const [tab, setTab] = useState<string | null>(null);
  const [open, setOpen] = useState<Kept | null>(null);
  const list = useRef<FlatList<Kept>>(null);

  const showSaved = tab === 'saved';
  const section = showSaved ? undefined : (news?.sections.find((x) => x.id === tab) ?? news?.sections[0]);
  const stories = useMemo<Kept[]>(
    () => (showSaved ? saved : (section?.stories.map((x) => ({ ...x, color: section.color })) ?? [])),
    [showSaved, saved, section],
  );
  const tabs = [
    ...(news?.sections.map((x) => ({ id: x.id, label: x.label, color: x.color })) ?? []),
    { id: 'saved', label: `🔖 المحفوظات${saved.length ? ` (${saved.length})` : ''}`, color: YELLOW },
  ];
  const pick = (id: string) => {
    setTab(id);
    list.current?.scrollToOffset({ offset: 0, animated: false });
  };

  return (
    <View style={{ flex: 1, backgroundColor: c.bg }}>
      <View style={[s.header, { paddingTop: insets.top + 8 }]}>
        <View style={s.headRow}>
          <T accessibilityRole="header" style={s.logo}>
            شكو <Text style={{ color: YELLOW }}>ماكو؟</Text>
          </T>
          <View style={s.headRight}>
            {loading && news ? <ActivityIndicator color="#fff" /> : null}
            <Pressable
              accessibilityRole="switch"
              accessibilityLabel="تنبيهات الأخبار"
              accessibilityState={{ checked: alerts.on }}
              onPress={alerts.toggle}
              style={[s.tab, { backgroundColor: alerts.on ? '#6ee7a8' : '#ffffff24', borderColor: alerts.on ? INK : '#ffffff55' }]}
            >
              <T style={[s.tabText, { color: alerts.on ? INK : '#fff' }]}>{alerts.on ? '🔔 مفعّلة' : '🔕 التنبيهات'}</T>
            </Pressable>
          </View>
        </View>
        {news?.updated ? <T style={s.updated}>{news.updated}</T> : null}
        <FlatList
          horizontal
          inverted={!I18nManager.isRTL}
          data={tabs}
          keyExtractor={(x) => x.id}
          showsHorizontalScrollIndicator={false}
          contentContainerStyle={s.tabs}
          renderItem={({ item }) => {
            const on = item.id === (showSaved ? 'saved' : section?.id);
            return (
              <Pressable
                accessibilityRole="tab"
                accessibilityState={{ selected: on }}
                onPress={() => pick(item.id)}
                style={[s.tab, { backgroundColor: on ? item.color : '#ffffff24', borderColor: on ? INK : '#ffffff55' }]}
              >
                <T style={[s.tabText, { color: on ? INK : '#fff' }]}>{item.label}</T>
              </Pressable>
            );
          }}
        />
      </View>

      {failed && news ? <T style={s.notice}>لا يوجد اتصال الآن. هذه آخر نسخة محفوظة من الأخبار.</T> : null}

      <FlatList
        ref={list}
        data={stories}
        keyExtractor={(x) => x.id}
        contentContainerStyle={{ padding: 16, paddingBottom: insets.bottom + 8, gap: 16, flexGrow: 1 }}
        refreshControl={<RefreshControl refreshing={false} onRefresh={refresh} tintColor={c.ink} />}
        ListHeaderComponent={section?.days.length ? <Weather days={section.days} c={c} color={section.color} /> : undefined}
        ListEmptyComponent={
          showSaved ? (
            <T style={[s.empty, { color: c.soft }]}>لم تحفظ أي خبر بعد. افتح خبراً واضغط «حفظ» لتقرأه لاحقاً بدون إنترنت.</T>
          ) : news ? undefined : failed && !loading ? (
            <View style={{ alignItems: 'center', gap: 16, paddingTop: 80 }}>
              <T style={[s.empty, { color: c.ink, paddingTop: 0 }]}>تعذر تحميل الأخبار. تأكد من الإنترنت ثم حاول مرة أخرى.</T>
              <Button label="إعادة المحاولة" onPress={refresh} color={YELLOW} />
            </View>
          ) : (
            <ActivityIndicator size="large" color={c.ink} style={{ marginTop: 100 }} />
          )
        }
        ListFooterComponentStyle={{ flexGrow: 1, justifyContent: 'flex-end' }}
        ListFooterComponent={<T style={[s.credit, { color: c.soft }]}>Designed by Mina Jehan</T>}
        renderItem={({ item, index }) => (
          <Pressable
            accessibilityRole="button"
            onPress={() => setOpen(item)}
            style={({ pressed }) => [
              s.card,
              { backgroundColor: c.card, borderColor: c.ink, borderBottomColor: item.color, opacity: pressed ? 0.75 : 1 },
            ]}
          >
            <View style={[s.badge, { backgroundColor: item.color }]}>
              <Text allowFontScaling={false} style={s.badgeText}>{index + 1}</Text>
            </View>
            <T style={[s.title, { color: c.ink }]}>{item.title}</T>
            {item.verse ? <T style={[s.verse, { color: c.ink }]}>{item.verse}</T> : null}
            {item.note || item.ref || item.date ? (
              <T style={{ color: c.soft, fontSize: 14 }}>{item.note ?? item.ref ?? item.date}</T>
            ) : null}
          </Pressable>
        )}
      />

      <Modal visible={!!open} animationType="slide" onRequestClose={() => setOpen(null)}>
        {open ? (
          <SafeAreaProvider>
            <Reader
              story={open}
              c={c}
              saved={saved.some((x) => x.id === open.id)}
              onSave={() => toggle(open)}
              onClose={() => setOpen(null)}
            />
          </SafeAreaProvider>
        ) : null}
      </Modal>
    </View>
  );
}

function Weather({ days, c, color }: { days: Day[]; c: typeof LIGHT; color: string }) {
  return (
    <View style={[s.weather, { backgroundColor: c.card, borderColor: c.ink, borderBottomColor: color }]}>
      {days.map((d) => (
        <View key={d.name} style={s.day}>
          <T style={{ color: c.ink, fontFamily: 'IBMPlexSansArabic_700Bold', flex: 1.2 }}>{d.name}</T>
          <T style={{ color: c.ink, flex: 1.6 }}>{`${d.icon} ${d.sky}`}</T>
          <T style={{ color: c.ink, flex: 1.4, fontSize: 15 }}>{`العظمى ${d.high}`}</T>
          <T style={{ color: c.soft, flex: 1.4, fontSize: 15 }}>{`الصغرى ${d.low}`}</T>
        </View>
      ))}
    </View>
  );
}

function Reader(p: { story: Kept; c: typeof LIGHT; saved: boolean; onSave: () => void; onClose: () => void }) {
  const { story, c } = p;
  const share = () => {
    const message = [`شكو ماكو؟ | ${story.title}`, story.verse, SITE].filter(Boolean).join('\n');
    Share.share({ message }).catch(() => {});
  };
  const [busy, setBusy] = useState(false);
  const picture = async () => {
    if (busy || !story.image) return;
    setBusy(true);
    const [title, text] = await savePicture(story.image);
    setBusy(false);
    Alert.alert(title, text);
  };
  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: c.bg }}>
      <ScrollView contentContainerStyle={{ padding: 20, paddingBottom: 48 }}>
        <T accessibilityRole="header" style={[s.title, { color: c.ink, fontSize: 25, lineHeight: 40 }]}>{story.title}</T>
        {story.note || story.date ? <T style={{ color: c.soft, marginTop: 6 }}>{story.note ?? story.date}</T> : null}
        {story.verse ? <T style={[s.verse, { color: c.ink }]}>{story.verse}</T> : null}
        {story.ref ? <T style={{ color: c.soft }}>{story.ref}</T> : null}
        {story.blocks.map((b, i) =>
          b.kind === 'heading' ? (
            <T key={i} accessibilityRole="header" style={[s.heading, { backgroundColor: story.color }]}>{b.text}</T>
          ) : b.kind === 'item' ? (
            <View key={i} style={s.item}>
              <T style={[s.body, { color: c.ink, minWidth: 22 }]}>{b.mark}</T>
              <T style={[s.body, { color: c.ink, flex: 1 }]}>{b.text}</T>
            </View>
          ) : (
            <T key={i} selectable style={[s.body, { color: c.ink }]}>{b.text}</T>
          ),
        )}
      </ScrollView>
      <View style={[s.bar, { borderTopColor: c.ink }]}>
        <Button label="✕ إغلاق" hint="إغلاق" onPress={p.onClose} color={story.color} />
        <View style={{ flex: 1 }} />
        <Button label={p.saved ? 'محفوظ ✓' : 'حفظ'} onPress={p.onSave} color={p.saved ? '#6ee7a8' : YELLOW} />
        {story.image ? <Button label={busy ? '…' : 'صورة'} hint="حفظ الخبر كصورة" onPress={picture} color="#7fd8ff" /> : null}
        <Button label="مشاركة" onPress={share} color="#b9a6ff" />
      </View>
    </SafeAreaView>
  );
}

function Button({ label, hint, onPress, color }: { label: string; hint?: string; onPress: () => void; color: string }) {
  return (
    <Pressable
      accessibilityRole="button"
      accessibilityLabel={hint ?? label}
      onPress={onPress}
      style={({ pressed }) => [s.button, { backgroundColor: color, opacity: pressed ? 0.7 : 1 }]}
    >
      <T style={s.tabText}>{label}</T>
    </Pressable>
  );
}

const s = StyleSheet.create({
  text: { fontFamily: 'IBMPlexSansArabic_400Regular', fontSize: 16, lineHeight: 27, textAlign: RIGHT, writingDirection: 'rtl' },
  header: { backgroundColor: PURPLE, borderBottomWidth: 5, borderBottomColor: INK },
  headRow: { flexDirection: ROW, alignItems: 'center', justifyContent: 'space-between', paddingHorizontal: 18 },
  headRight: { flexDirection: ROW, alignItems: 'center', gap: 10 },
  logo: { fontFamily: 'BalooBhaijaan2_800ExtraBold', fontSize: 32, lineHeight: 50, color: '#fff' },
  updated: { color: '#ffffffd9', fontSize: 13, lineHeight: 21, paddingHorizontal: 18 },
  tabs: { paddingHorizontal: 12, paddingVertical: 12, gap: 8 },
  tab: { minHeight: 44, justifyContent: 'center', paddingHorizontal: 16, borderRadius: 99, borderWidth: 2 },
  tabText: { fontFamily: 'IBMPlexSansArabic_700Bold', fontSize: 15, lineHeight: 25, color: INK },
  notice: { backgroundColor: YELLOW, color: INK, paddingHorizontal: 18, paddingVertical: 8, fontSize: 14 },
  card: { borderWidth: 2.5, borderBottomWidth: 9, borderRadius: 20, padding: 18, alignItems: START, gap: 8 },
  badge: { width: 36, height: 36, borderRadius: 18, alignItems: 'center', justifyContent: 'center' },
  badgeText: { color: INK, fontWeight: '800', fontSize: 16 },
  title: { fontFamily: 'BalooBhaijaan2_800ExtraBold', fontSize: 20, lineHeight: 33, alignSelf: 'stretch' },
  verse: { fontSize: 21, lineHeight: 44, alignSelf: 'stretch', marginVertical: 8 },
  weather: { borderWidth: 2.5, borderBottomWidth: 9, borderRadius: 20, paddingHorizontal: 16, paddingVertical: 10, marginBottom: 16 },
  day: { flexDirection: ROW, alignItems: 'center', minHeight: 44, gap: 6 },
  empty: { textAlign: 'center', paddingTop: 80, paddingHorizontal: 24 },
  credit: { textAlign: 'center', writingDirection: 'ltr', fontSize: 14, paddingTop: 20 },
  bar: { flexDirection: ROW, alignItems: 'center', gap: 8, paddingHorizontal: 16, paddingTop: 10, paddingBottom: 6, borderTopWidth: 2 },
  button: { minHeight: 44, minWidth: 44, alignItems: 'center', justifyContent: 'center', paddingHorizontal: 14, borderRadius: 99, borderWidth: 2, borderColor: INK },
  heading: { fontFamily: 'BalooBhaijaan2_800ExtraBold', fontSize: 18, lineHeight: 30, color: INK, alignSelf: START, paddingHorizontal: 14, paddingVertical: 2, borderRadius: 10, overflow: 'hidden', marginTop: 24, marginBottom: 8 },
  body: { fontSize: 18, lineHeight: 33 },
  item: { flexDirection: ROW, gap: 6 },
});
