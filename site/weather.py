#!/usr/bin/python3
"""Temperature board for the Baghdad weather section of the public news page. Data: Open-Meteo (CC BY 4.0).
  weather.py                  fetch the forecast and refresh the saved board
  weather.py --inject FILE    put the saved board into FILE (used by build.sh)"""
import datetime as dt, io, json, os, re, sys, tempfile, time, urllib.request

STATE = os.environ.get('NEWS_STATE', '/tmp/news-build/state')
BOARD = STATE + '/weather.html'
LAT, LON = 33.31, 44.36  # Baghdad
DAYS = ('الإثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد')
SKY = [  # highest weather code of each group, icon, text
    (0, '☀️', 'صحو'), (2, '🌤️', 'غائم جزئياً'), (3, '☁️', 'غائم'), (48, '🌫️', 'ضباب'), (57, '🌦️', 'رذاذ'),
    (67, '🌧️', 'أمطار'), (77, '🌨️', 'ثلوج'), (82, '🌧️', 'زخات مطر'), (86, '🌨️', 'زخات ثلج'), (99, '⛈️', 'عواصف رعدية'),
]
TZ = dt.timezone(dt.timedelta(hours=3))
START, END = '<!--weather-->', '<!--/weather-->'
# the free data licence (CC BY 4.0) requires this credit; it sits at the end of the footer
CREDIT = '<!--wxsrc--><p style="font-size:12px;opacity:.7;margin:10px 0 0">بيانات الطقس: <a href="https://open-meteo.com/" style="color:inherit">Open-Meteo</a></p><!--/wxsrc-->'
CSS = '''<style>
.wx{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,165px),1fr));gap:16px;margin:0;padding:0;list-style:none}
.wx li{padding:14px 16px;background:var(--card);border:3px solid var(--ink);border-radius:18px;box-shadow:-5px 5px 0 var(--c);text-align:center;line-height:1.5}
.wx b{display:block;font:800 21px/1.4 "Baloo Bhaijaan 2",sans-serif}
.wx strong{display:block;font:800 34px/1.3 "Baloo Bhaijaan 2",sans-serif}
.wx span{display:block;font-size:16px}
.wxbox{margin-bottom:28px}.wxbox details{margin-top:18px}.wxbox details .wx{margin-top:14px}.wxbox p{margin:14px 0 0;font-size:15px}
@media (max-width:600px){.wx{grid-template-columns:1fr 1fr;gap:12px}}
</style>'''


def sky(code):
    return next(((i, t) for top, i, t in SKY if code <= top), ('', ''))


def fetch():
    url = ('https://api.open-meteo.com/v1/forecast?latitude=%s&longitude=%s&current=temperature_2m,weather_code,is_day'
           '&daily=weather_code,temperature_2m_max,temperature_2m_min&timezone=Asia%%2FBaghdad&forecast_days=6' % (LAT, LON))
    req = urllib.request.Request(url, headers={'User-Agent': 'news-weather/1.0'})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read(1000000))
    now, day = data['current'], data['daily']
    assert len(day['time']) == 6
    cards = []
    for i, date in enumerate(day['time']):
        high, low = (round(float(day['temperature_2m_' + k][i])) + 0 for k in ('max', 'min'))
        name = DAYS[dt.date.fromisoformat(date).weekday()]
        big, code = high, int(day['weather_code'][i])
        first = 'العظمى <bdi>%d°</bdi>' % high
        if i == 0:
            name, big, code = 'الآن', round(float(now['temperature_2m'])) + 0, int(now['weather_code'])
        elif i == 1:
            name = 'غداً'
        icon, text = sky(code)
        if i == 0 and not now['is_day'] and code <= 2:
            icon = '🌙'
        assert all(-40 < x < 65 for x in (big, high, low))
        cards.append('<li><b>%s</b><strong>%s <bdi>%d°</bdi></strong><span>%s</span><span>%s</span><span>الصغرى <bdi>%d°</bdi></span></li>\n'
                     % (name, icon, big, text, first, low))
    return (START + CSS + '<div class="weather wxbox"><ul class="wx">\n' + ''.join(cards) +
            '</ul></div>\n' + END)


def save(path, text):
    fd, tmp = tempfile.mkstemp(dir=STATE, prefix='.weather-')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8', newline='') as f:
            f.write(text)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def put(page):
    """Return page with the saved board under the weather heading; without it when the board is over six hours old."""
    page = re.sub('(?s)' + re.escape(START) + '.*?' + re.escape(END), '', page)
    page = re.sub('(?s)<!--wxsrc-->.*?<!--/wxsrc-->', '', page)
    if os.path.exists(BOARD) and time.time() - os.stat(BOARD).st_mtime < 21600:
        saved = io.open(BOARD, encoding='utf-8', newline='').read()
        page = re.sub(r'<h3 id="weather"[^>]*>[^<]*</h3>', lambda m: m[0] + saved, page, count=1)
        if START in page:
            page = CREDIT.join(page.rsplit('</footer>', 1)[:1] + ['']) + '</footer>' + page.rsplit('</footer>', 1)[1]
    return page


if len(sys.argv) == 3 and sys.argv[1] == '--inject':
    text = put(io.open(sys.argv[2], encoding='utf-8', newline='').read())
    with io.open(sys.argv[2], 'w', encoding='utf-8', newline='') as f:
        f.write(text)
else:
    try:
        save(BOARD, fetch())
        print('board refreshed')
    except Exception as e:
        print('weather failed: %s' % e, file=sys.stderr)
