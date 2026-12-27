"""prototype of exercise 1: unicycle robots, own radio, no boss. Same rules as in Webots."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import math, random

FIELD = (-7.5, 7.5, -3.6, 3.6)
BALES = [(-1.6, 0.35, 0.6), (1.9, -1.1, 0.5), (2.2, 1.7, 0.5)]
LINE = 6.0
GOAL = (6.2, 0.0)
R = 0.17
VMAX = 0.6


def rules(me, heard, P):
    vx = vy = 0.0
    for o in heard:
        dx, dy = o[0] - me[0], o[1] - me[1]
        d = math.hypot(dx, dy) + 1e-9
        if d < P['space']:
            k = P['sep'] * (P['space'] - d) / P['space']
            vx -= k * dx / d
            vy -= k * dy / d
    if heard:
        n = len(heard)
        vx += P['ali'] * sum(o[2] for o in heard) / n / VMAX
        vy += P['ali'] * sum(o[3] for o in heard) / n / VMAX
        cx = sum(o[0] for o in heard) / n - me[0]
        cy = sum(o[1] for o in heard) / n - me[1]
        vx += P['coh'] * cx
        vy += P['coh'] * cy
    return vx, vy


def sim(seed=1, N=10, T=90, dt=0.032, rec=None, **kw):
    P = dict(
        space=0.9, sep=1.6, ali=0.8, coh=0.35, range=2.5, loss=0.0, know=3, boss=False, dead=None, dead_t=20, every=6, goalw=0.6, cruise=0.4, pred=0, keep=1.0
    )
    P.update(kw)
    rnd = random.Random(seed)
    st = []
    for i in range(N):
        st.append([-6.4 + 0.75 * (i // 4) + rnd.uniform(-0.12, 0.12), -1.1 + 0.75 * (i % 4) + rnd.uniform(-0.12, 0.12), rnd.uniform(-0.6, 0.6), 0.0, 0.0])
    mem = [{} for _ in range(N)]
    cmd = [(0, 0)] * N
    hits = set()
    touch = 0
    near = 9
    t = 0
    k = 0
    arrived = [None] * N
    spread = []
    order = []
    sent = 0
    while t < T:
        t = k * dt
        alive = [not (P['dead'] == i and t >= P['dead_t']) for i in range(N)]
        if k % P['every'] == 0:
            for i in range(N):
                if not alive[i]:
                    continue
                sent += 1
                for j in range(N):
                    if i != j and math.dist(st[i][:2], st[j][:2]) < P['range'] and rnd.random() >= P['loss']:
                        mem[j][i] = (st[i][0], st[i][1], st[i][3] * math.cos(st[i][2]), st[i][3] * math.sin(st[i][2]), t)
            for j in range(N):
                mem[j] = {i: m for i, m in mem[j].items() if t - m[4] <= P['keep']}
        for i in range(N):
            if not alive[i]:
                st[i][3] = 0
                continue
            x, y, th, v, _ = st[i]
            heard = [(o[0] + P['pred'] * o[2] * (t - o[4]), o[1] + P['pred'] * o[3] * (t - o[4]), o[2], o[3]) for o in mem[i].values()]
            vx, vy = rules((x, y), heard, P)
            if i < P['know']:
                vx += P['goalw']
            for bx, by, br in BALES:
                dx, dy = x - bx, y - by
                d = math.hypot(dx, dy)
                gap = d - br - R
                if gap < 0.6:  # slide around: push away and a little to the free side
                    k_ = 1.5 * (0.6 - max(gap, 0)) / 0.6
                    side = 1 if (dx * vy - dy * vx) >= 0 else -1
                    vx += k_ * (dx / d - side * dy / d * 0.8)
                    vy += k_ * (dy / d + side * dx / d * 0.8)
            for wy in (FIELD[2], FIELD[3]):
                g = abs(y - wy)
                if g < 0.6:
                    vy += 1.2 * (0.6 - g) / 0.6 * (1 if wy < 0 else -1)
            sp = max(P['cruise'], min(math.hypot(vx, vy), 1.0)) * VMAX
            e = (math.atan2(vy, vx) - th + math.pi) % (2 * math.pi) - math.pi
            v = sp * max(0, math.cos(e))
            w = max(-2.5, min(2.5, 3 * e)) if sp else 0
            st[i] = [x + v * math.cos(th) * dt, y + v * math.sin(th) * dt, th + w * dt, v, w]
        for i in range(N):
            for j in range(i):
                d = math.dist(st[i][:2], st[j][:2])
                near = min(near, d)
                if d < 2 * R:
                    if (i, j) not in hits:
                        touch += 1
                    hits.add((i, j))
                    ux, uy = (st[i][0] - st[j][0]) / (d + 1e-9), (st[i][1] - st[j][1]) / (d + 1e-9)
                    o = (2 * R - d) / 2
                    st[i][0] += ux * o
                    st[i][1] += uy * o
                    st[j][0] -= ux * o
                    st[j][1] -= uy * o
                elif d > 2 * R + 0.05:
                    hits.discard((i, j))
        live = [s for s, a in zip(st, alive) if a]
        mx = sum(s[0] for s in live) / len(live)
        my = sum(s[1] for s in live) / len(live)
        spread.append(max(math.dist(s[:2], (mx, my)) for s in live))
        vs = [(math.cos(s[2]), math.sin(s[2])) for s in live if s[3] > 0.05]
        order.append(math.hypot(sum(a for a, b in vs), sum(b for a, b in vs)) / len(vs) if vs else 0)
        for i in range(N):
            if arrived[i] is None and st[i][0] > LINE:
                arrived[i] = t
        if rec is not None and k % rec[1] == 0:
            rec[0].append((t, [tuple(s) for s in st], list(alive)))
        k += 1
        if all(a is not None for a, l in zip(arrived, alive) if l):
            break
    na = sum(a is not None for a in arrived)
    return dict(
        arr=na,
        t=round(t, 1),
        bumps=touch,
        near=round(near, 2),
        spread=round(max(spread), 2),
        order=round(sum(order[60:]) / max(1, len(order[60:])), 2),
        sent=sent,
    )


if __name__ == '__main__':
    for name, kw in [
        ('normal', {}),
        ('no sep', dict(sep=0)),
        ('no ali', dict(ali=0)),
        ('no coh', dict(coh=0)),
        ('know1', dict(know=1)),
        ('know5', dict(know=5)),
        ('know0', dict(know=0)),
        ('r1.5', dict(range=1.5)),
        ('r1', dict(range=1.0)),
        ('loss50', dict(loss=0.5)),
        ('loss80', dict(loss=0.8)),
        ('loss90', dict(loss=0.9)),
        ('loss95', dict(loss=0.95)),
        ('dead5', dict(dead=5)),
        ('dead0', dict(dead=0)),
    ]:
        print(f'{name:8s}', *['%(arr)d/%(t)s b%(bumps)d n%(near)s s%(spread)s o%(order)s |' % sim(seed=s, **kw) for s in (1, 2, 3)])
