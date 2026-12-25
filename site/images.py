#!/usr/bin/python3
"""Draw an image for every current story in PAGE.html and add a "save as image" button to it.
Usage: images.py PAGE.html   (the file is rewritten in place; run before publishing it)"""
import hashlib, io, json, os, re, sys, time
SHARE = os.path.dirname(os.path.abspath(__file__))
import card
card.FONTS = os.environ.get('NEWS_FONTS', card.FONTS)

OUT = os.environ.get('NEWS_IMG', '/tmp/news-build/img')
CSS = '.share .im{background:#ffd23f}'
path = sys.argv[1]
page = io.open(path, encoding='utf-8', newline='').read()
design = hashlib.sha1(open(SHARE + '/card.py', 'rb').read()).hexdigest()
os.makedirs(OUT, exist_ok=True)
used, drawn, failed = set(), 0, 0


def button(section, number, article):
    global drawn, failed
    try:
        s = card.story(page, section, number)
        name = hashlib.sha1((design + json.dumps(s, sort_keys=True)).encode()).hexdigest()[:16]
        target = '%s/%s.png' % (OUT, name)
        if not os.path.exists(target):
            tmp = '%s/.%s.tmp.png' % (OUT, name)
            card.draw(s, tmp)
            os.chmod(tmp, 0o644)
            os.replace(tmp, target)
            drawn += 1
    except (Exception, SystemExit) as e:
        failed += 1
        print('no image for %s %d: %s' % (section, number, e), file=sys.stderr)
        return article
    used.add(name + '.png')
    link = '<a class="im" href="img/%s.png" download="tech-news-%s.png">حفظ كصورة</a>' % (name, name[:6])
    return re.sub(r'(<div class="share">.*?)</div>', lambda m: m[1] + link + '</div>', article, count=1, flags=re.S)


def section(m):
    n = 0

    def one(a):
        nonlocal n
        n += 1
        return button(m[1], n, a[0])
    return re.sub(r'(?s)<article>.*?</article>', one, m[0])


if 'class="im"' not in page:
    today, rest = re.match(r'(?s)(.*?)(<details.*|</main>.*)$', page).groups()
    today = re.sub(r'(?s)<h3 id="(\w+)".*?(?=<h3 id=|$)', section, today)
    new = (today + rest).replace('</style>', CSS + '\n</style>', 1)
    with io.open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(new)
    # drop our own images that no story has used for two days
    if used:
        for f in os.listdir(OUT):
            p = os.path.join(OUT, f)
            if re.fullmatch(r'\.?[0-9a-f]{16}(\.tmp)?\.png', f) and f not in used and os.stat(p).st_mtime < time.time() - 172800:
                os.unlink(p)
print('buttons=%d drawn=%d failed=%d' % (len(used), drawn, failed))
