#!/usr/bin/env python3
"""Copies the live coloring site into assets/page.html as one file, so the app works offline."""
import re
import urllib.request
from pathlib import Path

SITE = 'https://color.shakumaku.org/'


def get(name=''):
    with urllib.request.urlopen(SITE + name, timeout=30) as r:
        return r.read().decode('utf-8')


page = get()
page = page.replace('<link rel="stylesheet" href="style.css">', '<style>' + get('style.css') + '</style>')
page = re.sub(r'<script src="([\w-]+\.js)"></script>', lambda m: '<script>' + get(m[1]).replace('</script', '<\\/script') + '</script>', page)
page = re.sub(r'<link rel="icon"[^>]*>\n?', '', page)
assert page.count('<script>') == 8 and '<script src' not in page and 'href="style.css"' not in page, 'the site changed: look at it again'
Path(__file__).with_name('assets').joinpath('page.html').write_text(page, encoding='utf-8')
print(len(page), 'characters')
