import re, io, html
from urllib.parse import quote

PAGE = 'https://myreportanalytics.com/news/'
CSS = '.share{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:14px;font-weight:700}.share a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:99px;border:2px solid #1d1440;color:#1d1440;text-decoration:none}.share .wa{background:#6ee7a8}.share .tg{background:#7fd8ff}\n'

page = io.open('index.html', encoding='utf-8', newline='').read()
if '.share{' not in page:
    page = page.replace('</style>', CSS + '</style>', 1)
page = re.sub(r'(?s)<div class="share">.*?</div>', '', page)
count = 0

def add(m):
    global count
    body = m.group(1)
    title = re.search(r'(?s)<h4>(.*?)</h4>', body)
    link = re.search(r'<a class="go" href="([^"]+)"', body)
    if not title or not link:
        return m.group(0)
    name = html.unescape(re.sub(r'<[^>]+>', '', title.group(1))).strip()
    url = html.unescape(link.group(1))
    tail = 'من «شكو ماكو بالتقنية»: ' + PAGE
    wa = 'https://wa.me/?text=' + quote(name + '\n' + url + '\n\n' + tail, safe='')
    tg = 'https://t.me/share/url?url=' + quote(url, safe='') + '&amp;text=' + quote(name + '\n\n' + tail, safe='')
    count += 1
    return '<article>' + body + '<div class="share"><span>شاركه ويا صديقك:</span><a class="wa" href="' + wa + '">واتساب</a><a class="tg" href="' + tg + '">تيليگرام</a></div></article>'

page = re.sub(r'(?s)<article>(.*?)</article>', add, page)
io.open('index.html', 'w', encoding='utf-8', newline='').write(page)
print('shared=%d' % count)
