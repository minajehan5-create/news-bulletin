import AsyncStorage from '@react-native-async-storage/async-storage';
import { useCallback, useEffect, useRef, useState } from 'react';
import { AppState } from 'react-native';
import { remind } from './alerts';
import { parse, type News, type Story } from './parse';

export const SITE = 'https://shakumaku.org/';
const NEWS = 'news.v1';
const SAVED = 'saved.v1';
const STALE = 15 * 60 * 1000;

export type Kept = Story & { color: string };

export async function read<T>(key: string): Promise<T | null> {
  try {
    const raw = await AsyncStorage.getItem(key);
    return raw ? (JSON.parse(raw) as T) : null;
  } catch {
    return null;
  }
}
export const write = (key: string, value: unknown) => AsyncStorage.setItem(key, JSON.stringify(value)).catch(() => {});

export async function load(): Promise<News> {
  const stop = new AbortController();
  const timer = setTimeout(() => stop.abort(), 30000);
  try {
    const res = await fetch(SITE, { signal: stop.signal });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const fresh = parse(await res.text());
    await write(NEWS, fresh);
    await remind(fresh).catch(() => {});
    return fresh;
  } finally {
    clearTimeout(timer);
  }
}

export function useNews() {
  const [news, setNews] = useState<News | null>(null);
  const [loading, setLoading] = useState(true);
  const [failed, setFailed] = useState(false);
  const busy = useRef(false);
  const at = useRef(0);

  const refresh = useCallback(async () => {
    if (busy.current) return;
    busy.current = true;
    setLoading(true);
    try {
      setNews(await load());
      setFailed(false);
      at.current = Date.now();
    } catch {
      setFailed(true);
    } finally {
      busy.current = false;
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    // show the last copy at once, then ask for a newer one
    read<News>(NEWS).then((old) => {
      if (old) setNews((now) => now ?? old);
      refresh();
    });
    const sub = AppState.addEventListener('change', (state) => {
      if (state === 'active' && Date.now() - at.current > STALE) refresh();
    });
    return () => sub.remove();
  }, [refresh]);

  return { news, loading, failed, refresh };
}

export function useSaved() {
  const [saved, setSaved] = useState<Kept[]>([]);
  const ready = useRef(false);
  useEffect(() => {
    read<Kept[]>(SAVED).then((old) => {
      if (old) setSaved((now) => [...now, ...old.filter((o) => !now.some((n) => n.id === o.id))]);
      ready.current = true;
    });
  }, []);
  const toggle = useCallback((story: Kept) => {
    setSaved((now) => (now.some((s) => s.id === story.id) ? now.filter((s) => s.id !== story.id) : [story, ...now]));
  }, []);
  useEffect(() => {
    if (ready.current) write(SAVED, saved);
  }, [saved]);
  return { saved, toggle };
}
