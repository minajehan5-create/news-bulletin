#!/usr/bin/env python3
"""The lessons app's privacy text (store/learn/listing.md) as HTML: for the side menu, and as a page for the site.
The support address is in store/learn/support.txt; until it is there, the contact lines are left out."""
import re
from html import escape
from pathlib import Path

STORE = Path(__file__).resolve().parent.parent / 'store/learn'
MAIL = STORE / 'support.txt'


def body():
    text = (STORE / 'listing.md').read_text(encoding='utf-8').split('# سياسة الخصوصية')[1].split('\n', 1)[1]
    parts = [re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', escape(p.strip(), quote=False)) for p in text.split('\n\n') if p.strip()]
    if MAIL.exists():
        m = escape(MAIL.read_text().strip())
        parts.append(f'<b>الدعم:</b> لأي سؤال أو مشكلة، راسلنا على <a dir="ltr" href="mailto:{m}">{m}</a>.')
    return ''.join(f'<p>{p}</p>' for p in parts)


def site_page():
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>الخصوصية والدعم: شكو ماكو نتعلم</title>
<style>:root{{color-scheme:light dark}}body{{margin:0;background:light-dark(#fff6e6,#140f2b);color:light-dark(#1d1440,#f6f2ff);font:18px/1.9 "IBM Plex Sans Arabic",Tahoma,sans-serif}}header{{background:#4a2fe0;color:#fff;border-bottom:6px solid #1d1440;padding:20px max(5vw,16px)}}h1{{font-size:26px;line-height:1.5;margin:0 auto;max-width:720px}}main{{max-width:720px;margin:auto;padding:24px max(5vw,16px) 40px}}p{{margin:0 0 18px}}a{{color:inherit;font-weight:700}}footer{{text-align:center;font-weight:700;padding:0 0 30px}}</style></head>
<body><header><h1>الخصوصية والدعم: شكو ماكو نتعلم</h1></header><main>{body()}<p><a href="./">العودة إلى الدروس</a></p></main><footer dir="ltr">Designed by Mina Jehan</footer></body></html>
'''


if __name__ == '__main__':
    assert MAIL.exists(), 'store/learn/support.txt is missing'
    (STORE / 'privacy.html').write_text(site_page(), encoding='utf-8')
