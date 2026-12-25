"""Own drawings for the kitchen dishes, as small inline SVG. svg(name) returns '' for an unknown dish."""
import html

INK = '#1d1440'


def rr(x, y, w, h, r, fill):
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"/>' % (x, y, w, h, r, fill)


def el(x, y, rx, ry, fill, extra=''):
    return '<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="%s"%s/>' % (x, y, rx, ry, fill, extra)


def ln(d, color=INK, w=2):
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round"/>' % (d, color, w)


def pa(d, fill):
    return '<path d="%s" fill="%s"/>' % (d, fill)


def leg(meat, shine):
    return (rr(12, -4, 26, 8, 4, '#fff') + el(39, -4, 5, 5, '#fff') + el(39, 4, 5, 5, '#fff')
            + pa('M20 0C16 14-2 18-14 14C-28 8-28-10-14-15C0-19 16-12 20 0z', meat) + ln('M-14-7Q-6-12 2-9', shine, 3))


# every piece is drawn around 0,0
P = {
    'drum': leg('#d98236', '#ffd29a'), 'shank': leg('#8f4a2b', '#d59a77'),
    'meat': rr(-13, -10, 26, 20, 7, '#8f4a2b') + ln('M-6-4H4', '#d59a77', 3),
    'okra': pa('M-18 1Q-4-11 20-3Q2 12-18 1z', '#62b34c') + el(-17, 1, 4, 5, '#3f8a35') + ln('M-8 0Q3-4 12-3', '#b9e39c'),
    'wbean': pa('M-10-2C-8-10 8-10 10-2C11 6 4 8 0 4C-4 8-11 6-10-2z', '#fff3d6'),
    'fava': pa('M-9-2C-7-9 7-9 9-2C10 5 4 7 0 4C-4 7-10 5-9-2z', '#a5d064'),
    'gbean': pa('M-20 2Q0-10 20-2Q20 4 16 4Q0-2-16 8Q-21 7-20 2z', '#4fa345'),
    'spin': pa('M-16 4Q-14-12 2-10Q18-10 16 2Q10 12-2 9Q-12 12-16 4z', '#2f7d3b') + ln('M-10 3Q0-3 10-2', '#8ccf7a'),
    'chick': el(0, 0, 7, 6.5, '#edc574'), 'pea': el(0, 0, 6, 6, '#6cc04a'),
    'carrot': el(0, 0, 9, 8, '#ff8c3a') + el(0, 0, 3, 2.5, '#ffc08a', ' stroke="none"'),
    'potato': rr(-14, -9, 28, 18, 7, '#f6d06a') + ln('M-6-3H4', '#fff0bd', 3),
    'wedge': pa('M-20 6Q0-18 20 6Q0 14-20 6z', '#f2c150') + ln('M-8 1Q0-5 8 1', '#fff0bd', 3),
    'aub': el(0, 0, 19, 13, '#5f2f8a') + el(0, 0, 13, 8, '#ecd9a8') + ln('M-5 0h1M3-2h1M2 3h1', '#a5793b', 3),
    'tom': el(0, 0, 14, 11, '#e8462f') + el(0, 0, 9, 6.5, '#ff8a6b', ' stroke="none"') + ln('M-8 0H8M0-6V6', '#e8462f'),
    'lemon': el(0, 0, 14, 11, '#ffd93b') + el(0, 0, 10, 7, '#fff3a6', ' stroke="none"') + ln('M-9 0H9M0-6V6', '#ffd93b'),
    'roll': rr(-22, -9, 44, 18, 9, '#55893a') + ln('M-14 0H14M-6 0L-10-5M4 0L0-5', '#a9cf86'),
    'croll': rr(-24, -11, 48, 22, 10, '#d3e6a3') + ln('M-15 1Q0-4 15 0M-6-1L-9-6M6-2L3-7', '#8fb35c'),
    'ball': el(0, 0, 14, 12, '#9a5230') + ln('M-6-5Q-1-8 4-6', '#dba380', 3),
    'finger': rr(-26, -8, 52, 16, 8, '#8a4526') + ln('M-13-5V5M-2-5V5M9-5V5', '#5e2a14', 3),
    'patty': el(0, 0, 21, 13, '#94502e') + ln('M-10-4Q0-9 10-5', '#dba380', 3),
    'kubba': pa('M-25 0Q-10-15 0-15Q10-15 25 0Q10 14 0 14Q-10 14-25 0z', '#f0b02f') + ln('M-10-6Q0-11 9-7', '#ffe6a0', 3),
    'fish': pa('M-52 0Q-25-27 22-8L46-22Q40 0 46 20L22 8Q-25 27-52 0z', '#9cc7dc') + el(-35, -4, 3, 3, INK)
            + ln('M-22-12Q-15 0-22 12M-8-9Q-2 0-8 9M6-7Q11 0 6 7', '#5f93ad', 3),
    'fillet': pa('M-34 4Q-28-14 6-12Q34-10 34 2Q22 14-8 12Q-30 13-34 4z', '#e9b36a') + ln('M-16-3L-10 6M-1-6L5 6M14-5L19 4', '#b87a35', 3),
    'shrimp': '<path d="M14-9C-4-18-18-6-13 5C-9 13 3 13 8 8" fill="none" stroke-width="15" stroke-linecap="round"/>'
              '<path d="M14-9C-4-18-18-6-13 5C-9 13 3 13 8 8" fill="none" stroke="#ff9166" stroke-width="9" stroke-linecap="round"/>'
              + ln('M-5-14L-3-6M-14-3L-7-1M-8 10L-5 4', '#ffd3c0'),
    'mush': rr(-5, 0, 10, 13, 4, '#fff6e4') + pa('M-16 2Q-14-15 0-15Q14-15 16 2z', '#d9b48a') + ln('M-7-6Q-3-10 2-9', '#fff0d8', 3),
    'caul': pa('M-14 6Q0 20 14 6z', '#8cc46a') + pa('M-17 5C-24-3-14-13-8-10C-5-19 8-18 9-10C18-12 23-1 16 5C8 10-8 10-17 5z', '#fff6df') + ln('M-7-2h1M3-6h1M8 0h1', '#d8c391', 3),
    'nut': pa('M-7 0Q0-8 7 0Q0 7-7 0z', '#f8dda6'), 'raisin': el(0, 0, 4.5, 3.5, '#5b2636'),
    'herb': pa('M0 7Q-10 4-7-3Q-4-9 0-5Q4-9 7-3Q10 4 0 7z', '#4fb04a'),
    'zuc': rr(-28, -12, 50, 24, 12, '#8fca5e') + ln('M-16-5H8M-16 4H8', '#d3efb2') + el(20, 0, 9, 12, '#8f4a2b') + ln('M18-4h1M21 3h1', '#fff3d6', 3),
    'fried': el(0, 0, 11, 7, 'none', ' stroke-width="8"') + el(0, 0, 11, 7, 'none', ' stroke="#c9822e" stroke-width="4"'),
    'tube': rr(-15, -6, 30, 12, 5, '#fbdc7c') + el(12, 0, 3.5, 5, '#c98f2d'),
    'strip': rr(-20, -7, 40, 14, 7, '#eab273') + ln('M-9-4L-5 4M3-4L7 4', '#a7642c', 3),
    'bread': pa('M-34 10L-20-16Q6-22 34-4L22 16Q-8 20-34 10z', '#f0c98a') + ln('M-16-4h1M0-8h1M12 2h1M-6 7h1', '#b87a35', 5),
    'skewer': ln('M-62 0H62', INK, 6) + ln('M-60 0H60', '#d8b27a', 2)
              + ''.join(rr(x, -12, 21, 24, 7, c) for x, c in ((-46, '#e39a4c'), (-23, '#e8462f'), (0, '#e39a4c'), (23, '#62b34c'))),
    'kebab': ln('M-62 0H62', INK, 6) + ln('M-60 0H60', '#c9c4d8', 2) + rr(-46, -10, 92, 20, 10, '#8a4526') + ln('M-30-6V6M-14-6V6M2-6V6M18-6V6M34-6V6', '#5e2a14', 3),
    'whole': pa('M-58 14Q-62-26-14-34Q40-40 58 0Q62 26 20 30H-30Q-52 30-58 14z', '#d98236') + pa('M20 4Q44-12 62 6L78 2Q86 8 78 14Q80 22 70 20L58 18Q38 32 20 4z', '#e8984c')
             + ln('M-38-8Q-22-24 2-24', '#ffd29a', 4) + ln('M-30 12Q-10 24 8 14', '#9c5418', 3),
}

BOWL = [(108, 70), (212, 70), (160, 58), (134, 84), (186, 84), (160, 74), (130, 60), (190, 60), (90, 78), (230, 78), (110, 84), (210, 86), (160, 92)]
RICE = [(160, 60), (122, 74), (198, 74), (160, 86), (96, 94), (224, 94), (136, 98), (186, 98), (142, 50), (180, 50)]
TRAY = [(80, 68), (120, 68), (160, 68), (200, 68), (240, 68), (80, 104), (120, 104), (160, 104), (200, 104), (240, 104)]
FLAT = [(118, 88), (160, 82), (202, 88), (100, 104), (140, 106), (180, 106), (220, 104), (160, 120)]
TILT = (-18, 14, 6, -10, 22, -4, 12, -24, 8, 18)


def bowl(soup, body='#7fd8ff'):
    return (el(160, 150, 82, 9, '#0003', ' stroke="none"') + pa('M48 76Q54 150 126 150H194Q266 150 272 76z', body) + ln('M72 108Q84 134 112 140', '#fff9', 5)
            + el(160, 76, 112, 38, '#fff') + el(160, 77, 98, 30, soup))


def plate():
    return el(160, 104, 138, 50, '#fff') + el(160, 102, 110, 37, '#efe7ff')


def rice(color='#fffaf0', grain='#e2cfa0'):
    return (plate() + pa('M56 104Q66 48 160 42Q254 48 264 104Q214 134 160 134Q106 134 56 104z', color)
            + ln('M82 96l6-3M104 74l6-3M136 60l6 2M178 58l6 3M212 72l5 4M232 98l6 2M118 112l6 2M152 118l7-1M196 114l6-3M160 98l6 2M92 112l5 3M224 114l6-2', grain, 3))


def tray(sauce):
    return rr(14, 72, 292, 28, 12, '#8e88a8') + rr(32, 36, 256, 106, 20, '#c9c4d8') + rr(44, 47, 232, 84, 13, sauce)


def spread(spots, n, piece, scale=1, start=0):
    return [(spots[(start + i) % len(spots)][0], spots[(start + i) % len(spots)][1], TILT[(start + i) % len(TILT)], scale, piece) for i in range(n)]


def put(pieces):
    out = ''
    for x, y, r, s, piece in sorted(pieces, key=lambda p: p[1]):
        out += '<g transform="translate(%g %g)%s%s">%s</g>' % (x, y, ' rotate(%g)' % r if r else '', ' scale(%g)' % s if s != 1 else '', P[piece])
    return out


def stew(soup, *groups, body='#7fd8ff'):
    pieces, at = [], 0
    for piece, n, scale in groups:
        pieces += spread(BOWL, n, piece, scale, at)
        at += n
    return bowl(soup, body) + put(pieces)


def on_rice(big, *small, color='#fffaf0', grain='#e2cfa0'):
    """big: pieces at chosen places; small: (piece, count, scale) spread around"""
    pieces, at = [], 0
    for piece, n, scale in small:
        pieces += spread(RICE, n, piece, scale, at)
        at += n
    return rice(color, grain) + put(pieces) + put(big)


def row(piece, n, y=70, scale=1, gap=44, r=0):
    return [(160 + (i - (n - 1) / 2) * gap, y, r, scale, piece) for i in range(n)]


YEL, RED = ('#ffd65c', '#c98f1d'), ('#f0713c', '#a83a17')
TWO = [(122, 76, -14, 1.35, 'drum'), (196, 82, 12, 1.35, 'drum')]
LAMB = [(122, 74, -14, 1.35, 'shank'), (196, 80, 12, 1.35, 'shank')]


def crumbs(n, color, w=5):
    return ln(''.join('M%d %dh1' % (88 + i * .7549 % 1 * 146, 74 + i * .5698 % 1 * 46) for i in range(n)), color, w)


CUTS = ln('M44 100L97 47M72 131L156 47M130 131L214 47M188 131L272 47M246 131L276 101M44 78L97 131M71 47L155 131M129 47L213 131M187 47L271 131M245 47L276 78', '#6e3516', 3)
LAYERS = (plate() + rr(92, 52, 136, 62, 8, '#e4572e') + rr(92, 98, 136, 13, 5, '#fbdc7c') + rr(92, 78, 136, 12, 5, '#fbdc7c') + rr(92, 60, 136, 10, 5, '#fff3d6')
          + pa('M86 60Q88 42 104 44H216Q234 42 234 60Q230 78 220 64Q210 60 206 72Q200 82 192 66Q170 58 160 66Q152 84 144 66Q124 58 118 68Q110 78 104 64Q90 74 86 60z', '#ffd35a')
          + ln('M118 52h6M150 50h8M188 52h6', '#d9822b', 5))
SAUCE = pa('M84 70Q96 44 160 42Q226 44 238 72Q230 92 214 84Q200 104 184 88Q160 100 142 88Q120 104 108 86Q88 92 84 70z', '#fff3d6')

# name: (background, drawing)
ART = {
    'مرق البامية مع الرز': ('#ffe3a3', stew('#e4502b', ('okra', 7, 1.1), ('meat', 2, .9))),
    'صينية الدجاج والبطاطا بالفرن': ('#cdb8ff', tray('#eaa54a') + put(spread(TRAY, 10, 'wedge', .9) + [(110, 86, -14, 1.2, 'drum'), (196, 88, 10, 1.2, 'drum')])),
    'الدولمة العراقية': ('#ffc9d8', plate() + put([(118, 112, 0, 1.1, 'roll'), (170, 116, 0, 1.1, 'roll'), (216, 108, 0, 1.1, 'roll'), (104, 92, 0, 1.1, 'croll'), (212, 86, 0, 1.1, 'roll'), (158, 94, 0, 1.1, 'roll'), (134, 74, 0, 1.1, 'roll'), (184, 70, 0, 1.1, 'zuc'), (160, 54, 0, 1.1, 'roll')])),
    'كبسة الدجاج': ('#b9f3cf', on_rice(TWO, ('raisin', 6, 1), ('nut', 4, 1), color=YEL[0], grain=YEL[1])),
    'تبسي الباذنجان': ('#ffe3a3', tray('#d9431f') + put(spread(TRAY, 10, 'aub', 1.05) + [(100, 86, 0, .95, 'tom'), (180, 86, 0, .95, 'tom'), (140, 88, 8, .9, 'ball'), (220, 86, 8, .9, 'ball')])),
    'تمن الباقلاء مع اللحم': ('#ffc9d8', on_rice(LAMB, ('fava', 8, 1.1), color='#e4f0b4', grain='#5a9a3c')),
    'مرق الفاصوليا البيضاء': ('#bfe9ff', stew('#e4642f', ('wbean', 11, 1.15), ('meat', 2, .9), body='#ffd23f')),
    'مقلوبة الباذنجان بالدجاج': ('#cdb8ff', plate() + pa('M84 104L98 52Q160 34 222 52L236 104Q200 128 160 128Q120 128 84 104z', '#f6c65a') + ln('M104 96l6 2M126 108l6 1M160 114l7 0M196 108l6-2M214 92l5-2M140 92l6 2M178 94l6-1', '#b27a1c', 3)
        + put([(122, 56, 0, 1.05, 'aub'), (160, 48, 0, 1.05, 'aub'), (198, 56, 0, 1.05, 'aub'), (160, 68, 0, 1, 'tom'), (74, 108, 200, .95, 'drum'), (248, 108, -10, .95, 'drum'), (136, 78, 0, 1, 'nut'), (186, 78, 20, 1, 'nut')])),
    'السمك بالفرن مع الليمون': ('#ffe3a3', tray('#f3e2b8') + put([(158, 88, 0, 1.75, 'fish'), (86, 58, 0, .9, 'lemon'), (150, 88, 0, .8, 'lemon'), (182, 90, 0, .8, 'lemon'), (120, 118, 0, 1.1, 'herb'), (196, 58, 0, 1.1, 'herb'), (90, 118, 0, .9, 'tom')])),
    'معكرونة بالبشاميل': ('#b9f3cf', tray('#ffe9a8') + crumbs(14, '#d9822b', 9) + rr(176, 88, 100, 43, 8, '#b9502a') + put([(200, 100, 0, .95, 'tube'), (234, 98, 0, .95, 'tube'), (216, 116, 0, .95, 'tube'), (252, 116, 0, .95, 'tube')])),
    'تشريب الدجاج': ('#ffc9d8', bowl('#f0a03c', '#b79cff') + put([(94, 74, -8, .95, 'bread'), (226, 74, 160, .95, 'bread'), (160, 58, 6, .9, 'bread'), (140, 74, -12, 1.1, 'drum'), (194, 84, 10, 1, 'drum'), (108, 92, 0, 1, 'chick'), (168, 94, 0, 1, 'chick'), (128, 96, 0, 1, 'chick')])),
    'كفتة اللحم بالصينية': ('#bfe9ff', tray('#d9431f') + put(spread(TRAY, 10, 'patty', .95) + [(100, 86, 0, .9, 'potato'), (140, 86, 0, .9, 'tom'), (180, 86, 0, .9, 'potato'), (220, 86, 0, .9, 'tom')])),
    'مرق السبانخ مع الرز': ('#ffe3a3', stew('#3f8a3f', ('spin', 8, 1.15), ('meat', 3, .95), body='#ff9d7a')),
    'برياني الدجاج': ('#cdb8ff', on_rice([(160, 66, -8, 1.45, 'drum')], ('pea', 4, .9), ('nut', 3, 1), ('potato', 3, .75), color='#ffb84a', grain='#fff3c4')),
    'القيمة النجفية': ('#b9f3cf', stew('#a8431c', ('chick', 13, 1.15), ('nut', 3, 1), body='#ffd23f')),
    'الملوخية بالدجاج': ('#ffc9d8', bowl('#3b7f2d', '#ffd23f') + ln('M84 78l5-2M104 90l5 1M128 62l5-1M214 90l5-2M232 74l4 2M186 60l5 1M150 98l6 0M96 64l5-2', '#8fcf62', 4) + put([(140, 74, -14, 1.15, 'drum'), (196, 80, 12, 1, 'drum'), (92, 80, 0, .8, 'lemon')])),
    'الدجاج بالكاري': ('#cdb8ff', stew('#f2b21e', ('strip', 5, .95), ('potato', 3, .85), ('herb', 4, .9), body='#ff8fb0')),
    'مرق الفاصوليا الخضراء': ('#ffe3a3', stew('#e4582b', ('gbean', 9, 1.1), ('meat', 2, .95), body='#b79cff')),
    'البرغل باللحم والحمص': ('#bfe9ff', on_rice([(132, 70, -8, 1.2, 'meat'), (170, 62, 10, 1.2, 'meat'), (196, 82, 4, 1.2, 'meat'), (150, 90, 12, 1.2, 'meat')], ('chick', 10, 1), color='#dda24e', grain='#8f5a1c')),
    'الكباب العراقي بالفرن': ('#b9f3cf', plate() + put([(160, 70, 0, 1.15, 'bread'), (156, 76, -6, 1.15, 'kebab'), (162, 96, -6, 1.15, 'kebab'), (166, 118, -6, 1.05, 'kebab'), (246, 98, 0, .95, 'tom'), (74, 104, 0, .95, 'tom'), (238, 118, 0, 1, 'herb')])),
    'القوزي مع الرز': ('#ffe3a3', on_rice([(156, 68, -12, 2, 'shank')], ('nut', 7, 1.1), ('raisin', 3, 1.1), color=YEL[0], grain=YEL[1])),
    'مرق البطاطا باللحم': ('#ffc9d8', stew('#e4582b', ('potato', 7, 1), ('meat', 3, 1), body='#6ee7a8')),
    'الكوسة المحشوة باللحم': ('#cdb8ff', tray('#d9431f') + put([(x, y, 0, 1.05, 'zuc') for x, y in ((86, 66), (150, 66), (214, 66), (106, 90), (170, 90), (234, 90), (86, 114), (150, 114), (214, 114))])),
    'الرز بالروبيان': ('#bfe9ff', on_rice([(124, 78, 0, 1.15, 'shrimp'), (162, 62, 10, 1.15, 'shrimp'), (200, 78, -8, 1.15, 'shrimp'), (160, 96, 6, 1.15, 'shrimp'), (238, 104, 0, .9, 'lemon')], ('herb', 7, .8), color='#ffce6b', grain=YEL[1])),
    'كبة البرغل بالصينية': ('#ffe3a3', tray('#b86a33') + CUTS + put([(x, y, 0, 1, 'nut') for x, y in ((92, 74), (150, 74), (208, 74), (120, 102), (178, 102), (236, 102), (76, 114), (250, 62))])),
    'كبة حلب بالرز': ('#cdb8ff', plate() + put([(112, 110, -6, 1.2, 'kubba'), (164, 116, 4, 1.2, 'kubba'), (214, 108, -4, 1.2, 'kubba'), (136, 84, 5, 1.2, 'kubba'), (190, 82, -5, 1.2, 'kubba'), (160, 58, 0, 1.2, 'kubba'), (92, 86, 0, 1.1, 'herb'), (236, 86, 0, .85, 'lemon')])),
    'شيش طاووق مع الرز': ('#b9f3cf', on_rice([(158, 66, -8, 1.3, 'skewer'), (164, 98, -8, 1.3, 'skewer')])),
    'اللحم بصلصة الفطر': ('#ffc9d8', stew('#dcb98c', ('mush', 6, 1.05), ('meat', 5, 1.1), ('herb', 2, .9))),
    'الدجاج المحشي بالرز': ('#bfe9ff', rice(*YEL) + put([(150, 78, 0, 1.15, 'whole')] + [(82, 100, 0, 1, 'nut'), (104, 118, 20, 1, 'nut'), (150, 124, 0, 1, 'raisin'), (198, 118, 0, 1, 'nut'), (240, 104, 0, 1, 'raisin'), (128, 122, 0, 1, 'raisin')])),
    'المنسف باللحم واللبن': ('#ffe3a3', on_rice([], color=YEL[0], grain=YEL[1]) + SAUCE + put([(126, 66, -14, 1.25, 'shank'), (196, 70, 12, 1.25, 'shank')] + [(98, 100, 10, 1, 'nut'), (136, 106, -20, 1, 'nut'), (180, 108, 15, 1, 'nut'), (222, 100, 0, 1, 'nut'), (160, 86, 0, 1, 'herb'), (240, 88, 0, 1, 'herb')])),
    'مندي الدجاج بالفرن': ('#cdb8ff', on_rice([(160, 72, -4, 1.15, 'whole')], ('raisin', 8, 1.1), color='#ffc04d', grain='#fff0c0')),
    'المجدرة بالعدس والرز': ('#b9f3cf', rice('#c99a5b', '#6d4218') + crumbs(18, '#5a3413', 7) + put([(134, 62, 0, 1.05, 'fried'), (160, 54, 20, 1.05, 'fried'), (186, 62, -10, 1.05, 'fried'), (148, 72, 0, 1.05, 'fried'), (174, 74, 10, 1.05, 'fried')])),
    'الكشري المصري': ('#ffc9d8', bowl('#c99a5b', '#ff8fb0') + pa('M92 70Q110 52 160 52Q212 52 228 72Q206 92 160 92Q112 92 92 70z', '#e4502b') + put([(84, 80, -20, .85, 'tube'), (112, 92, 10, .85, 'tube'), (208, 92, -10, .85, 'tube'), (236, 80, 20, .85, 'tube'), (160, 98, 0, .85, 'tube'), (136, 72, 0, 1.1, 'chick'), (186, 74, 0, 1.1, 'chick'), (160, 82, 0, 1.1, 'chick'), (150, 60, 0, 1, 'fried'), (174, 62, 12, 1, 'fried')])),
    'الملفوف المحشي': ('#bfe9ff', plate() + put([(112, 112, 0, 1.15, 'croll'), (166, 118, 0, 1.15, 'croll'), (216, 110, 0, 1.15, 'croll'), (138, 88, 0, 1.15, 'croll'), (192, 88, 0, 1.15, 'croll'), (164, 64, 0, 1.15, 'croll'), (84, 90, 0, .9, 'lemon'), (242, 86, 0, 1.1, 'herb')])),
    'اللازانيا باللحم': ('#ffe3a3', LAYERS + put([(70, 104, 0, 1.2, 'herb'), (250, 104, 0, 1.2, 'herb')])),
    'صيادية السمك': ('#cdb8ff', on_rice([(130, 78, -8, 1.25, 'fillet'), (194, 84, 8, 1.25, 'fillet'), (150, 56, 0, .95, 'fried'), (174, 58, 14, .95, 'fried'), (162, 100, 0, .95, 'fried'), (238, 106, 0, .85, 'lemon')], ('nut', 6, 1), color='#c98a45', grain='#ffe2b0')),
    'مرق البازلاء بالجزر': ('#ffc9d8', stew('#e4642f', ('pea', 13, 1.15), ('carrot', 7, 1.05), ('meat', 2, .95), body='#ffd23f')),
    'مرق القرنابيط باللحم': ('#b9f3cf', stew('#e4582b', ('caul', 7, 1.05), ('meat', 3, 1), body='#b79cff')),
    'التمن الأحمر مع الدجاج': ('#bfe9ff', on_rice(TWO, ('herb', 3, .9), color=RED[0], grain=RED[1])),
    'الكفتة بالطحينة': ('#ffe3a3', tray('#f3dfb4') + put([(x, y, 0, 1.05, 'finger') for x, y in ((84, 68), (148, 68), (212, 68), (112, 90), (176, 90), (240, 90), (84, 112), (148, 112), (212, 112))]) + ln('M66 80Q100 60 130 80T196 80T256 72M60 104Q100 88 134 104T200 104T262 108', '#fff8e6', 6) + put([(120, 118, 0, .9, 'herb'), (190, 60, 0, .9, 'herb'), (248, 114, 0, .9, 'herb')])),
    'تمن الماش': ('#ffc9d8', rice('#f3e3b0', '#c9a75a') + crumbs(26, '#4f7f35', 7) + put([(146, 58, 0, 1, 'fried'), (172, 58, 14, 1, 'fried'), (160, 70, 0, 1, 'fried')])),
    'معكرونة بالدجاج والكريمة': ('#cdb8ff', plate() + pa('M70 104Q84 62 160 58Q236 62 250 104Q210 128 160 128Q110 128 70 104z', '#fff3d6') + put(spread([(104, 88), (140, 74), (180, 74), (216, 88), (120, 106), (160, 98), (200, 106), (92, 104), (232, 104), (160, 118)], 10, 'tube', 1.05) + [(134, 90, -12, 1.05, 'strip'), (188, 90, 12, 1.05, 'strip'), (160, 70, 4, 1.05, 'strip'), (112, 74, 0, .9, 'mush'), (212, 108, 0, .9, 'mush'), (140, 114, 0, .9, 'herb'), (206, 76, 0, .9, 'herb')])),
}


def svg(name):
    if name not in ART:
        return ''
    back, drawing = ART[name]
    steam = ln('M136 26Q128 19 136 12T136 0M160 24Q152 17 160 10T160-2M184 26Q176 19 184 12T184 0', '#fff', 5) if 'fish' not in drawing else ''
    return ('<svg class="dish" viewBox="0 0 320 170" role="img" aria-label="رسمة %s"><rect width="320" height="170" fill="%s"/>'
            '<g stroke="%s" stroke-width="3" stroke-linejoin="round">%s%s</g></svg>' % (html.escape(name, True), back, INK, steam, drawing))
