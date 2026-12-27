"""shared drawing helpers of module D2"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path.insert(0, (ROOT + '/webots_exercises/D2_1_too_weak/controllers/swing_up'))
from canvas2d import *
import numpy as np, math, json, pickle, random
from practice import move, MOVES, Table
from gif import write_gif

do = do_(sys.argv[1:])
R2 = ROOT + '/D2/'
PI = math.pi
WH3 = (1, 1, 1)
E = np.load(R2 + 'intermediate/e8.npz')
QN = E['n']
QQ = E['q']
CUR = E['c']
CELL = lambda a, w: Table.cell(None, a, w)


def life(Q, T=200, q0=-PI / 2 - 0.03, w0=0.0, sub=10, rnd=0.0, seed=0):
    """angle, speed, torque, every 5 ms (sub=1) or every 50 ms"""
    a, w = q0, w0
    o = []
    rng = random.Random(seed)
    for t in range(T):
        u = MOVES[int(np.argmax(Q[CELL(a, w)]))] if rng.random() >= rnd else rng.choice(MOVES)
        for k in range(10):
            if k % sub == 0:
                o.append((a, w, u))
            w += (u - 1.2 * 9.81 * 0.3 * math.cos(a) - 0.1 * w) / (0.1067 * 1.2) * 0.005
            a += w * 0.005
    return np.array(o)


def arm(c, o, L, a, col=ACT, u=None, al=1.0, post=True, wd=0.10, box=AMB, dark=False):
    """a: 0 horizontal right, -pi/2 down"""
    x, y = o
    ex, ey = x + L * math.cos(a), y - L * math.sin(a)
    if post:
        c.line([(x, y), (x, y + L * 1.18)], (0.55, 0.62, 0.68) if dark else GRY, L * 0.07)
        c.line([(x - L * 0.3, y + L * 1.18), (x + L * 0.3, y + L * 1.18)], (0.55, 0.62, 0.68) if dark else GRY, L * 0.07)
    c.line([(x, y), (ex, ey)], col, L * wd, al)
    n = (math.sin(a), math.cos(a))
    s = L * 0.12
    d = (math.cos(a), -math.sin(a))
    P = [(ex + s * (i * d[0] + j * n[0]), ey + s * (i * d[1] + j * n[1])) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    poly(c, P, box, al)
    c.circ(x, y, L * 0.10, fill=INK if not dark else (0.8, 0.85, 0.88))
    if u:
        r = L * 0.34
        sg = 1 if u > 0 else -1
        a0 = -PI * 0.15 * sg + (0 if sg > 0 else PI)
        a1 = a0 + sg * PI * 1.1
        arc(c, o, r, a0, a1, THINK, max(4, L * 0.045), al)
        e = (x + r * math.cos(a1), y - r * math.sin(a1))
        t = (-math.sin(a1) * sg, -math.cos(a1) * sg)
        q = L * 0.12
        poly(c, [(e[0] + t[0] * q, e[1] + t[1] * q), (e[0] + t[1] * q * 0.7, e[1] - t[0] * q * 0.7), (e[0] - t[1] * q * 0.7, e[1] + t[0] * q * 0.7)], THINK, al)
    return ex, ey


def lerp(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


_st = [(0, (0.13, 0.19, 0.24)), (0.35, (0.36, 0.32, 0.72)), (0.7, (0.89, 0.34, 0.18)), (1.0, (0.97, 0.76, 0.36))]


def heat(v):
    v = np.clip(np.asarray(v, float), 0, 1)
    o = np.zeros(v.shape + (3,))
    for (a, ca), (b, cb) in zip(_st[:-1], _st[1:]):
        m = (v >= a) & (v <= b)
        t = ((v - a) / (b - a))[..., None]
        o = np.where(m[..., None], np.array(ca) * (1 - t) + np.array(cb) * t, o)
    return o


def paste(arr, img, x, y):
    arr[y : y + img.shape[0], x : x + img.shape[1]] = img


def big_cells(M, px):
    return np.kron(M, np.ones((px, px, 1)))


def vmap(Q, px, lo=-20, hi=0, new=(0.90, 0.92, 0.94)):
    """36 angles across, 25 speeds up -> picture; cells that were never tried are light"""
    V = Q.max(1).reshape(36, 25)
    T = (np.abs(Q).sum(1) > 0).reshape(36, 25)
    im = heat((V - lo) / (hi - lo))
    im[~T] = new
    return (big_cells(im.transpose(1, 0, 2)[::-1], px) * 255).astype(np.uint8)


def pmap(Q, px, new=(0.90, 0.92, 0.94)):
    A = Q.argmax(1).reshape(36, 25)
    T = (np.abs(Q).sum(1) > 0).reshape(36, 25)
    C = np.array([[0.36, 0.32, 0.72], [0.80, 0.84, 0.87], [0.89, 0.34, 0.18]])
    im = C[A]
    im[~T] = new
    return (big_cells(im.transpose(1, 0, 2)[::-1], px) * 255).astype(np.uint8)


def mpos(a, w, px):
    return ((a + PI / 2) / (2 * PI) % 1 * 36 * px, (25 - (min(10.9, max(-10.9, w)) + 11) / 22 * 25) * px)


def car(c, x, y, h, s, col=ACT):
    k = c.c
    k.save()
    k.translate(x, y)
    k.rotate(-h)
    for sg in (-1, 1):
        c.rrect(-s * 0.45, sg * s * 0.42 - s * 0.12, s * 0.5, s * 0.24, 2, fill=INK)
    c.rrect(-s * 0.55, -s * 0.36, s * 1.25, s * 0.72, s * 0.16, fill=col)
    c.rrect(s * 0.1, -s * 0.24, s * 0.3, s * 0.48, s * 0.08, fill=WHITE)
    k.restore()
