#!/usr/bin/python3
"""Draw one news story as a 1080x1350 PNG that looks like the page header.
Usage: card.py PAGE.html SECTION NUMBER OUT.png"""
import html, io, re, sys
from PIL import Image, ImageDraw, ImageFont

FONTS = '/usr/local/share/news-card/'
S = 2  # draw at double size, then shrink for smooth edges
W, H = 1080 * S, 1350 * S
RIGHT, WIDTH = 1012 * S, 944 * S
INK, PURPLE, YELLOW, WHITE = '#1d1440', '#4a2fe0', '#ffd23f', '#ffffff'
PINK, GREEN, BLUE = '#ff5d8f', '#6ee7a8', '#7fd8ff'
URL = 'shakumaku.org'


def font(name, size):
    if name == 'title':
        f = ImageFont.truetype(FONTS + 'BalooBhaijaan2.ttf', size * S)
        f.set_variation_by_axes([800])
        return f
    return ImageFont.truetype(FONTS + 'PlexArabic-%s.ttf' % name, size * S)


def ar(d, xy, text, f, fill, anchor):
    d.text(xy, text, font=f, fill=fill, anchor=anchor, direction='rtl', language='ar')


def wrap(d, text, f, width):
    lines, cur = [], ''
    for word in text.split():
        t = (cur + ' ' + word).strip()
        if cur and d.textlength(t, font=f, direction='rtl', language='ar') > width:
            lines.append(cur)
            cur = word
        else:
            cur = t
    return lines + [cur]


def balance(d, text, f, width):
    """Same number of lines, but of similar length, so no word is left alone."""
    best = wrap(d, text, f, width)
    for w in range(width, width // 3, -20 * S):
        lines = wrap(d, text, f, w)
        if len(lines) > len(best) or max(d.textlength(l, font=f, direction='rtl', language='ar') for l in lines) > width:
            break
        best = lines
    return best


def pill(im, text, f, fill, right=None, left=None, y=0, h=70, tilt=0, shadow=True, rtl=True):
    """Rounded label like the page's buttons, optionally tilted."""
    d = ImageDraw.Draw(im)
    kw = dict(direction='rtl', language='ar') if rtl else {}
    w = int(d.textlength(text, font=f, **kw)) + 60 * S
    pad = 24 * S
    layer = Image.new('RGBA', (w + 2 * pad, h * S + 2 * pad), (0, 0, 0, 0))
    q = ImageDraw.Draw(layer)
    if shadow:
        q.rounded_rectangle((pad, pad + 6 * S, pad + w, pad + (h + 6) * S), h * S // 2, fill=INK)
    q.rounded_rectangle((pad, pad, pad + w, pad + h * S), h * S // 2, fill=fill, outline=INK, width=4 * S)
    q.text((pad + w // 2, pad + h * S // 2 - S), text, font=f, fill=INK, anchor='mm', **kw)
    if tilt:
        layer = layer.rotate(tilt, Image.BICUBIC)
    x = right - w if right is not None else left
    im.paste(layer, (x - pad, y - pad), layer)


def robot(scale):
    """The header drawing (440x340), redrawn shape by shape."""
    k = scale * S
    im = Image.new('RGBA', (int(440 * k), int(340 * k)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    P = lambda *v: tuple(int(n * k) for n in v)
    sw = int(6 * k)

    def rect(x, y, w, h, r, fill):
        d.rounded_rectangle(P(x - 3, y - 3, x + w + 3, y + h + 3), int((r + 3) * k), fill=fill, outline=INK, width=sw)

    def circle(x, y, r, fill, stroke=True):
        e = 3 if stroke else 0
        d.ellipse(P(x - r - e, y - r - e, x + r + e, y + r + e), fill=fill, outline=INK if stroke else None, width=sw if stroke else 0)

    def curve(a, b, c, color):
        pts = [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * b[0] + t * t * c[0],
                (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * b[1] + t * t * c[1]) for t in [i / 40 for i in range(41)]]
        for x, y in pts:
            d.ellipse(P(x - 3, y - 3, x + 3, y + 3), fill=color)
        d.line([P(*p) for p in pts], fill=color, width=sw, joint='curve')

    d.line(P(220, 72, 220, 38), fill=INK, width=sw)
    circle(220, 30, 14, PINK)
    curve((156, 244), (112, 250), (108, 290), INK)
    curve((284, 244), (324, 240), (336, 198), INK)
    rect(156, 220, 128, 92, 30, YELLOW)
    circle(220, 264, 18, PINK)
    rect(128, 70, 184, 138, 44, WHITE)
    rect(150, 96, 140, 84, 30, INK)
    circle(188, 130, 13, GREEN, False)
    circle(252, 130, 13, GREEN, False)
    curve((196, 156), (220, 174), (244, 156), GREEN)
    # speech bubble
    rect(6, 66, 118, 64, 16, GREEN)
    d.polygon([P(62, 124), P(62, 130), P(36, 152), P(40, 130), P(40, 124)], fill=GREEN)
    d.line([P(64, 130), P(36, 152), P(40, 130)], fill=INK, width=sw, joint='curve')
    for x in (38, 65, 92):
        d.rounded_rectangle(P(x - 8, 92, x + 8, 104), int(6 * k), fill=INK)
    # star
    star = [(62, 210), (76, 238), (107, 242), (85, 264), (90, 295), (62, 280), (34, 295), (39, 264), (17, 242), (48, 238)]
    d.polygon([P(*p) for p in star], fill=YELLOW)
    d.line([P(*p) for p in star + star[:2]], fill=INK, width=sw, joint='curve')
    # phone
    phone = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(phone).rounded_rectangle(P(337, 81, 411, 207), int(17 * k), fill=BLUE, outline=INK, width=sw)
    im.alpha_composite(phone.rotate(-12, Image.BICUBIC, center=P(374, 144)))
    return im


def story(page, section, number):
    m = re.search(r'(?s)<h3 id="%s"[^>]*>(.*?)</h3>(.*?)(?=<h3 id=|</main>|<details)' % re.escape(section), page)
    a = re.findall(r'(?s)<article>.*?</article>', m.group(2))[number - 1]
    get = lambda p, t=a: html.unescape(re.search(p, t, re.S).group(1)).strip()
    return dict(section=html.unescape(m.group(1)), title=get(r'<h4>(.*?)</h4>'), text=get(r'<p>(.*?)</p>'),
                source=get(r'class="go"[^>]*>(.*?)</a>'), date=get(r'class="date">([^<·]*)', page),
                color=get(r'\.%s\{--c:(#\w+)' % re.escape(section), page))


def draw(s, out):
    im = Image.new('RGB', (W, H), PURPLE)
    d = ImageDraw.Draw(im)
    for y in range(20 * S, H, 36 * S):
        for x in range(20 * S, W, 36 * S):
            d.ellipse((x, y, x + 5 * S, y + 5 * S), fill='#6b54e6')

    pill(im, s['date'], font('Bold', 32), YELLOW, right=RIGHT, y=64 * S, h=66, tilt=-2, shadow=False)
    pill(im, s['section'], font('Bold', 34), s['color'], left=68 * S, y=62 * S)

    # headline and text: the largest size that fits
    top, room = 180 * S, 720 * S
    for size in range(84, 39, -2):
        body = int(size * .56)
        ft, fp = font('title', size), font('Medium', body)
        st, sp = int(size * 1.32) * S, int(body * 1.7) * S
        lt, lp = balance(d, s['title'], ft, WIDTH), wrap(d, s['text'], fp, WIDTH)
        need = len(lt) * st + 24 * S + len(lp) * sp 
        if need <= room and len(lt) <= 3:
            break
    else:
        raise SystemExit('text does not fit: ' + s['title'])
    y = top + (room - need) // 2
    for i, line in enumerate(lt):
        ar(d, (RIGHT, y + st // 2), line, ft, YELLOW if i and i == len(lt) - 1 else WHITE, 'rm')
        y += st
    y += 24 * S
    for line in lp:
        ar(d, (RIGHT, y + sp // 2), line, fp, WHITE, 'rm')
        y += sp
    # robot, site name and address
    r = robot(1.08)
    im.paste(r, (44 * S, 930 * S), r)
    f = font('title', 84)
    ar(d, (RIGHT, 992 * S), 'شكو', f, WHITE, 'rm')
    ar(d, (RIGHT, 1094 * S), 'ماكو؟', f, YELLOW, 'rm')
    pill(im, URL, font('Bold', 31), WHITE, right=RIGHT, y=1184 * S, rtl=False)
    d.rectangle((0, H - 62 * S, W, H), fill=INK)
    d.text((W // 2, H - 32 * S), 'Designed by Mina Jehan', font=font('title', 34), fill=YELLOW, anchor='mm')

    im.resize((W // S, H // S), Image.LANCZOS).save(out, optimize=True)


if __name__ == '__main__':
    page = io.open(sys.argv[1], encoding='utf-8').read()
    draw(story(page, sys.argv[2], int(sys.argv[3])), sys.argv[4])
