#!/usr/bin/python3
"""Put the verse of the day (one from the Quran, one from the Gospel, each with a short explanation) into the page.
Usage: news-verse --inject PAGE.html   (rewritten in place; the pair changes at midnight, Baghdad time)"""
import datetime as dt, html, io, json, os, re, sys
from urllib.parse import quote

PAGE = 'https://shakumaku.org/'
START = dt.date(2026, 12, 25).toordinal()
KINDS = (('quran', 'آية من القرآن الكريم'), ('gospel', 'آية من الإنجيل'))
CSS = '''<style>
.verse{--c:#a8ecd9}.verse article::before{content:"📖";font-size:22px}
.verse .ayah,.pop .ayah{font:400 23px/2.1 "Amiri","Scheherazade New","Geeza Pro","Traditional Arabic","Noto Naskh Arabic",serif;margin:0 0 10px}
.verse .pop .ayah{font-size:25px}.verse .ref{margin:0 0 10px;font-weight:700;opacity:.85}
.verse article{position:relative}
</style>'''


def article(label, v):
    ref, text, why = (html.escape(v[k]) for k in ('ref', 'text', 'why'))
    wa = quote('%s\n%s\n%s\n%s' % (label, v['text'], v['ref'], PAGE), safe='')
    body = '<p class="ayah">%s</p><p class="ref">%s</p>' % (text, ref)
    return ('<article><h4>%s</h4>%s<div class="foot"><details class="read"><summary><span class="open">التفسير</span><span class="shut">إخفاء</span></summary>'
            '<div class="pop"><h4>%s</h4>%s<h5>التفسير المختصر</h5><p>%s</p><div class="share"><span>مشاركة</span><a class="wa" href="https://wa.me/?text=%s">واتساب</a></div></div></details></div></article>\n'
            % (label, body, label, body, why, wa))


def put(page, day):
    page = re.sub(r'(?s)<!--verse-->.*?<!--/verse-->', '', page)
    data = json.load(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verses.json'), encoding='utf-8'))
    n = day.toordinal() - START
    section = ('<!--verse-->' + CSS + '<h3 id="verse" class="verse">آية اليوم</h3><div class="grid verse">\n'
               + ''.join(article(label, data[k][n % len(data[k])]) for k, label in KINDS) + '</div>\n<!--/verse-->')
    at = page.find('<h3 id="history"')
    if at < 0:
        at = page.index('<h3 id="ai"')
    page = page[:at] + section + page[at:]
    link = '<!--verse--><a class="verse" href="#verse">📖 آية اليوم</a><!--/verse-->'
    return re.sub(r'(<nav[^>]*>(?:<a class="weather".*?</a>)?)', lambda m: m[1] + link, page, count=1)


if len(sys.argv) != 3 or sys.argv[1] != '--inject':
    sys.exit(__doc__)
today = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).date()
text = put(io.open(sys.argv[2], encoding='utf-8', newline='').read(), today)
with io.open(sys.argv[2], 'w', encoding='utf-8', newline='') as f:
    f.write(text)
