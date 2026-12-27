import type { News } from './parse';

const HOURS = [9, 20];
const DAYS = 14;
const FRESH = 6 * 60 * 60 * 1000;

/** The next reminders. Only one that is due soon names a story, so nobody is told old news. */
export function slots(now: Date, news: News | null): { date: Date; body: string }[] {
  const top = news?.sections.find((s) => s.id === 'iraq')?.stories[0]?.title;
  const out: { date: Date; body: string }[] = [];
  for (let day = 0; day < DAYS; day++) {
    for (const hour of HOURS) {
      const date = new Date(now.getFullYear(), now.getMonth(), now.getDate() + day, hour);
      const wait = date.getTime() - now.getTime();
      if (wait < 60000) continue;
      const general = hour < 12 ? 'صباح الخير. أخبار اليوم وطقس بغداد جاهزة للقراءة.' : 'اقرأ أهم أخبار اليوم بلغة بسيطة.';
      out.push({ date, body: top && wait <= FRESH ? top : general });
    }
  }
  return out;
}
