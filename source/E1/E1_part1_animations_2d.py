import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import pickle, random, json

do = do_(sys.argv[1:])
W = 1240
ease = lambda u: (lambda v: v * v * (3 - 2 * v))(min(max(u, 0), 1))


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def cross(c, x, y, r, col=ACT, w=7):
    c.line([(x - r, y - r), (x + r, y + r)], col, w)
    c.line([(x - r, y + r), (x + r, y - r)], col, w)


def clip(c, x, y, w, h):
    c.c.save()
    c.c.rectangle(x, y, w, h)
    c.c.clip()


def un(c):
    c.c.restore()


def boids(N, m, box=(10, 8), seed=2, r=1.6, space=0.55, v=1.6, dt=0.05, sep=2.2, ali=1.2, coh=0.7, warm=200):
    g = np.random.default_rng(seed)
    p = g.random((N, 2)) * np.array(box) * 0.5 + np.array(box) * 0.25
    a = g.random(N) * 0.8
    V = np.c_[np.cos(a), np.sin(a)] * v
    out = []
    for k in range(m + warm):
        d = p[None] - p[:, None]
        D = np.linalg.norm(d, axis=2) + 1e-9
        A = (D < r) & (D > 1e-6)
        S = (D < space) & (D > 1e-6)
        n = np.maximum(A.sum(1), 1)[:, None]
        f = -sep * (d * (S / D * (1 - D / space))[..., None]).sum(1) * 3 + ali * ((A @ V) / n - V) * (A.any(1)[:, None]) + coh * ((d * A[..., None]).sum(1) / n)
        for i in (0, 1):
            f[:, i] += 3.0 * np.maximum(0, 1.9 - p[:, i]) - 3.0 * np.maximum(0, p[:, i] - (box[i] - 1.9))
        V = V + f * dt
        sp = np.linalg.norm(V, axis=1)[:, None]
        V = V / sp * np.clip(sp, 0.8 * v, 1.15 * v)
        p = p + V * dt
        if k >= warm:
            out.append((p.copy(), V.copy()))
    return out


def dart(c, x, y, a, r, col, al=1):
    poly(
        c,
        [
            (x + r * 1.5 * c_(a), y + r * 1.5 * s_(a)),
            (x + r * c_(a + 2.5), y + r * s_(a + 2.5)),
            (x + r * 0.4 * c_(a + pi), y + r * 0.4 * s_(a + pi)),
            (x + r * c_(a - 2.5), y + r * s_(a - 2.5)),
        ],
        col,
        al,
    )


# ------------------------------------------------------------ film or flock

# FIGURE E1_part1_slide04_opening_two.gif
#        E1, part 1, slide 4 "The same evening sky, two different ideas" | Opening | book: Figure 34.1 (page 516)
#        only this one: python3 E1/E1_part1_animations_2d.py two
if do('two'):
    H = 640
    N = 100
    fr = []
    M = 96
    B = boids(110, M * 2, (10, 8), seed=5)
    PN = 600
    star = []
    [
        star.append(
            (lambda a, r: (r * s_(a), -r * c_(a)))(
                2 * pi * i / N,
                (1 if True else 0)
                * (
                    1.0 - 0.52 * abs(((i * 5 / N) % 1) * 2 - 1 if ((i * 5 / N) % 1) >= 0.5 else 1 - ((i * 5 / N) % 1) * 2 - 0)
                    if False
                    else 1.0 - 0.5 * (1 - abs(1 - 2 * ((i * 5 / N) % 1)))
                ),
            )
        )
        for i in range(N)
    ]
    circ = [(s_(2 * pi * i / N), -c_(2 * pi * i / N)) for i in range(N)]
    for k in range(M):
        c = Cv(W, H)
        t = k / M
        u = ease((s_(2 * pi * t - pi / 2) + 1) / 2 * 1.4 - 0.2)
        ro = 2 * pi / 5 * ease(t)
        for x0, t1, t2 in ((0, 'A film', 'every path was written before'), (640, 'A flock', 'every bird decides for itself')):
            c.rrect(x0, 0, PN, H, 18, fill=DK)
            c.text(x0 + 26, 50, t1, 36, WHITE, True)
            c.text(x0 + 26, 86, t2, 29, (0.72, 0.79, 0.84))
        for i in range(N):
            x = circ[i][0] * (1 - u) + star[i][0] * u
            y = circ[i][1] * (1 - u) + star[i][1] * u
            x, y = rot((x, y), ro)
            if i == 37:
                continue  # one light has failed: nobody fills the hole
            hue = mix((1, 0.78, 0.35), (1, 0.45, 0.35), u)
            X, Y = 300 + x * 215, 360 + y * 215
            c.circ(X, Y, 9, fill=hue, a=0.22)
            c.circ(X, Y, 4.6, fill=hue)
        x, y = rot((circ[37][0] * (1 - u) + star[37][0] * u, circ[37][1] * (1 - u) + star[37][1] * u), ro)
        c.circ(300 + x * 215, 360 + y * 215, 13, stroke=(0.6, 0.68, 0.74), w=2.5, a=0.9)
        P, V = B[k * 2]
        clip(c, 643, 100, 594, H - 104)
        for p, v in zip(P, V):
            dart(c, 652 + p[0] * 57.5, 112 + (8 - p[1]) * 63, math.atan2(-v[1], v[0]), 8, (0.45, 0.86, 0.84))
        un(c)
        fr.append(c.arr())
    k0 = 48
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'E1_part1_slide04_opening_two.gif', 18, 128, dither='none')
# ------------------------------------------------------------ boss or neighbours: ten robots mow a field of 30 strips

# FIGURE E1_part1_topic1_boss.gif
#        E1, part 1, "What happens when the boss falls silent?" | topic E1.1 With or without a boss | also a picture in the book
#        only this one: python3 E1/E1_part1_animations_2d.py boss
#        The simulation is E1_part1_mowing_team.py: every message is calculated. Robot 4 breaks after 12 s (both teams).
#        After 30 s the computer of the boss fails on the left, a second robot on the right.
if do('boss'):
    import E1_part1_mowing_team as mow

    H = 560
    L, S = mow.L, 36.0
    recA, recB = ([], 2), ([], 2)
    a = mow.sim('boss', seed=4, fail=[(3, 12.0)], boss_fail=30.0, Tmax=78, rec=recA)
    b = mow.sim('neighbours', seed=4, fail=[(3, 12.0), (7, 30.0)], Tmax=120, rec=recB)
    print('boss', a, '\nneighbours', b)
    A, B = recA[0], recB[0]
    M = max(len(A), len(B))
    A += [A[-1]] * (M - len(A))
    B += [B[-1]] * (M - len(B))
    fr = []
    for k in [*range(0, M - 1, 3), M - 1]:
        c = Cv(W, H)
        for q, (HH, x0, t1) in enumerate(((A, 0, 'With a boss'), (B, 640, 'With neighbours'))):
            z = HH[k]
            panel(c, x0, 600, H, t1)
            FX, FY, sw, FH = x0 + 30, 152, mow.WIDE * S, mow.LONG * S
            c.rrect(FX - 6, FY - 6, L * sw + 12, FH + 12, 8, fill=(0.60, 0.74, 0.40))
            for l in range(L):
                lo, hi = z['part'][l]
                if lo + hi >= mow.LONG - 1e-6:
                    lo, hi = mow.LONG, 0
                for y0, h in ((FY + FH - lo * S, lo * S), (FY, hi * S)):
                    if h > 0:
                        c.rrect(FX + l * sw + 1, y0, sw - 2, h, 2, fill=(0.82, 0.90, 0.66))
            pos = [(FX + x * S, FY + FH - 12 - y * (FH - 24) / mow.LONG) for x, y in zip(z['x'], z['y'])]
            bx, by = x0 + 300, 112
            stop = q == 0 and not z['boss']
            wait = q == 0 and stop and all(j is None or not o for j, o in zip(z['job'], z['ok']))
            if q == 0:
                if not stop:
                    [c.line([(bx, by + 10), pos[i]], THINK, 2.2, 0.55) for i in range(10) if z['ok'][i]]
                c.rrect(bx - 24, by - 22, 48, 40, 8, fill=GRY if stop else THINK)
                c.circ(bx, by - 2, 8, fill=WHITE)
                if stop:
                    cross(c, bx, by - 2, 22)
                    c.text(bx + 40, by + 8, 'silent', 29, ACT, True)
            else:
                [c.line([pos[i], pos[j]], THINK, 2.6, 0.55) for i, j in z['links']]
            for i, (X, Y) in enumerate(pos):
                on = z['ok'][i] and not (stop and z['job'][i] is None)
                c.circ(X, Y, 12, fill=INK if on else GRY)
                c.circ(X, Y, 5, fill=(0.45, 0.86, 0.84) if on else (0.8, 0.84, 0.87))
                if not z['ok'][i]:
                    cross(c, X, Y, 13)
            pc = sum(min(mow.LONG, sum(p)) for p in z['part']) / L / mow.LONG
            c.text(x0 + 30, H - 28, 'mown: %d%%' % math.floor(100 * pc + 1e-6), 32, ACT if stop else INK, True)
            c.text(x0 + 570, H - 28, 'everybody waits' if wait else '%.0f s' % z['t'], 30, ACT if wait else GRY, al='r')
        fr.append(c.arr())
    print(len(fr))
    write_gif(fr, GIF + 'E1_part1_topic1_boss.gif', 11, 128, dither='none', hold_last=22)
# ------------------------------------------------------------ loud or quiet

# FIGURE E1_part1_topic1_radio.gif
#        E1, part 1, "Quiet radios can speak at the same time" | topic E1.1 With or without a boss
#        only this one: python3 E1/E1_part1_animations_2d.py radio
#        Field and time slots come from E1_part1_numbers.py, part "radio": range 3 m, two speakers are at least 6 m apart.
if do('radio'):
    H = 640
    R = json.load(open(ROOT + '/E1/E1_part1_numbers.json'))['radio']['example']
    S = 41.0
    P = np.array([(34 + x * S, 100 + y * S) for x, y in R['field']])
    slots, r = R['slots'], 3.0 * S
    D = np.linalg.norm(P[:, None] - P[None], axis=2)
    order = [i for s in slots for i in s][:26]
    fr = []
    for s in range(12):
        for v in range(6):
            c = Cv(W, H)
            u = (v + 1) / 6
            a = 0.28 * (1 - 0.5 * u)
            i = order[s]
            for x0, t1, on, rr, col in ((0, 'Loud: everybody hears it', [i], 800, THINK), (640, 'Quiet: 3 metres', slots[s], r, SENSE)):
                panel(c, x0, 600, H, t1)
                clip(c, x0 + 3, 78, 594, H - 150)
                for j in on:
                    c.circ(P[j][0] + x0, P[j][1], rr * u, fill=col, a=a)
                    c.circ(P[j][0] + x0, P[j][1], rr * u, stroke=col, w=3)
                un(c)
                for j, p in enumerate(P):
                    hears = j not in on and any(D[j, m] <= rr * u for m in on)
                    c.circ(p[0] + x0, p[1], 12, fill=ACT if j in on else col if hears else INK)
                    c.circ(p[0] + x0, p[1], 5, fill=WHITE)
                n = s + 1 if x0 == 0 else sum(len(q) for q in slots[: s + 1])
                c.text(x0 + 26, H - 26, f'{n} call{"s" if n > 1 else ""} in {s+1} time slot{"s" if s else ""}', 32, col, True)
            fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part1_topic1_radio.gif', 8, 128, dither='none', hold_last=12)
# ------------------------------------------------------------ a rumour

# FIGURE E1_part1_slide11_topic1_gossip.gif
#        E1, part 1, slide 11 "News travels from neighbour to neighbour" | topic E1.1 With or without a boss | book: Figure 34.3 (page 518)
#        only this one: python3 E1/E1_part1_animations_2d.py gossip
if do('gossip'):
    H = 760
    g = np.random.default_rng(21)
    P = []
    while len(P) < 40:
        q = g.random(2) * np.array([1130, 560]) + np.array([55, 130])
        if all(np.linalg.norm(q - z) > 88 for z in P):
            P.append(q)
    P = np.array(P)
    D = np.linalg.norm(P[:, None] - P[None], axis=2)
    A = (D < 185) & (D > 0)
    K = {int(P[:, 0].argmin()): 0}
    R = []
    t = 0
    while len(K) < 40 and t < 40:
        t += 1
        new = {}
        ev = []
        for i in list(K):
            for j in np.where(A[i])[0]:
                good = g.random() >= 0.3
                if j not in K:
                    ev.append((i, int(j), good))
                if good and j not in K:
                    new.setdefault(int(j), t)
        K.update(new)
        R.append((dict(K), ev))
    print('gossip rounds', t, 'mean neighbours', A.sum() / 40)
    cols = [ACT, (0.95, 0.55, 0.2), AMB, (0.62, 0.68, 0.25), (0.25, 0.66, 0.42), SENSE, (0.2, 0.47, 0.70), THINK, (0.52, 0.30, 0.62)]
    cl = lambda n: cols[min(int(n * 8 / max(1, t) + 0.5), 8)]
    fr = []
    F = 8
    for s in range(t):
        Kn, ev = R[s]
        Ko = R[s - 1][0] if s else {i: 0 for i in Kn if Kn[i] == 0}
        for v in range(F):
            c = Cv(W, H)
            u = (v + 1) / F
            panel(c, 0, W, H, 'One robot has found something')
            [c.line([P[i], P[j]], LINE, 2) for i in range(40) for j in range(i) if A[i, j]]
            for i, j, go in ev:
                e = u if go else min(u, 0.55)
                q = P[i] + (P[j] - P[i]) * e
                if go or u <= 0.55:
                    c.circ(*q, 6, fill=cl(Ko[i]))
                elif u < 0.95:
                    cross(c, *q, 6, (0.75, 0.3, 0.25), 3)
            for i, p in enumerate(P):
                kn = i in Ko or (i in Kn and v == F - 1)
                c.circ(*p, 19, fill=cl(Kn[i]) if kn else WHITE, stroke=INK if not kn else None, w=3)
                if kn:
                    c.text(p[0], p[1] + 8, str(Kn[i]), 24, WHITE, True, 'c')
            n = len(Ko) if v < F - 1 else len(Kn)
            c.text(W - 28, 48, f'round {s+1}:  {n} of 40 know it', 35, INK, True, 'r')
            fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part1_slide11_topic1_gossip.gif', 11, 160, dither='none', hold_last=22)
# ------------------------------------------------------------ which rule is missing? (the simulation of the exercise)

# FIGURE E1_part1_slide18_topic2_miss.gif
#        E1, part 1, slide 18 "Take one rule away" | topic E1.2 Swarms | book: Figure 34.6 (page 520)
#        only this one: python3 E1/E1_part1_animations_2d.py miss
if do('miss'):
    import E1_part1_flock_simulation as f

    H = 850
    sc = 38.0
    Q = [('All three rules', {}), ('Without separation', dict(sep=0)), ('Without alignment', dict(ali=0)), ('Without cohesion', dict(coh=0))]
    res = []
    for n, kw in Q:
        rec = ([], 14)
        s = f.sim(seed=1, T=52, ali=0.8, coh=0.4, rec=rec, **kw) if 0 else f.sim(seed=1, T=52, **{**dict(ali=0.8, coh=0.4), **kw}, rec=rec)
        res.append((rec[0], s))
        print(n, s)
    M = max(len(r[0]) for r in res)
    fr = []
    for k in range(0, M):
        c = Cv(W, H)
        for q, (n, kw) in enumerate(Q):
            x0, y0 = 640 * (q % 2), 430 * (q // 2)
            R, s = res[q]
            t, st, al = R[min(k, len(R) - 1)]
            panel(c, x0, 600, 415, n, y=y0, sz=33)
            fx = lambda x: x0 + 16 + (x + 7.6) * sc
            fy = lambda y: y0 + 238 - y * sc * 1.0
            clip(c, x0 + 4, y0 + 70, 592, 340)
            c.rrect(fx(-7.6), fy(3.7), 568, 7.4 * sc, 8, fill=(0.86, 0.92, 0.78))
            c.line([(fx(6), fy(3.6)), (fx(6), fy(-3.6))], AMB, 6)
            for bx, by, br in f.BALES:
                c.circ(fx(bx), fy(by), br * sc, fill=(0.80, 0.64, 0.30))
                c.circ(fx(bx), fy(by), br * sc * 0.72, fill=(0.88, 0.74, 0.42))
            for i, z in enumerate(st):
                dart(c, fx(z[0]), fy(z[1]), -z[2], 11.5, ACT if i < 3 else SENSE)
            un(c)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part1_slide18_topic2_miss.gif', 13, 128, dither='none', hold_last=1)
# ------------------------------------------------------------ ten thermometers agree

# FIGURE E1_part1_topic2_agree.gif
#        E1, part 1, "Agree on a number without a chairman" | topic E1.2 Swarms
#        only this one: python3 E1/E1_part1_animations_2d.py cons
#        Rule: new value = average of my value and the values of my two neighbours (step 1/3). Data: E1_part1_numbers.py, part "cons"
if do('cons'):
    H = 620
    X = json.load(open(ROOT + '/E1/E1_part1_numbers.json'))['cons']['third']
    n, K = 10, 29
    o, R = (300, 346), 205
    val = lambda v: mix((0.20, 0.45, 0.78), ACT, (v - 12) / 13)
    px = lambda k: 716 + k * 17.0
    py = lambda v: 545 - (v - 11) * 29.0
    fr = []
    for k in range(K + 1):
        F = 4 if k < 8 else 2
        for v in range(F):
            if k == K and v:
                break
            z = [X[k][i] + (X[min(k + 1, K)][i] - X[k][i]) * v / F for i in range(n)]
            c = Cv(W, H)
            panel(c, 0, 600, H, 'Everybody asks two neighbours')
            panel(c, 640, 600, H, 'All ten values, round by round')
            P = [(o[0] + R * s_(2 * pi * i / n), o[1] - R * c_(2 * pi * i / n)) for i in range(n)]
            for i in range(n):
                a, b = P[i], P[(i + 1) % n]
                c.line([a, b], LINE, 5)
                m = (v + 0.5) / F
                c.circ(a[0] + (b[0] - a[0]) * m, a[1] + (b[1] - a[1]) * m, 5, fill=THINK)
                c.circ(b[0] + (a[0] - b[0]) * m, b[1] + (a[1] - b[1]) * m, 5, fill=THINK)
            for i, p in enumerate(P):
                c.circ(*p, 42, fill=val(z[i]))
                c.text(p[0], p[1] + 11, f'{z[i]:.1f}', 32, WHITE, True, 'c')
            c.text(o[0], o[1] + 12, f'round {k}', 36, INK, True, 'c')
            c.line([(716, py(19)), (1212, py(19))], GRY, 2, dash=[8, 8])
            [c.text(704, py(t) + 9, str(t), 27, GRY, al='r') for t in (12, 16, 19, 22, 25)]
            [c.text(px(t), 590, str(t), 27, GRY, al='c') for t in (0, 10, 20)]
            c.text(1212, 590, 'round', 27, GRY, al='r')
            for i in range(n):
                c.line([(px(j), py(X[j][i])) for j in range(k + 1)] + [(px(k + v / F), py(z[i]))], val(X[0][i]), 4.5)
            c.text(1212, py(19) - 16, 'average 19.0 °C', 30, INK, True, 'r') if k > 20 else None
            fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part1_topic2_agree.gif', 12, 128, dither='none', hold_last=22)
