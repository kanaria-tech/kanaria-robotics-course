import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path[:0] = [(ROOT + '/lib'), (ROOT + '/B2')]
from PIL import Image
import numpy as np


def sheet(out, items, cols, w):
    ims = []
    for p, ks in items:
        g = Image.open(p)
        n = getattr(g, 'n_frames', 1)
        for k in ks:
            g.seek(min(n - 1, int(k * (n - 1))))
            im = g.convert('RGBA')
            bg = Image.new('RGBA', im.size, (246, 246, 246, 255))
            bg.alpha_composite(im)
            im = bg.convert('RGB')
            im = im.resize((w, int(im.height * w / im.width)))
            ims.append(im)
    rows = [ims[i : i + cols] for i in range(0, len(ims), cols)]
    H = [max(i.height for i in r) for r in rows]
    o = Image.new('RGB', (cols * w, sum(H)), (255, 255, 255))
    y = 0
    for r, h in zip(rows, H):
        for j, i in enumerate(r):
            o.paste(i, (j * w, y))
        y += h
    o.save(out, quality=88)


if __name__ == '__main__':
    G = ROOT + '/animations/'
    out, cols, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    it = []
    for a in sys.argv[4:]:
        n, *k = a.split(':')
        it.append((n if n[0] == '/' else G + n, tuple(float(q) for q in (k[0].split(',') if k else ['0']))))
    sheet(out, it, cols, w)
