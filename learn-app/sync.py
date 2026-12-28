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
page = swap(page, "\ndrawM();\n", "\ndrawM();\n" + (HERE / 'page-cloud.js').read_text())
(HERE / 'assets/page.html').write_text(page, encoding='utf-8')
print(len(page), 'characters')
