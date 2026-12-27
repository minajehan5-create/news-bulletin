// Turns the public page (https://shakumaku.org) into data for the app.
// Only today's stories are read; the archive of earlier days is skipped.

export type Block = { kind: 'heading' | 'text' | 'item'; text: string; mark?: string };
export type Story = {
  id: string;
  title: string;
  note?: string; // cooking time
  verse?: string;
  ref?: string;
  date?: string;
  image?: string; // the site's ready picture of the story
  blocks: Block[];
};
export type Day = { name: string; icon: string; now: string; sky: string; high: string; low: string };
export type Section = { id: string; title: string; label: string; color: string; days: Day[]; stories: Story[] };
export type News = { updated: string; sections: Section[] };

const NAMED: Record<string, string> = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ' };

export function plain(html: string): string {
  return html
    .replace(/<br\s*\/?>/g, '\n')
    .replace(/<[^>]*>/g, '')
    .replace(/&(#x[0-9a-f]+|#\d+|[a-z]+);/gi, (all, code: string) => {
      if (code[0] !== '#') return NAMED[code.toLowerCase()] ?? all;
      const n = /^#x/i.test(code) ? parseInt(code.slice(2), 16) : parseInt(code.slice(1), 10);
      return n > 0 && n <= 0x10ffff ? String.fromCodePoint(n) : '';
    })
    .replace(/[ \t\r\n]+/g, ' ')
    .trim();
}

const first = (html: string, re: RegExp) => {
  const m = re.exec(html);
  return m ? plain(m[1]) : undefined;
};

function story(html: string, section: string): Story | null {
  const title = first(html, /<h4[^>]*>([\s\S]*?)<\/h4>/);
  if (!title) return null;
  const at = html.indexOf('<div class="pop">');
  let body = at < 0 ? '' : html.slice(at);
  const end = body.search(/<div class="share">|<\/details>/);
  if (end >= 0) body = body.slice(0, end);

  const blocks: Block[] = [];
  let ordered = false;
  let n = 0;
  const re = /<(ol|ul)\b[^>]*>|<(h5|p|li)\b([^>]*)>([\s\S]*?)<\/\2>/g;
  for (let m = re.exec(body); m; m = re.exec(body)) {
    if (m[1]) {
      ordered = m[1] === 'ol';
      n = 0;
      continue;
    }
    if (/class="(ayah|ref|when)"/.test(m[3])) continue;
    const text = plain(m[4]);
    if (!text) continue;
    if (m[2] === 'h5') blocks.push({ kind: 'heading', text });
    else if (m[2] === 'p') blocks.push({ kind: 'text', text });
    else blocks.push({ kind: 'item', text, mark: ordered ? `${++n}.` : '•' });
  }
  return {
    id: `${section}:${title}`,
    title,
    note: first(html, /<p class="when">([\s\S]*?)<\/p>/),
    verse: first(html, /<p class="ayah">([\s\S]*?)<\/p>/),
    ref: first(html, /<p class="ref">([\s\S]*?)<\/p>/),
    date: first(html, /<span class="d">([\s\S]*?)<\/span>/),
    image: /<a class="im" href="(img\/[\w-]+\.png)"/.exec(html)?.[1],
    blocks,
  };
}

function days(html: string): Day[] {
  const list = /<ul class="wx">([\s\S]*?)<\/ul>/.exec(html);
  if (!list) return [];
  return (list[1].match(/<li>[\s\S]*?<\/li>/g) ?? []).map((li) => {
    const now = first(li, /<strong>([\s\S]*?)<\/strong>/) ?? '';
    const spans = (li.match(/<span>[\s\S]*?<\/span>/g) ?? []).map(plain);
    const degrees = (word: string) => spans.find((s) => s.startsWith(word))?.replace(word, '').trim() ?? '';
    return {
      name: first(li, /<b>([\s\S]*?)<\/b>/) ?? '',
      icon: now.split(' ')[0] ?? '',
      now: now.split(' ').slice(1).join(' '),
      sky: spans[0] ?? '',
      high: degrees('العظمى'),
      low: degrees('الصغرى'),
    };
  });
}

export function parse(page: string): News {
  const colors: Record<string, string> = {};
  for (const m of page.matchAll(/\.([a-z]+)\{--c:(#[0-9a-f]{6})\}/g)) colors[m[1]] = m[2];
  const labels: Record<string, string> = {};
  for (const m of page.matchAll(/<a class="[a-z]+" href="#([a-z]+)">([\s\S]*?)<\/a>/g)) labels[m[1]] = plain(m[2]);

  const start = page.indexOf('<main');
  const old = page.indexOf('<summary>الأيام السابقة</summary>');
  const today = page
    .slice(start < 0 ? 0 : start, old < 0 ? undefined : old)
    .replace(/<svg[\s\S]*?<\/svg>/g, '')
    .replace(/<style[\s\S]*?<\/style>/g, '');

  const heads = [...today.matchAll(/<h3 id="([a-z]+)"[^>]*>([\s\S]*?)<\/h3>/g)];
  const sections = heads.map((h, i): Section => {
    const html = today.slice(h.index, heads[i + 1]?.index);
    const seen = new Set<string>();
    const stories = (html.match(/<article\b[\s\S]*?<\/article>/g) ?? [])
      .map((a) => story(a, h[1]))
      .filter((s): s is Story => !!s && !seen.has(s.id) && !!seen.add(s.id));
    const title = plain(h[2]);
    return { id: h[1], title, label: labels[h[1]] ?? title, color: colors[h[1]] ?? '#b9a6ff', days: days(html), stories };
  });
  const filled = sections.filter((s) => s.stories.length || s.days.length);
  if (!filled.some((s) => s.stories.length)) throw new Error('no stories found on the page');
  return { updated: first(page, /<span class="date">([\s\S]*?)<\/span>/) ?? '', sections: filled };
}
