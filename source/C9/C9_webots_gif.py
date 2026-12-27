"""Animations from the exercise C9_take_the_gap, recorded in a hidden Webots.
    .venv/bin/python C9/C9_webots_gif.py"""

import glob
import tempfile

import cv2
import numpy as np
from C9_draw import *
from C9_webots_pictures import photos

VIEW = ('26 -34 20', '-0.156100 0.050349 0.986457 2.525493', '0.9')


def record(first, last, every, values):
    d = tempfile.mkdtemp(prefix='rec.', dir=ROOT + '/../work/tmp/C9')
    photos(d, first, last, every, values, VIEW)
    return [cv2.imread(f)[..., ::-1] for f in sorted(glob.glob(d + '/*.jpg'))]


def join():
    """ride 3 of the exercise as delivered but with a gap of 6 s: opener of topic C9.4 (nearly square) and the exercise slide"""
    ims = record(560, 960, 4, {'GAP': '6.0'})
    out = []
    for im in ims:
        h, w = im.shape[:2]
        im = im[int(h * 0.06):, :]            # without the line of text
        h = im.shape[0]
        cw = int(h * 1140 / 1180)
        x0 = int((w - cw) * 0.62)
        out.append(cv2.resize(im[:, x0:x0 + cw], (1140, 1180), interpolation=cv2.INTER_CUBIC))
    gif(out[4:58], 'C9_topic4_opener.gif', 7, colors=110, dither='none')   # one car passes, the taxi joins; 1.4 times as fast as in reality
    gif([f[330:1040] for f in out[4:58]], 'C9_exercise_webots.gif', 7, colors=110, dither='none')   # the same, lower, for the exercise slide


if __name__ == '__main__':
    join()
