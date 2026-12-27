#!/usr/bin/env python3
"""Copies the live coloring site into assets/page.html as one file for the app.

The app is for children, so its copy has no group play, no truth game and no links out. The site keeps them all.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'app-tools'))
from webpage import get, own_fonts, swap  # noqa: E402

SITE = 'https://color.shakumaku.org/'
page = get(SITE)
app = get(SITE + 'app.js')

app = swap(app, "DIFF.gate($('grid'), '#team', '👥 العب مع أصدقائك', RACE.title(), DIFF.pic(19), DIFF.pic(21)).classList.add('team'); ", '')
app = swap(app, "TRUTH.banner($('grid')).classList.add('ask'); ", '')
# an address of a removed part opens the first page
app = swap(app, 'h = location.hash.slice(1), run', "h = location.hash.slice(1).replace(/^(team|join-.*|race|truth)$/, ''), run")
page = swap(page, '<button id="move" class="btn">', '<button id="move" class="btn" hidden style="display:none">')
page = swap(page, 'يبقى الاسم على هذا الجهاز، ولا يظهر إلا لمن تلعب معهم في مجموعة.', 'يبقى الاسم على هذا الجهاز فقط.')
page, n = re.subn(r'<footer><p>.*?</p>', '<footer>', page)
assert n == 1, 'the footer changed'

page = swap(page, '<link rel="stylesheet" href="style.css">', '<style>' + get(SITE + 'style.css') + '</style>')
code = lambda m: '<script>' + (app if m[1] == 'app.js' else get(SITE + m[1])).replace('</script', '<\\/script') + '</script>'
page, n = re.subn(r'<script src="([\w-]+\.js)"></script>', code, page)
assert n == 8, 'the scripts changed'
page = re.sub(r'<link rel="icon"[^>]*>\n?', '', page)
page = own_fonts(page, HERE, [('baloo-bhaijaan-2', ['arabic', 'latin'], [600, 800])])
# nothing may be sent or fetched, whatever the code does
page = swap(page, '<meta charset="utf-8">', '<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'unsafe-inline\'; style-src \'unsafe-inline\'; font-src data:; img-src data: blob:">')
(HERE / 'assets/page.html').write_text(page, encoding='utf-8')
print(len(page), 'characters')
