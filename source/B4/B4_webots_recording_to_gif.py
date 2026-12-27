"""Turns the recordings of the exercise into the animations and stills of the slides.
.venv/bin/python B4/B4_webots_recording_to_gif.py [name ...]     (DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib)

First record (B4_webots_recording.py): see record_all() below, or  .venv/bin/python B4/B4_webots_recording_to_gif.py --record [name ...]"""

import glob
import os
import sys

from B4_draw import *  # noqa: F403
from cv import from_arr
from gif import write_gif
import cv2
import numpy as np

REC = '/tmp/robotics/recordings/B4_'
which = [a for a in sys.argv[1:] if not a.startswith('--')]


def record_all():
    """All recordings, or only those whose names are given after --record"""
    from B4_webots_recording import record as one

    q = lambda s: f'"{s}"'
    record = lambda name, *rest, **more: one(name, *rest, **more) if do(name) else None
    record('both', {}, 5)
    record('pull', {'DOOR': q('pull')}, 5, after=0.3)
    record('arm', {'MOVE': q('arm')}, 5)
    record('wheels', {'MOVE': q('wheels')}, 5, after=0.6)
    record('fall', {'CLOSER': '90'}, 5, after=0.7)
    record('lean', {'CLOSER': '90', 'LEAN': '0.15'}, 5)
    record('wet', {'CLOSER': '60', 'FRICTION': '0.15'}, 5)
    record('balance', {'CLOSER': '90', 'FIRST': q('balance')}, 5)


def frames(name, step, crop=None, width=900, start=0):
    fs = sorted(glob.glob(REC + name + '/*.jpg'))[start::step]
    out = []
    for f in fs:
        im = cv2.imread(f)[..., ::-1]
        if crop:
            x, y, w, h = crop
            im = im[y : y + h, x : x + w]
        out.append(cv2.resize(im, (width, round(width * im.shape[0] / im.shape[1] / 2) * 2), interpolation=cv2.INTER_AREA))
    return out


def label(im, items):
    """items: (x, y, text, size, colour, align)"""
    c = from_arr(im)
    for x, y, t, size, col, al in items:
        c.c.select_font_face('Carlito', 0, 1)
        c.c.set_font_size(size)
        w = c.c.text_extents(t)[4]
        x0 = x - (w / 2 if al == 'c' else w if al == 'r' else 0)
        c.rrect(x0 - 12, y - size * 0.86, w + 24, size * 1.2, 8, fill=WHITE, a=0.88)
        c.text(x, y, t, size, col, bold=True, al=al)
    return c.arr()


def out(name):
    return ROOT + '/animations/' + name + '.gif'


def do(n):
    return not which or n in which


if __name__ == '__main__':
    if '--record' in sys.argv:
        record_all()
        sys.exit()
    CROP = (120, 60, 1000, 602)
    if do('together'):
        f = frames('both', 4, CROP, 900)
        write_gif(f, out('B4_topic1_together'), fps=12.5, colors=96, hold_last=12, hold_first=5, dither='bayer:bayer_scale=4')
    if do('pull'):
        f = frames('pull', 4, (0, 60, 1000, 602), 900)
        write_gif(f, out('B4_topic2_pull'), fps=12.5, colors=96, hold_last=10, dither='bayer:bayer_scale=4')
    if do('fall'):
        c = (150, 60, 700, 602)
        a, b = frames('fall', 3, c, 640), frames('lean', 3, c, 640, start=0)
        n = 62
        k0 = 0
        a = a + [a[-1]] * (n - len(a))
        r = []
        for i in range(n):
            l = label(a[i], [(20, 48, 'upright: it tips', 36, RED, 'l')])
            q = label(b[i], [(20, 48, 'leans by 15 cm', 36, (0.10, 0.45, 0.24), 'l')])
            r.append(np.hstack([l, np.full((l.shape[0], 12, 3), 255, np.uint8), q]))
        write_gif(r, out('B4_topic3_fall_and_lean'), fps=14, colors=110, hold_last=14, dither='bayer:bayer_scale=4')
    if do('opener3'):
        f = frames('fall', 2, (150, 60, 602, 602), 560)
        write_gif(f, out('B4_topic3_opener'), fps=20, colors=110, hold_last=20, dither='bayer:bayer_scale=4')
    if do('stills'):
        P = ROOT + '/pictures/'
        pick = lambda n, k: cv2.imread(sorted(glob.glob(REC + n + '/*.jpg'))[k])[..., ::-1]
        four = [('arm', -1, 'only the arm: stuck'), ('wheels', -1, 'only the wheels: the hand slips off'), ('fall', -1, 'a heavy door: it falls over'), ('wet', -1, 'a wet floor: the wheels slide')]
        W, H = 1000, 602
        big = Cv(2 * W + 20, 2 * H + 20)
        im = np.full((2 * H + 20, 2 * W + 20, 3), 255, np.uint8)
        for i, (n, k, t) in enumerate(four):
            q = pick(n, k)[60:662, 60:1060]
            q = label(q, [(24, 66, t, 54, INK, 'l')])
            y, x = (i // 2) * (H + 20), (i % 2) * (W + 20)
            im[y : y + H, x : x + W] = q
        cv2.imwrite(P + 'B4_opening_four_failures.jpg', im[..., ::-1], [1, 90])
        cv2.imwrite(P + 'B4_topic1_opener.jpg', pick('both', 0)[60:662, 60:760][..., ::-1], [1, 92])
        cv2.imwrite(P + 'B4_topic2_opener.jpg', pick('both', 170)[60:662, 200:900][..., ::-1], [1, 92])
        cv2.imwrite(P + 'B4_topic5_opener.jpg', pick('balance', -1)[60:662, 60:760][..., ::-1], [1, 92])
        cv2.imwrite(P + 'B4_exercise.jpg', pick('both', 130)[..., ::-1], [1, 92])
        cv2.imwrite(P + 'B4_topic3_wet.jpg', pick('wet', -1)[60:662, 60:1060][..., ::-1], [1, 92])
        strip = [pick('both', k)[60:662, 100:1000] for k in (10, 110, 230, 330)]
        cv2.imwrite(P + 'B4_book_strip.jpg', np.vstack([np.hstack(strip[:2]), np.hstack(strip[2:])])[..., ::-1], [1, 90])
        print('stills written')
