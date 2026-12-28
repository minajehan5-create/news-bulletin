#!/usr/bin/env python3
"""Copies the live lessons page into assets/page.html for the app, with its fonts inside."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'app-tools'))
from privacy import body  # noqa: E402
from webpage import get, own_fonts, swap  # noqa: E402

# with a path: takes the page from that file, for a change that is not on the site yet
page = Path(sys.argv[1]).read_text(encoding='utf-8') if len(sys.argv) > 1 else get('https://learn.shakumaku.org/')
assert '</html>' in page
page = own_fonts(page, HERE, [
    ('andika', ['latin', 'latin-ext'], [400, 700]),
    ('baloo-bhaijaan-2', ['arabic', 'latin'], [700, 800]),
    ('ibm-plex-sans-arabic', ['arabic', 'latin'], [400, 700]),
])
# the app carries its own copy, so the page must not keep another one
page = swap(page, "navigator.serviceWorker.register('sw.js').catch(()=>{})", 'void 0')
page = swap(page, 'كل جهاز يحفظ تقدّمه وحده. انسخ رمزك', 'على الآيفون يُحفظ تقدّمك في iCloud إذا كان مفعّلًا. وللانتقال إلى جهاز من نوع آخر، انسخ رمزك')
# the side menu takes the place of the first row of links
page = swap(page, '</head>', '<style>' + (HERE / 'page-menu.css').read_text() + '</style></head>')
page = swap(page, '<header class="band"><div class="in"><h1>', '<header class="band"><div class="in"><button id="mb" aria-label="القائمة" aria-haspopup="dialog"><svg viewBox="0 0 24 18" aria-hidden="true"><path d="M2 2h20M2 9h20M2 16h20" stroke="#1d1440" stroke-width="3.6" stroke-linecap="round"/></svg></button><h1>')
page = swap(page, '<svg viewBox="0 0 440 340"', '<svg class="rob" viewBox="0 0 440 340"')
page = swap(page, '\n</main>', '\n</main><dialog id="mn" aria-label="القائمة"></dialog>')
page = swap(page, 'maxlength="40" autocomplete="off" value=""', 'maxlength="40" autocomplete="off" value="${esc(meNow().n)}"')
page = swap(page, "\nconst start=s=>{", "\n" + (HERE / 'page-menu.js').read_text().replace('PRIVACY_HTML', json.dumps(body(), ensure_ascii=False)) + "const start=s=>{")
page = swap(page, "\ndrawM();\n", "\ndrawM();\n" + (HERE / 'page-cloud.js').read_text())
(HERE / 'assets/page.html').write_text(page, encoding='utf-8')
print(len(page), 'characters')
