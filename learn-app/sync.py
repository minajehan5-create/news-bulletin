#!/usr/bin/env python3
"""Copies the live lessons page into assets/page.html for the app, with its fonts inside."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'app-tools'))
from webpage import get, own_fonts  # noqa: E402

page = get('https://learn.shakumaku.org/')
assert '</html>' in page
page = own_fonts(page, HERE, [
    ('andika', ['latin', 'latin-ext'], [400, 700]),
    ('baloo-bhaijaan-2', ['arabic', 'latin'], [700, 800]),
    ('ibm-plex-sans-arabic', ['arabic', 'latin'], [400, 700]),
])
(HERE / 'assets/page.html').write_text(page, encoding='utf-8')
print(len(page), 'characters')
