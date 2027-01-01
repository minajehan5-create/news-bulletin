// The lessons page (assets/page.html, copied from the site by "npm run sync") inside the app, so it works offline.
import { Asset } from 'expo-asset';
import { File, Paths } from 'expo-file-system';
import { StatusBar } from 'expo-status-bar';
import { useCallback, useEffect, useRef, useState } from 'react';
import { ActivityIndicator, Alert, AppState, Linking, Pressable, Share, Text, useColorScheme, View } from 'react-native';
import { SafeAreaProvider, SafeAreaView } from 'react-native-safe-area-context';
import { WebView } from 'react-native-webview';
import { cloud, giveToPage } from './cloud';
import { useReminder } from './Reminder';
import page from './assets/page.html';

// The site's own address: the learner's progress is kept under it. Do not change it, or progress is lost.
const HOME = 'https://learn.shakumaku.org/';
// tells the page that it runs as an app, so it hides the "install me" box
const AS_APP = "Object.defineProperty(navigator,'standalone',{get:function(){return true}});true;";

/** Opens the share sheet with the certificate, where it can be saved to the photos or sent. */
function sharePicture(data: string): void {
  try {
    const file = new File(Paths.cache, 'certificate.png');
    file.create({ overwrite: true });
    file.write(data.slice(data.indexOf(',') + 1), { encoding: 'base64' });
    Share.share({ url: file.uri }).catch(() => {});
  } catch {
    Alert.alert('لم تُفتح الشهادة', 'التقط صورة للشاشة بدلًا منها.');
  }
}

export default function App() {
  const dark = useColorScheme() === 'dark';
  const back = dark ? '#140f2b' : '#fff6e6';
  const [html, setHtml] = useState<string | null>(null);
  const [failed, setFailed] = useState(false);
  const [round, setRound] = useState(0);
  const { label, ask } = useReminder();
  const loaded = useRef<boolean>(false);
  const web = useRef<WebView<{}>>(null);
  const taken = useRef<string | null>(null); // the iCloud copy already added to the page
  const waiting = useRef<boolean>(false); // a newer copy came during a lesson

  const give = useCallback((now: boolean) => {
    if (!cloud || !loaded.current) return;
    const code = cloud.read();
    waiting.current = false;
    web.current?.injectJavaScript(giveToPage(code === taken.current ? null : code, now));
  }, []);
  useEffect(() => {
    const change = cloud?.addListener('onChange', () => give(false));
    const state = AppState.addEventListener('change', (s) => {
      if (s === 'active' && waiting.current) give(true);
    });
    return () => {
      change?.remove();
      state.remove();
    };
  }, [give]);
  // the side menu shows the time of the reminder
  const tellTime = useCallback(() => {
    if (loaded.current) web.current?.injectJavaScript(`window.appReminder&&window.appReminder(${JSON.stringify(label)});true;`);
  }, [label]);
  useEffect(tellTime, [tellTime]);
  const hear = (data: string): void => {
    let m: { save?: string; wait?: boolean; reload?: boolean; remind?: boolean; picture?: string };
    try {
      m = JSON.parse(data);
    } catch {
      return;
    }
    if (typeof m.save === 'string') {
      cloud?.write(m.save);
      taken.current = m.save;
    } else if (typeof m.picture === 'string') sharePicture(m.picture);
    else if (m.remind) ask();
    else if (m.wait) waiting.current = true;
    else if (m.reload) {
      taken.current = cloud?.read() ?? null;
      restart();
    }
  };

  const read = useCallback(async () => {
    setFailed(false);
    try {
      const asset = await Asset.fromModule(page).downloadAsync();
      setHtml(await new File(asset.localUri!).text());
    } catch {
      setFailed(true);
    }
  }, []);
  useEffect(() => void read(), [read]);

  // show the copy inside the app again, instead of asking the network for it
  const restart = (): void => {
    loaded.current = false;
    setRound((n) => n + 1);
  };

  return (
    <SafeAreaProvider>
      <StatusBar style="auto" />
      <SafeAreaView edges={['top', 'left', 'right', 'bottom']} style={{ flex: 1, backgroundColor: back }}>
        {html ? (
          <WebView<{}>
            key={round}
            ref={web}
            onMessage={(e) => hear(e.nativeEvent.data)}
            source={{ html, baseUrl: HOME }}
            originWhitelist={['*']}
            injectedJavaScriptBeforeContentLoaded={AS_APP}
            allowsInlineMediaPlayback
            style={{ backgroundColor: back }}
            onLoadEnd={() => {
              loaded.current = true;
              give(false);
              tellTime();
            }}
            onContentProcessDidTerminate={restart}
            onShouldStartLoadWithRequest={(r): boolean => {
              if (r.isTopFrame === false || r.url.startsWith('about:') || r.url.startsWith('blob:')) return true;
              if (r.url.split('#')[0] === HOME) {
                if (!loaded.current || r.url.includes('#')) return true;
                restart(); // the page asked to reload itself
                return false;
              }
              Linking.openURL(r.url).catch(() => {});
              return false;
            }}
          />
        ) : (
          <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center', gap: 16 }}>
            {failed ? (
              <Pressable accessibilityRole="button" onPress={read} style={{ padding: 16 }}>
                <Text style={{ color: dark ? '#fff' : '#1d1440', fontSize: 18 }}>تعذر فتح الدروس. اضغط للمحاولة مرة أخرى.</Text>
              </Pressable>
            ) : (
              <ActivityIndicator size="large" />
            )}
          </View>
        )}
      </SafeAreaView>
    </SafeAreaProvider>
  );
}
