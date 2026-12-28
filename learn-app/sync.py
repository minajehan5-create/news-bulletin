#!/usr/bin/env python3
"""Copies the live lessons page into assets/page.html for the app, with its fonts inside."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'app-tools'))
from webpage import get, own_fonts, swap  # noqa: E402

page = get('https://learn.shakumaku.org/')
assert '</html>' in page
page = own_fonts(page, HERE, [
    ('andika', ['latin', 'latin-ext'], [400, 700]),
    ('baloo-bhaijaan-2', ['arabic', 'latin'], [700, 800]),
    ('ibm-plex-sans-arabic', ['arabic', 'latin'], [400, 700]),
])
# the app carries its own copy, so the page must not keep another one
page = swap(page, "navigator.serviceWorker.register('sw.js').catch(()=>{})", 'void 0')
page = swap(page, 'كل جهاز يحفظ تقدّمه وحده. انسخ رمزك', 'على الآيفون يُحفظ تقدّمك في iCloud إذا كان مفعّلًا. وللانتقال إلى جهاز من نوع آخر، انسخ رمزك')
# a press inside a test or a game redraws its box, so the pressed button is already gone when the click is counted:
# look at the path of the click instead, and show the new totals as soon as a test ends, with whether it was passed
page = swap(page, "const b=e.target.closest&&e.target.closest('main button');if(!b&&!e.target.closest?.('main [data-w]'))return;if(!(b||e.target).closest('#steps')){",
            "const w=e.composedPath().filter(x=>x.matches);if(!w.some(x=>x.matches('main'))||!w.some(x=>x.matches('button,[data-w]')))return;if(!w.some(x=>x.id==='steps')){")
page = swap(page, "save('en-best',best);plan()}enrol(lessonKeys(n))}", "save('en-best',best);plan();drawP();drawC()}enrol(lessonKeys(n))}")
page = swap(page, "<h2>نتيجتك ${S.ok} من ${S.q.length}</h2>", "<h2>نتيجتك ${S.ok} من ${S.q.length}</h2><p><b>${S.ok/S.q.length>=.6?`✅ اجتزت اختبار هذا الدرس. مجموع الدروس التي اجتزتها: ${ks.filter(passed).length} من ${ks.length}.`:`لم تجتز الاختبار بعد. تحتاج إلى ${Math.ceil(S.q.length*.6)} إجابات صحيحة من ${S.q.length}.`}</b></p>")
# the side menu takes the place of the first row of links
page = swap(page, '</head>', '<style>' + (HERE / 'page-menu.css').read_text() + '</style></head>')
page = swap(page, '<header class="band"><div class="in"><h1>', '<header class="band"><div class="in"><button id="mb" aria-label="القائمة" aria-haspopup="dialog"><svg viewBox="0 0 24 18" aria-hidden="true"><path d="M2 2h20M2 9h20M2 16h20" stroke="#1d1440" stroke-width="3.6" stroke-linecap="round"/></svg></button><h1>')
page = swap(page, '<svg viewBox="0 0 440 340"', '<svg class="rob" viewBox="0 0 440 340"')
page = swap(page, '\n</main>', '\n</main><dialog id="mn" aria-label="القائمة"></dialog>')
page = swap(page, 'maxlength="40" autocomplete="off" value=""', 'maxlength="40" autocomplete="off" value="${esc(meNow().n)}"')
page = swap(page, "\nconst start=s=>{", "\n" + (HERE / 'page-menu.js').read_text() + "const start=s=>{")
page = swap(page, "\ndrawM();\n", "\ndrawM();\n" + (HERE / 'page-cloud.js').read_text())
(HERE / 'assets/page.html').write_text(page, encoding='utf-8')
print(len(page), 'characters')
