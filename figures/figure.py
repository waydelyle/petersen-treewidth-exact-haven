"""Render the two finite checks for P(22, 3) from its verified certificate."""
import gzip
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent

with gzip.open(ROOT / 'certificates' / 'proofs' / 'P22_3.cert.gz', 'rt', encoding='ascii') as f:
    data = f.read().splitlines()
start = data.index('D 11') + 1
paths = [list(map(int, r.split())) for r in data[start:start + 8]]
cases = [list(map(int, r.split())) for r in data[data.index('HITS') + 1:]]
hit = next(x for x in cases if x[1] == 1)

im = Image.new('RGB', (2400, 1540), 'white')
d = ImageDraw.Draw(im)
navy = '#142B42'
muted = '#455B70'
teal = '#006C6B'
rust = '#AA431F'
light = '#EAF3F3'


def label(x, y, s, size=38, c=navy, bold=False, anchor='lm'):
    p = Path('/System/Library/Fonts/Supplemental') / ('Arial Bold.ttf' if bold else 'Arial.ttf')
    if not p.exists():
        p = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
    d.text((x, y), s, font=ImageFont.truetype(str(p), size), fill=c, anchor=anchor)


def dot(x, y, r, c):
    d.ellipse((x - r, y - r, x + r, y + r), fill=c)


label(94, 80, 'How P(22, 3) reaches treewidth and pathwidth 8', 58, navy, True)
label(2305, 84, 'k >= 2   /   HAVEN OF ORDER 9', 33, teal, True, 'rm')
d.line((95, 152, 2305, 152), navy, 4)

label(95, 218, 'A    Eight routes between two intact blocks', 48, navy, True)
label(95, 283, 'Each gap carries one outer route and three inner routes. The shaded columns repeat block A.', 39, muted)

for x, name in [(360, 'Block A'), (1280, 'Block B'), (2200, 'Block A')]:
    d.rounded_rectangle((x - 100, 344, x + 100, 887), 16, light)
    label(x, 391, name, 38, teal, True, 'mm')
for x, text in [(820, 'First gap'), (1740, 'Second gap')]:
    label(x, 391, text, 36, muted, False, 'mm')

for row in range(4):
    y = 500 + row * 110
    label(95, y, 'Outer' if row == 0 else 'Inner', 37, muted)
    color = rust if not row else navy
    for j in [0, 1]:
        path = paths[row + j * 4]
        a = 360 + 920 * j
        # Each pair of route ends in the center is displayed separately.
        lo = a + (49 if j else 0)
        hi = a + 920 - (49 if not j else 0)
        d.line((lo, y, hi, y), color, 6)
        for h, v in enumerate(path):
            x = round(lo + (hi - lo) * h / (len(path) - 1))
            dot(x, y, 35, teal if h in [0, len(path) - 1] else color)
            label(x, y, str(v % 22), 32, 'white', True, 'mm')

label(95, 951, 'Numbers give indices modulo 22. Terminals may repeat inside a block. Route interiors are disjoint.', 38, muted)
d.line((95, 1014, 2305, 1014), '#B8C7CD', 3)

label(95, 1081, 'B    When eight deletions meet every block', 48, navy, True)
label(95, 1148, 'Discard both vertices at each marked index. The remaining runs connect by inner edges of length 3.', 39, muted)

X = lambda i: 150 + 100 * i
Y = 1335
for i in range(21):
    if i not in hit and i + 1 not in hit:
        d.line((X(i), Y, X(i + 1), Y), teal, 10)
for h in hit[2:]:
    a = h - 2
    d.arc((X(a), Y - 110, X(a + 3), Y + 110), 180, 360, fill=navy, width=7)
for i in range(22):
    x = X(i)
    if i in hit:
        for s in [-1, 1]:
            d.line((x - 20, Y - 20 * s, x + 20, Y + 20 * s), rust, 9)
    else:
        dot(x, Y, 19, teal)
    label(x, Y + 62, str(i), 34, muted, False, 'mm')

label(95, 1480, f'One of {len(cases)} patterns with index 0 marked. Arcs show a sufficient set of bridges. Each dot represents a surviving spoke.', 35, muted)
im.save(ROOT / 'figures' / 'diagnostic.png', dpi=(300, 300))
