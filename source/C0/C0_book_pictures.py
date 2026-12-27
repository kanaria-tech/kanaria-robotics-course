"""Pictures of the chapter: copies of the pictures of the slides, the first frame of the animations (it shows the result), and three pictures that the slides
show as a film.   .venv/bin/python C0/C0_book_pictures.py   ->  book/fig/C0/"""
import os
import re
import shutil
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = sys.argv[:1] + ['nothing']                          # the animations are imported for their helpers, not drawn again
from C0_draw import *  # noqa: E402,F403
from C0_animations import SMALL, grid, step_grid  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(ROOT), 'book/fig/C0')
os.makedirs(OUT, exist_ok=True)


MADE = []


def keep(c, name):
    MADE.append(name)
    save(c, 'book_' + name)
    shutil.move(f'{ROOT}/pictures/C0_book_{name}.png', f'{OUT}/{name}.png')


# FIGURE book/fig/C0/opening_steps.png : the five steps side by side
p = picture(1, first('bite'))
_, _, raw, white, things = see(p, COL)
t = max(things, key=lambda q: q.area)
c = Cv(2140, 496)
k = 400 / 128
hull = cv2.convexHull(np.array([(x, y) for y, a, b in t.runs for x in (a, b + 1) for y in (y, y + 1)], np.float32))[:, 0]
rows = [('1  numbers', '12,288 pixels', arr(p)), ('2  white or black', 'one comparison', bw(mask_of(raw))), ('3  clean', 'crumbs do not count', coloured([t])), ('4  measure', f'{num(t.area)} mm²', coloured([t])), ('5  decide', 'off the belt', coloured([t]))]
for i, (a, b, im) in enumerate(rows):
    x = 6 + 428 * i
    c.rrect(x, 4, 416, 488, 16, fill=LT)
    c.text(x + 10, 60, a, 40, INK, True)
    put(c, im, x + 8, 96, k)
    if i > 2:
        c.line([(x + 8 + u * k, 96 + v * k) for u, v in hull], ACT, 6, close=True)
        X, Y = x + 8 + (t.x / 1.5 + 64) * k, 96 + (48 - t.y / 1.5) * k
        c.circ(X, Y, 11, fill=WHITE, stroke=INK, w=3)
        if i == 4:
            glove(c, X + 44, Y, 46, math.pi, 2.4)
    c.text(x + 10, 460, b, 36, INK)
keep(c, 'opening_steps')

# FIGURE book/fig/C0/topic3_openclose.png : both orders of shrink and grow, three pictures each
c = Cv(2140, 1010)
s = 25
for r, (order, name) in enumerate(((('shrink', 'grow'), 'opening'), (('grow', 'shrink'), 'closing'))):
    a = SMALL
    b = step_grid(a, order[0])
    d = step_grid(b, order[1])
    for i, (m, old, title) in enumerate(((a, None, 'the picture'), (b, a, order[0]), (d, b, f'then {order[1]}: {name}'))):
        x, y = 6 + 716 * i, 6 + 505 * r
        c.rrect(x, y, 698, 490, 16, fill=LT)
        c.text(x + 24, y + 52, title, 38, INK, True)
        grid(c, m, old, x + 24, y + 74, s)
        if old is not None:
            word, col = (('taken away', ACT) if order[i - 1] == 'shrink' else ('added', AMB))
            c.rrect(x + 480, y + 24, 30, 30, 4, fill=col)
            c.text(x + 520, y + 51, word, 34, GRY)
keep(c, 'topic3_openclose')

# copies: everything that the chapter names and that is not there yet
tex = os.path.join(os.path.dirname(ROOT), 'book/chapters/C0.tex')
names = re.findall(r'\{([A-Za-z0-9_]+)\.png\}', open(tex, encoding='utf8').read()) if os.path.exists(tex) else []
for n in names:
    if n in MADE:
        continue
    png, gifs = f'{ROOT}/pictures/C0_{n}.png', f'{ROOT}/animations/C0_{n}.gif'
    if os.path.exists(png):
        shutil.copyfile(png, f'{OUT}/{n}.png')
    elif os.path.exists(gifs):
        Image.open(gifs).convert('RGB').save(f'{OUT}/{n}.png')
    elif not os.path.exists(f'{OUT}/{n}.png'):
        print('no picture for', n)
print(len(names), 'pictures in the chapter')
