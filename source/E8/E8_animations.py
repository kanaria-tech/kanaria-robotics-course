"""Animations of lecture E8, from the recordings of E8_webots_recording.py and the stored tracks.
.venv/bin/python E8/E8_animations.py [name ...]      Recordings: see the table in README.md of this folder"""

import glob
import math
import sys

from E8_draw import *  # noqa: F403
from gif import write_gif

REC = '/tmp/robotics/recordings/E8_'
todo = {}


def gif(f):
    todo[f.__name__] = f
    return f


def shots(name):
    return sorted(glob.glob(REC + name + '/*.jpg'))


def read(f, w=None, crop=None):
    im = cv2.imread(f)[..., ::-1]
    if crop:
        x, y, ww, hh = crop
        im = im[y:y + hh, x:x + ww]
    return cv2.resize(im, None, fx=w / im.shape[1], fy=w / im.shape[1], interpolation=cv2.INTER_AREA) if w else im


def trace(job, robot=0):
    return next(x['trace'] for x in load('E8_webots_tracks.json') if x['job'] == job and x['robot'] == robot)


@gif
def restart():
    """E8_topic2_restart.gif: the cheapest list at the ramp, and the voltage of its battery."""
    T = trace('2 cheapest list, 6 m')
    F = shots('ramp_cheap')                                     # one picture every 48 ms
    t0, t1 = 8.0, 14.4
    fr = []
    W = 1000
    for k in range(int(t0 / 0.048), int(t1 / 0.048), 2):
        t = (k + 1) * 0.048
        im = read(F[k], W, (0, 90, 1164, 470))
        h = im.shape[0]
        c = Cv(W, h + 300)
        put(c, im, 0, 0)
        a = Axes(c, 90, h + 62, 880, 168, (t0, t1), (2, 7), range(8, 15), (3, 5, 7), '', 'Battery voltage (V) and time (s)', 26)
        c.line([(a.x0, a.Y(4.5)), (a.x0 + a.w, a.Y(4.5))], ACT, 3, dash=[12, 9])
        c.text(a.x0 + 8, a.Y(4.5) + 28, 'restart below 4.5 V', 26, ACT)
        q = [p for p in T if t0 <= p[0] <= t]
        if len(q) > 1:
            a.plot([p[0] for p in q], [p[3] for p in q], DAMB, 4)
            c.circ(a.X(q[-1][0]), a.Y(q[-1][3]), 8, fill=DAMB)
        fr.append(c.arr())
    write_gif(fr, AN + 'E8_topic2_restart.gif', 10, 120, hold_last=12)


@gif
def up():
    """E8_topic3_wheels_up.gif: the first start, wheels in the air."""
    F = shots('up2')
    fr = [read(f, 900) for f in F[90:190:3]]
    write_gif(fr, AN + 'E8_topic3_wheels_up.gif', 16, 120)


@gif
def left():
    """E8_topic4_left.gif: robots 1, 4 and 6 from above."""
    N = [(1, 'Robot A'), (4, 'Robot B'), (6, 'Robot C')]        # the letters hide the numbers of the exercise
    T = [trace(f'sick {n} drive') for n, _ in N]
    fr = []
    W, kx, ky = 1400, 262, 215
    H_ = 840
    for t in np.arange(0, 15.0, 0.15):
        c = Cv(W, H_)
        for i, (tr, (n, name)) in enumerate(zip(T, N)):
            y0 = 140 + 280 * i
            X, Y = lambda x: 215 + kx * x, lambda y, y0=y0: y0 - ky * y
            c.rrect(X(-0.2), Y(0.55), kx * 4.65, 1.1 * ky, 4, fill=PALE)
            for v in (0.55, -0.55):
                c.line([(X(-0.2), Y(v)), (X(4.45), Y(v))], INK, 4)
            c.line([(X(0), Y(0)), (X(4.4), Y(0))], LINE, 4, dash=[14, 14])
            c.text(10, y0 + 14, name, 38, INK, True)
            q = [p for p in tr if p[0] <= t] or tr[:1]
            c.line([(X(p[1]), Y(p[2])) for p in q], ACT, 6)
            if len(q) > 3:
                th = math.atan2(q[-1][2] - q[-4][2], max(1e-6, q[-1][1] - q[-4][1])) if q[-1][1] - q[-4][1] > 0.002 else None
            if len(q) <= 3 or th is None:
                e = [(b[2] - a[2], b[1] - a[1]) for a, b in zip(q, q[4:]) if b[1] - a[1] > 0.01]
                th = math.atan2(*e[-1]) if e else 0.0
            c.bot(X(q[-1][1]), Y(q[-1][2]), -th, 30)
        fr.append(c.arr())
    write_gif(fr, AN + 'E8_topic4_left.gif', 12, 60, hold_last=20)


@gif
def arrives():
    """E8_topic5_opener.gif: Bookworm comes to the table and stops."""
    F = shots('table2')                                         # one picture every 40 ms
    fr = [read(f, 760, (330, 0, 662, 662)) for f in F[330:468:2]]
    write_gif(fr, AN + 'E8_topic5_opener.gif', 12, 130, hold_last=14)


@gif
def exercise():
    """E8_exercise.gif: the whole way."""
    F = shots('good_long')                                      # one picture every 100 ms
    fr = [read(f, 1100, (0, 60, 1164, 400)) for f in F[20:165:2]]
    k = 45                                                      # begins on the ramp: the first picture is also the printed one
    fr = fr[k:] + fr[:k]
    write_gif(fr, AN + 'E8_exercise.gif', 12, 130)


@gif
def stills():
    """Single pictures: E8_topic3_simulator.jpg, E8_topic4_opener.jpg, E8_topic4_push.jpg, E8_G8_simulator.jpg."""
    save(read(shots('ramp_good')[262], None, (0, 60, 1164, 560)), 'E8_topic3_simulator.jpg')
    F = shots('behind4')
    im = read(F[-3], None, (251, 0, 662, 662))
    save(im[:520], 'E8_topic4_opener.jpg')
    save(read(shots('push')[70], None, (100, 60, 1064, 560)), 'E8_topic4_push.jpg')


if __name__ == '__main__':
    for n in sys.argv[1:] or todo:
        todo[n]()
