#!/usr/bin/python3
"""Fold every story in PAGE.html under a "read" button and leave its source links out of the public page.
Usage: read.py PAGE.html   (rewritten in place; run last, after the images and share buttons)"""
import io, json, os, re, sys

CSS = '''.read{margin:4px 0 0;width:100%}
.read summary{display:inline-flex;align-items:center;padding:0 20px;border:2px solid #1d1440;border-radius:99px;background:var(--c);color:#1d1440;font-size:17px;list-style:none}
.read summary::-webkit-details-marker{display:none}
.read .shut,.read[open] .open{display:none}.read[open] .shut{display:inline}
.read[open] summary{margin-bottom:14px}
.read h5{display:table;margin:0 0 6px;padding:0 12px;border-radius:9px;background:var(--c);color:#1d1440;font:800 18px/1.7 "Baloo Bhaijaan 2",sans-serif}
.read .share{margin-top:4px}
.grid:has(.read[open]){align-items:start}
article::before{background:transparent;color:var(--c);box-shadow:inset 0 0 0 3px var(--c)}
@media(min-width:1100px){.band .in,header .in{max-width:1300px}.grid{grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}.read .share{gap:6px}.read .share a{padding:0 12px}}
html{scrollbar-gutter:stable}
.pop h4{padding-left:44px}
.read:not([open]) .pop{display:none}
@supports not selector(:has(*)){.pop h4{display:none}}
@supports selector(:has(*)){
html:has(.read[open]){overflow:hidden}
article:has(.read[open]){transform:none;transition:none}
.grid:has(.read[open]){align-items:stretch}
.read[open] summary{margin-bottom:0}
.read[open] .open{display:inline}
.read[open] summary::after{content:"";position:fixed;inset:0;z-index:50;background:rgba(12,7,34,.78);cursor:default}
.read[open] .shut{position:fixed;z-index:52;top:calc(7vh - 16px);left:calc(50% - min(340px,50% - 16px) - 8px);display:grid;place-items:center;width:46px;height:46px;border:3px solid #1d1440;border-radius:50%;background:#ff5d8f;color:#fff;font-size:0}
.read[open] .shut::before{content:"✕";font:800 20px/1 sans-serif}
.pop{position:fixed;z-index:51;top:7vh;left:0;right:0;margin:auto;box-sizing:border-box;width:min(680px,100% - 32px);max-height:84vh;max-height:84dvh;overflow-y:auto;overscroll-behavior:contain;padding:26px 24px 20px;background:var(--card);color:var(--ink);border:3px solid var(--ink);border-radius:32px 32px 32px 10px;box-shadow:-8px 8px 0 var(--c);animation:pop .22s ease-out}
.pop h4{font-size:25px}.pop p{font-size:18px}
@keyframes pop{from{opacity:0;transform:translateY(24px) scale(.94)}}
}
.foot{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px 10px;width:100%;margin-top:auto}
.foot .read{width:auto}.foot .d{font-size:15px;opacity:.8;white-space:nowrap}
@supports not selector(:has(*)){.foot .read[open]{width:100%}}
.snd{position:fixed;left:16px;bottom:16px;z-index:9;width:46px;height:46px;border:2px solid #1d1440;border-radius:50%;background:#ffd23f;font-size:20px;cursor:pointer}
.up{position:fixed;right:10px;bottom:16px;z-index:9;display:grid;place-items:center;box-sizing:border-box;width:46px;height:46px;border:2px solid #1d1440;border-radius:50%;background:radial-gradient(circle at 32% 26%,#fff 0 9%,#b9ffd0 22%,#7ee8a2 60%);box-shadow:0 4px 12px rgba(12,7,34,.35);color:#1d1440;text-decoration:none}
.up svg{display:block;animation:up 1.1s ease-in-out infinite}
@keyframes up{0%,100%{transform:translateY(3px)}50%{transform:translateY(-3px)}}
@supports (animation-timeline:scroll()){.up{top:0;bottom:auto;animation:upshow linear both,upmove linear both;animation-timeline:scroll(root),scroll(root);animation-range:0 500px,0 100%}@keyframes upshow{0%,90%{opacity:0;visibility:hidden}100%{opacity:1;visibility:visible}}@keyframes upmove{from{transform:translateY(12vh)}to{transform:translateY(calc(100vh - 80px))}}}
@media(max-width:600px){.up{right:4px;width:40px;height:40px}}
@media(prefers-reduced-motion:reduce){.up svg{animation:none}}
'''
path = sys.argv[1]
page = io.open(path, encoding='utf-8', newline='').read()
count = 0
# the day each story was added: today's stories carry the page's own date, older ones the date remembered here
DATES = os.environ.get('NEWS_STATE', '/tmp/news-build/state') + '/dates.json'
try:
    known = json.load(io.open(DATES, encoding='utf-8'))
except (OSError, ValueError):
    known = {}
kept = {}
today = re.search(r'<span class="date">[^<]*?(\d{1,2} [^\d<]+?) \d{4}', page)
today = today[1] if today else ''
older = page.find('<summary>الأيام السابقة</summary>')
if older < 0:
    older = len(page)


def day(body, head, start):
    link = re.search(r'class="go"[^>]*href="([^"]*)"', body)
    link = link[1] if link else ''
    full = link + '|' + re.sub(r'<[^>]*>|\s+', ' ', head).strip()
    date = today if start < older else known.get(full) or known.get(link) or ''
    if date:
        kept[full] = date
        if start < older or link not in kept:
            kept[link] = date
    return date




def fold(m):
    global count
    body = m[1]
    if 'class="go"' not in body or 'class="read"' in body:
        return m[0]
    head = re.match(r'(?s)\s*<h4>.*?</h4>', body)
    if not head:
        return m[0]
    rest = re.sub(r'(?s)<a class="go"[^>]*>.*?</a>', '', body[head.end():])
    count += 1
    date = day(body, head[0], m.start())
    return ('<article>' + head[0] + '<div class="foot"><details class="read"><summary><span class="open">قراءة</span><span class="shut">إخفاء</span></summary><div class="pop">' + head[0].strip()
            + rest + '</div></details>' + ('<span class="d">' + date + '</span>' if date else '') + '</div></article>')


page = re.sub(r'(?s)<article>(.*?)</article>', fold, page)
if count and '.read{' not in page:
    page = page.replace('</style>', CSS + '</style>', 1)
# the moving arrow back to the top of the page (no script: a plain link, shown after scrolling down)
if count and 'class="up"' not in page and page.count('</body>') == 1:
    page = page.replace('<header class="band">', '<header class="band" id="top">', 1)
    page = page.replace('</body>', '<a class="up" href="#top" aria-label="العودة إلى أعلى الصفحة" title="إلى الأعلى"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20V5M5 12l7-7 7 7"/></svg></a></body>')
# the hover sound; the site allows this exact script only (its sha256 is in the nginx site file)
try:
    tick = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tick.js'), encoding='utf-8', newline='').read()
    if count and '<script' not in page and page.count('</body>') == 1:
        page = page.replace('</body>', '<script>' + tick + '</script></body>')
except OSError:
    pass
with io.open(path, 'w', encoding='utf-8', newline='') as f:
    f.write(page)
if kept:
    try:
        with io.open(DATES + '.new', 'w', encoding='utf-8') as f:
            json.dump(kept, f, ensure_ascii=False)
        os.replace(DATES + '.new', DATES)
    except OSError as e:
        print('dates not saved: %s' % e, file=sys.stderr)
print('folded=%d dated=%d' % (count, page.count('<span class="d">')))