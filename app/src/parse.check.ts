// node src/parse.check.ts page.html — prints what the app would read from a saved page
import { readFileSync } from 'node:fs';
import { parse } from './parse.ts';

const t = performance.now();
const news = parse(readFileSync(process.argv[2], 'utf8'));
console.log(news.updated, `${Math.round(performance.now() - t)}ms`, `${JSON.stringify(news).length} chars`);
let bad = 0;
for (const s of news.sections) {
  const empty = s.stories.filter((x) => !x.blocks.length || /[<>]|&\w+;/.test(JSON.stringify(x)));
  bad += empty.length;
  console.log(s.id, s.color, s.label, 'days', s.days.length, 'stories', s.stories.length, 'suspect', empty.length);
}
console.log(JSON.stringify(news.sections[0].days[0]));
process.exit(bad ? 1 : 0);
