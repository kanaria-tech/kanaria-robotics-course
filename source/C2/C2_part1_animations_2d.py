import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json

do = do_(sys.argv[1:])
# ---- two integrators, a swinging pendulum

# FIGURE C2_part1_slide07_topic1_pend.gif
#        C2, part 1, "Two pendulums, one small difference" | topic C2.1 Inside a simulator
#        only this one: python3 C2/C2_part1_animations_2d.py pend
if do('pend'):
    W, H = 1240, 640
    L = 1.0
    g_ = 9.81
    dt = 0.01
    T = 20.0
    N = 126
    st = {'e': [1.0, 0.0], 's': [1.0, 0.0]}
    fr = []
    E = {'e': [], 's': []}
    tr = {'e': [], 's': []}
    per = int(round(T / (N - 1) / dt))
    for k in range(N):
        for q in range(per if k else 0):
            for m in 'es':
                th, w = st[m]
                a = -g_ / L * s_(th)
                st[m] = [th + dt * w, w + dt * a] if m == 'e' else [th + dt * (w + dt * a), w + dt * a]
        c = Cv(W, H)
        for i, (m, t1, t2, col) in enumerate(
            (('e', 'With the old speed', 'the explicit way', ACT), ('s', 'With the new speed', 'the semi-implicit way', GRN))
        ):
            x = i * 400
            panel(c, x, 380, H, t1, t2)
            o = (x + 190, 325)
            th, w = st[m]
            e = 0.5 * w * w * L * L + g_ * L * (1 - c_(th))
            E[m].append(e)
            p = (o[0] + 152 * s_(th), o[1] + 152 * c_(th))
            tr[m].append(p)
            c.circ(*o, 152, stroke=LINE, w=2)
            for j, q in enumerate(tr[m][-9:-1]):
                c.circ(*q, 16, fill=col, a=0.05 + 0.03 * j)
            c.line([o, p], INK, 7)
            c.circ(*o, 10, fill=INK)
            c.circ(*p, 25, fill=col)
            c.text(x + 24, 560, 'swings up to', 29, GRY)
            amp = math.degrees(math.acos(max(-1, 1 - e / (g_ * L)))) if e < 2 * g_ * L else 180
            c.text(x + 24, 612, f'{amp:.0f}°' if amp < 180 else 'over the top', 46, col, True)
        c.rrect(801, 1, 438, H - 2, 18, fill=LT)
        c.text(824, 46, 'Energy', 35, INK, True)
        c.text(824, 84, 'it should stay at 100%', 29, GRY)
        X = lambda k: 850 + k / (N - 1) * 360
        Y = lambda v: 540 - v / 400 * 400
        [c.line([(850, Y(v)), (1210, Y(v))], LINE, 2) for v in (100, 200, 300, 400)]
        [c.text(842, Y(v) + 10, str(v), 24, GRY, False, 'r') for v in (100, 200, 300, 400)]
        c.line([(850, 140), (850, 540), (1210, 540)], GRY, 3)
        for m, col in (('s', GRN), ('e', ACT)):
            if len(E[m]) > 1:
                c.line([(X(j), Y(v / E[m][0] * 100)) for j, v in enumerate(E[m])], col, 6)
        c.text(824, 600, f'{k*per*dt:.0f} s', 34, INK, True)
        c.text(1216, 600, f'{E["e"][-1]/E["e"][0]*100:.0f}%', 38, ACT, True, 'r')
        fr.append(c.arr())
    print('explicit end %', E['e'][-1] / E['e'][0] * 100)
    write_gif(fr, GIF + 'C2_part1_slide07_topic1_pend.gif', 14, 64, dither='none', hold_last=30)
# ---- broad phase and narrow phase

# FIGURE C2_part1_slide10_topic1_coll.gif
#        C2, part 1, "Who touches whom?" | topic C2.1 Inside a simulator
#        only this one: python3 C2/C2_part1_animations_2d.py coll
if do('coll'):
    W, H = 1240, 640
    r = np.random.default_rng(4)
    n = 14
    P = np.c_[r.uniform(70, 770, n), r.uniform(130, 560, n)]
    V = r.uniform(-1, 1, (n, 2)) * 4.6
    S = r.uniform(26, 46, n)
    kind = r.integers(0, 2, n)
    A = r.uniform(0, 3, n)
    fr = []
    N = 140
    cols = [SENSE, THINK, (0.20, 0.42, 0.62), (0.55, 0.62, 0.68)]

    def shape(i):
        if kind[i] == 0:
            return None
        a = A[i]
        h = S[i]
        return [tuple(P[i] + np.array(rot(q, a))) for q in ((-h, -h * 0.62), (h, -h * 0.62), (h, h * 0.62), (-h, h * 0.62))]

    def poly_hit(a, b):
        for pg in (a, b):
            for i in range(len(pg)):
                e = np.subtract(pg[(i + 1) % len(pg)], pg[i])
                n_ = np.array([-e[1], e[0]])
                pa = [np.dot(n_, q) for q in a]
                pb = [np.dot(n_, q) for q in b]
                if max(pa) < min(pb) or max(pb) < min(pa):
                    return False
        return True

    def circ(i):
        return [tuple(P[i] + S[i] * np.array((c_(t), s_(t)))) for t in np.linspace(0, 2 * pi, 17)[:-1]]

    for f in range(N):
        P += V
        A += 0.02
        for i in range(n):
            for q, (lo, hi) in enumerate(((55, 790), (140, 580))):
                if P[i, q] < lo or P[i, q] > hi:
                    V[i, q] *= -1
                    P[i, q] = np.clip(P[i, q], lo, hi)
        pg = [shape(i) or circ(i) for i in range(n)]
        bb = [(min(q[0] for q in g), min(q[1] for q in g), max(q[0] for q in g), max(q[1] for q in g)) for g in pg]
        near = []
        hit = []
        for i in range(n):
            for j in range(i):
                a, b = bb[i], bb[j]
                if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                    near.append((i, j))
                    poly_hit(pg[i], pg[j]) and hit.append((i, j))
        c = Cv(W, H)
        c.rrect(1, 1, 838, H - 2, 18, fill=LT)
        c.text(24, 46, 'Who could touch whom?', 35, INK, True)
        hs = {q for p in near for q in p}
        ht = {q for p in hit for q in p}
        for i in range(n):
            poly(c, pg[i], ACT if i in ht else cols[i % 4], 1 if i in ht else 0.85)
            b = bb[i]
            c.rrect(b[0] - 3, b[1] - 3, b[2] - b[0] + 6, b[3] - b[1] + 6, 4, stroke=AMB if i in hs else GRY, lw=5 if i in hs else 1.5)
        c.rrect(860, 1, 379, H - 2, 18, fill=LT)
        for y, l, v, col in (
            (60, 'pairs of objects', n * (n - 1) // 2, INK),
            (240, 'frames overlap: look closer', len(near), (0.72, 0.46, 0.05)),
            (420, 'really touching', len(hit), ACT),
        ):
            c.text(884, y, l, 30, GRY)
            c.text(884, y + 86, str(v), 84, col, True)
        fr.append(c.arr())
    k = 70
    write_gif(fr[k:] + fr[:k], GIF + 'C2_part1_slide10_topic1_coll.gif', 16, 64, dither='none')
# ---- tunnelling

# FIGURE C2_part1_slide13_topic1_tunnel.gif
#        C2, part 1, "The ball that missed the wall" | topic C2.1 Inside a simulator
#        only this one: python3 C2/C2_part1_animations_2d.py tunnel
if do('tunnel'):
    W, H = 1240, 640
    fr = []
    v = 40.0
    R = 0.05
    wall = (2.0, 0.02)
    N = 80
    rows = [
        (
            0.016,
            '16 ms',
        ),
        (0.004, '4 ms'),
        (0.0005, '0.5 ms'),
    ]
    X = lambda x: 60 + x * 250
    Tm = 0.115
    for f in range(N):
        c = Cv(W, H)
        t = f / (N - 1) * Tm
        for r_, (dt, l) in enumerate(rows):
            y = r_ * 214
            c.rrect(1, y + 1, 1238, 204, 18, fill=LT)
            c.text(24, y + 44, f'time step {l}', 33, INK, True)
            c.text(24, y + 80, f'{v*dt*100:.0f} cm per step', 28, GRY)
            yy = y + 138
            c.rrect(X(wall[0]), y + 20, max(6, wall[1] * 250), 168, 2, fill=INK)
            pos = []
            x = 0.25 + 0.013
            vv = v
            hit = False
            for i in range(int(t / dt + 1e-9) + 1):
                pos.append(x)
                nx = x + vv * dt
                if not hit and vv > 0 and abs(nx - (wall[0] + wall[1] / 2)) < R + wall[1] / 2:
                    hit = True
                    vv = -v * 0.5
                    pos.append(nx)
                x = nx
            step = max(1, len(pos) // 60)
            for q in pos[:-1][::step]:
                c.circ(X(q), yy, R * 250, fill=ACT if not hit else SENSE, a=0.22)
            if X(pos[-1]) < 1230:
                c.circ(X(pos[-1]), yy, R * 250 + 2, fill=ACT if not hit else SENSE)
            if t > 0.072:
                c.text(
                    1216,
                    y + 46,
                    ('contact found, this time' if r_ == 1 else 'contact found') if hit else 'no contact found',
                    33,
                    GRN if hit else ACT,
                    True,
                    'r',
                )
        fr.append(c.arr())
    write_gif(fr, GIF + 'C2_part1_slide13_topic1_tunnel.gif', 14, 48, dither='none', hold_last=26)
