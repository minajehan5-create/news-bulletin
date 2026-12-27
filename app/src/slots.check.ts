import { slots } from './slots.ts';
const news = { updated: '', sections: [{ id: 'iraq', title: '', label: '', color: '', days: [], stories: [{ id: 'a', title: 'TOP', blocks: [] }] }] };
const at = (h: number, m = 0) => slots(new Date(2026, 11, 31, h, m), news);
const eq = (a: unknown, b: unknown, what: string) => { if (JSON.stringify(a) !== JSON.stringify(b)) { console.log('FAIL', what, a, b); process.exitCode = 1; } };
eq(at(15).length, 27, 'afternoon count'); eq(at(15)[0].body, 'TOP', 'soon names story'); eq(at(15)[1].body === 'TOP', false, 'later is general');
eq([at(21)[0].date.getDate(), at(21)[0].date.getMonth(), at(21)[0].date.getHours()], [1, 0, 9], 'crosses the year');
eq(at(1)[0].body === 'TOP', false, '8 hours ahead is general'); eq(at(9)[0].date.getHours(), 20, 'not twice at 9');
eq(slots(new Date(2026, 11, 31, 15), null)[0].body === 'TOP', false, 'no news');
console.log('slots checked');
