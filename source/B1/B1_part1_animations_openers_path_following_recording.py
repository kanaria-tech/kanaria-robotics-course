import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from B1_part1_drawing_robots_from_above import *
from B1_part1_pure_pursuit_simulation import run, P as PTH
import glob

do = do_(sys.argv[1:] if __name__ == '__main__' else ['none'])
SIM = dict(delay=0.15, lag=0.05)  # position 0.15 s old, motors with a time constant of 0.05 s, as in B1_part1_chart_data.py


def smooth(pts, n=600):
    from scipy.interpolate import splprep, splev

    t, _ = splprep(np.array(pts).T, s=0, k=3)
    u = np.linspace(0, 1, 4000)
    q = np.array(splev(u, t)).T
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    L = s[-1]
    return np.array([np.interp(np.arange(0, L, 0.01), s, q[:, i]) for i in (0, 1)]).T


# FIGURE B1_part1_slide23_topic7_pctl.gif
#        B1, part 1, slide 23 "First attempt: react to the distance" | topic B1.7 Path tracking | book: Figure 10.8 (page 152)
#        only this one: python3 B1/B1_part1_animations_openers_path_following_recording.py pctl
if do('pctl'):
    path = np.array([(i * 0.01, 0.0) for i in range(620)])
    W, H = 1240, 730
    R = [
        ('Full left or full right', 'bang', ACT, dict(law='bang')),
        ('In proportion to the distance', 'P', THINK, dict(law='P', k=2.0)),
        ('Aim at a point ahead', 'pp', GRN, dict(law='pp', L=0.45)),
    ]
    O = [run(path=path, V=0.6, x0=(0, 0.22, 0.0), lost=9, T=9.5, **{**SIM, **k}) for *_, k in R]
    fr = []
    sc = 196.0
    for t, _, _, _ in R:
        pass
    for o, _ in O:
        print('pctl last-3s max cm', 100 * np.abs(o[-300:, 4]).max())
    n = min(len(o) for o, _ in O)
    for f in list(range(4, n, 10)) + [n - 1]:
        c = Cv(W, H)
        # three lanes, high enough for the largest swing; the direction across is drawn with 0.62 of the scale along
        for (y0, h), (t, _, col, _), (o, _) in zip(((0, 296), (306, 236), (552, 176)), R, O):
            c.rrect(1, y0 + 1, 1238, h - 2, 18, fill=LT)
            mid, ks = y0 + (h + 34) / 2, 0.62
            X = lambda p: (40 + p[0] * sc, mid - p[1] * sc * ks)
            c.line([X((0, 0)), X((6.0, 0))], (0.62, 0.83, 0.70), 10)
            c.line([X(p) for p in o[: f + 1 : 3, 1:3]], col, 6) if f > 6 else None
            diffbot(c, X(o[f, 1:3]), math.atan2(ks * s_(o[f, 3]), c_(o[f, 3])), 0, 0, 0.45, body=col)
            c.text(24, y0 + 40, t, 32, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_slide23_topic7_pctl.gif', 18, 48, dither='none', hold_last=36)


def ppframe(c, X, sc, o, f, path, L, dark=False, k=0.6, body=SENSE):
    x, y, a, e, gx, gy = o[f, 1:7]
    p = X((x, y))
    q = X((gx, gy))
    ld = math.hypot(gx - x, gy - y)
    c.circ(*p, L * sc, stroke=(0.55, 0.62, 0.70), w=2.5, a=0.9)
    dx, dy = gx - x, gy - y
    side = -s_(a) * dx + c_(a) * dy
    kap = 2 * side / (ld * ld)
    pts = []
    al = math.asin(max(-1, min(1, side / ld)))
    S = ld * (al / math.sin(al) if abs(al) > 1e-4 else 1)
    for i in range(25):
        u = S * i / 24
        pts.append(
            (x + (math.sin(a + kap * u) - math.sin(a)) / kap, y - (math.cos(a + kap * u) - math.cos(a)) / kap)
            if abs(kap) > 1e-4
            else (x + u * c_(a), y + u * s_(a))
        )
    c.line([X(u) for u in pts], ACT if not dark else (0.96, 0.45, 0.28), 6, 1, [14, 10])
    diffbot(c, p, a, f * 3, f * 3, k, body=body)
    c.circ(*q, 13, fill=AMB if not dark else (0.95, 0.66, 0.23), stroke=INK if not dark else (1, 1, 1), w=4)
    return kap


LOOP = smooth(
    [
        (0, 0),
        (1.4, -0.1),
        (2.6, 0.25),
        (3.3, 1.2),
        (2.9, 2.1),
        (2.0, 1.9),
        (1.55, 1.25),
        (0.8, 1.15),
        (0.35, 1.9),
        (-0.5, 2.1),
        (-1.0, 1.3),
        (-0.75, 0.35),
        (0, 0),
    ]
)

# FIGURE B1_part1_slide24_topic7_pp.gif
#        B1, part 1, slide 24 "Pure pursuit: chase a point" | topic B1.7 Path tracking | book: Figure 10.9 (page 153)
#        only this one: python3 B1/B1_part1_animations_openers_path_following_recording.py pp
if do('pp'):
    path = np.vstack([LOOP, LOOP[:100]])
    o, _ = run(path=path, L=0.6, V=0.6, delay=0.0, lag=0.03, lost=9, x0=(0, 0, -0.1))
    o = o[: int(len(LOOP) / 60 / 0.01) + 0]
    W, H = 1240, 640
    sc = 190.0
    fr = []
    X = lambda p: (290 + p[0] * sc, 520 - p[1] * sc)
    for f in range(0, len(o), 13):
        c = Cv(W, H)
        c.rrect(1, 1, 960, H - 2, 18, fill=LT)
        clipbox(c, 3, 3, 956, 634)
        grid(c, 3, 3, 956, 634, 95)
        c.line([X(p) for p in LOOP[::4]] + [X(LOOP[0])], (0.55, 0.80, 0.65), 9)
        c.line([X(p) for p in o[max(0, f - 160) : f + 1 : 3, 1:3]], SENSE, 4, 0.7) if f > 6 else None
        kap = ppframe(c, X, sc, o, f, path, 0.6, k=0.75)
        c.c.restore()
        c.rrect(979, 1, 260, H - 2, 18, fill=LT)
        c.text(1000, 48, 'yellow:', 30, INK, True)
        c.text(1000, 84, 'the point we', 29, GRY)
        c.text(1000, 118, 'aim at', 29, GRY)
        c.text(1000, 190, 'dashed:', 30, ACT, True)
        c.text(1000, 226, 'the circle that', 29, GRY)
        c.text(1000, 260, 'leads there', 29, GRY)
        c.text(1000, 400, 'curvature', 29, GRY)
        c.text(1000, 452, mi(f'{kap:+.1f} 1/m'), 42, ACT, True)
        c.text(1000, 530, 'left' if kap > 0.05 else 'right' if kap < -0.05 else 'straight', 34, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_slide24_topic7_pp.gif', 18, 64, dither='none')

# FIGURE B1_part1_slide26_topic7_look.gif
#        B1, part 1, slide 26 "The one number that decides" | topic B1.7 Path tracking | book: Figure 10.10 (page 154)
#        only this one: python3 B1/B1_part1_animations_openers_path_following_recording.py look
if do('look'):
    W, H = 1240, 600
    R = [('Lookahead 10 cm', 'it swings', ACT, 0.10), ('Lookahead 30 cm', 'good', GRN, 0.30), ('Lookahead 80 cm', 'it cuts the corners', THINK, 0.80)]
    O = [run(L=l, V=0.4, lost=9, T=60, **SIM) for *_, l in R]
    n = max(len(o) for o, _ in O)
    sc = 104.0
    fr = []
    for (t, _, _, l), (o, _) in zip(R, O):
        print(t, 'avg', 100 * np.abs(o[:, 4]).mean(), 'max', 100 * np.abs(o[:, 4]).max(), len(o))
    n = 2450
    for f in list(range(10, n, 24)) + [n - 1]:
        c = Cv(W, H)
        for i, ((t, t2, col, l), (o, _)) in enumerate(zip(R, O)):
            x0 = i * 420
            panel(c, x0, 400, H, t, t2, col)
            X = lambda p: (x0 + 58 + p[0] * sc, 470 - p[1] * sc * 1.32)
            X = lambda p: (x0 + 62 + p[0] * sc, 420 - p[1] * sc)
            c.line([X(p) for p in PTH[::6]], (0.62, 0.83, 0.70), 13)
            g = min(f, len(o) - 1)
            c.line([X(p) for p in o[: g + 1 : 5, 1:3]], col, 5) if g > 10 else None
            diffbot(c, X(o[g, 1:3]), o[g, 3], 0, 0, 0.34, body=col)
            c.text(x0 + 24, 560, f'largest error {100*np.abs(o[:g+1,4]).max():.0f} cm', 32, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_slide26_topic7_look.gif', 18, 48, dither='none', hold_last=30)

# FIGURE B1_part1_slide29_topic7_stan.gif
#        B1, part 1, slide 29 "Stanley: the car that won the desert" | topic B1.7 Path tracking
#        only this one: python3 B1/B1_part1_animations_openers_path_following_recording.py stan
if do('stan'):
    # kinematic bicycle, Stanley law at the front axle; metres, car length L
    L = 2.7
    k = 2.5
    v = 6.0
    dt = 0.01
    path = smooth([(0, 0), (12, 0), (24, 3), (34, 12), (47, 15), (62, 13), (76, 16)])
    path = path[::10]
    x, y, a, de = 0.0, 3.0, -0.35, 0.0
    o = []
    for s in range(int(13 / dt)):
        fx, fy = x + L * c_(a), y + L * s_(a)
        i = int(np.argmin(np.hypot(*(path - (fx, fy)).T)))
        if i >= len(path) - 4:
            break
        t = path[min(i + 2, len(path) - 1)] - path[max(0, i - 2)]
        ta = math.atan2(t[1], t[0])
        e = (t[0] * (path[i][1] - fy) - t[1] * (path[i][0] - fx)) / np.hypot(*t)
        psi = (ta - a + pi) % (2 * pi) - pi
        d = psi + math.atan(k * e / v)
        d = max(-0.6, min(0.6, d))
        de += (d - de) * dt / 0.12
        o.append((x, y, a, de, e, psi, math.atan(k * e / v), *path[i]))
        x += v * c_(de) * c_(a) * dt  # v is the speed of the front wheel, as in the derivation (B1.G8)
        y += v * c_(de) * s_(a) * dt
        a += v / L * math.sin(de) * dt
    o = np.array(o)
    W, H = 1240, 620
    sc = 15.0
    fr = []
    print('stanley n', len(o), 'final e', o[-1, 4])
    ZM = 44.0
    for f in range(0, len(o), 13):
        c = Cv(W, H)
        c.rrect(1, 1, 800, H - 2, 18, fill=LT)
        q = o[f]
        mid = (q[0] + 1.3, q[1])
        X = lambda p: (330 + (p[0] - mid[0]) * ZM, 310 - (p[1] - mid[1]) * ZM)
        clipbox(c, 3, 3, 796, 614)
        grid(c, 3, 3, 796, 614, 88, -mid[0] * ZM, mid[1] * ZM)
        c.line([X(p) for p in path[::3]], (0.55, 0.80, 0.65), 12)
        fa = (q[0] + L * c_(q[2]), q[1] + L * s_(q[2]))
        c.c.save()
        car(c, X(q[:2]), q[2], q[3], ZM * 2.7 / 108)
        c.c.restore()
        c.line([X(fa), X(q[7:9])], ACT, 6)
        c.circ(*X(q[7:9]), 9, fill=ACT)
        c.c.restore()
        c.text(24, 48, 'Measured at the front axle', 34, INK, True)
        panel(c, 820, 420, H, 'Steering angle =')
        c.text(844, 600, '← to the left', 28, GRY)
        c.text(1216, 600, 'to the right →', 28, GRY, False, 'r')
        for j, (nm, vv, col) in enumerate((('difference of direction', q[5], THINK), ('distance from the path', q[6], ACT), ('sum', q[5] + q[6], INK))):
            y0 = 140 + j * 165
            c.text(844, y0, nm, 29, GRY)
            c.line([(1030, y0 + 40), (1030, y0 + 100)], GRY, 3)
            h = max(-180, min(180, math.degrees(vv) * 4.2))
            c.rrect(1030 + min(0, -h), y0 + 48, abs(h), 44, 5, fill=col) if abs(h) > 1 else None
            c.text(844, y0 + 52, mi(f'{math.degrees(vv):+.0f}°'), 38, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_slide29_topic7_stan.gif', 18, 64, dither='none')

# FIGURE B1_part1_slide30_topic7_mppi.gif
#        B1, part 1, slide 30 "Try a thousand futures, 20 times per second" | topic B1.7 Path tracking | book: Figure 10.12 (page 156)
#        only this one: python3 B1/B1_part1_animations_openers_path_following_recording.py mppi
if do('mppi'):
    r = np.random.default_rng(1)
    path = np.array([(i * 0.02, 0.6 * math.sin(i * 0.02 * 0.75)) for i in range(420)])
    OB = [(2.15, 0.62, 0.33), (4.6, -0.22, 0.36), (5.9, -0.95, 0.30)]
    K, T, dt = 1000, 56, 0.05
    u = np.zeros((T, 2))
    u[:, 0] = 0.8
    x = np.array([0, 0, 0.4])
    lam = 0.35
    W, H = 1240, 560
    sc = 165.0
    fr = []
    tr = [x.copy()]
    X = lambda p: (56 + p[0] * sc, 275 - p[1] * sc)
    for step in range(260):
        e = np.repeat(r.normal(size=(K, 7, 2)), 8, 1) * np.array([0.22, 1.1])
        U = u[None] + e
        U[..., 0] = np.clip(U[..., 0], 0, 1.0)
        U[..., 1] = np.clip(U[..., 1], -2.2, 2.2)
        p = np.tile(x, (K, 1))
        S = np.zeros((K, T + 1, 2))
        S[:, 0] = p[:, :2]
        C = np.zeros(K)
        for t in range(T):
            p[:, 0] += U[:, t, 0] * np.cos(p[:, 2]) * dt
            p[:, 1] += U[:, t, 0] * np.sin(p[:, 2]) * dt
            p[:, 2] += U[:, t, 1] * dt
            S[:, t + 1] = p[:, :2]
            C += 2.2 * (p[:, 1] - 0.6 * np.sin(p[:, 0] * 0.75)) ** 2 * dt * 4
            for ox, oy, R in OB:
                d = np.hypot(p[:, 0] - ox, p[:, 1] - oy) - R - 0.17
                C += np.where(d < 0, 60.0, np.where(d < 0.15, 3 * (0.15 - d) / 0.15, 0))
        C += 7 * np.abs(p[:, 0] - (x[0] + 2.6))
        w = np.exp(-(C - C.min()) / lam)
        w /= w.sum()
        u = (w[:, None, None] * U).sum(0)
        if step % 2 == 0:
            c = Cv(W, H)
            c.rrect(1, 1, 1238, 558, 18, fill=LT)
            clipbox(c, 3, 3, 1234, 554)
            c.line([X(q) for q in path[::4]], (0.55, 0.80, 0.65), 8)
            [c.circ(*X((ox, oy)), R * sc, fill=GRY) for ox, oy, R in OB]
            order = np.argsort(-C)  # the worst first, so that the good ones lie on top
            for n_, i in enumerate(order):
                good = n_ >= 900  # the best 100 of 1,000
                if good and n_ % 4 == 0 or not good and n_ % 14 == 0:
                    c.line([X(z) for z in S[i, ::4]], ACT if good else (0.72, 0.76, 0.80), 2.0 if good else 1.5, 0.75 if good else 0.5)
            q = x.copy()
            B = [X(q[:2])]
            for t in range(T):
                q[0] += u[t, 0] * c_(q[2]) * dt
                q[1] += u[t, 0] * s_(q[2]) * dt
                q[2] += u[t, 1] * dt
                B.append(X(q[:2]))
            c.line([X(z) for z in np.array(tr)[:, :2]], SENSE, 5)
            c.line(B, INK, 6)
            diffbot(c, X(x[:2]), x[2], 0, 0, 0.62)
            c.c.restore()
            c.rrect(12, 12, 1190, 50, 12, fill=LT, a=0.85)
            c.text(24, 46, '1,000 random futures of 2.8 s. Orange: the best 100. Black: the weighted average', 30, INK, True)
            fr.append(c.arr())
        x[0] += u[0, 0] * c_(x[2]) * dt
        x[1] += u[0, 0] * s_(x[2]) * dt
        x[2] += u[0, 1] * dt
        tr.append(x.copy())
        u = np.vstack([u[1:], u[-1:]])
        if x[0] > 6.4:
            break
    tr = np.array(tr)
    print('mppi steps', step, 'min clearance cm', [round(100 * (np.hypot(tr[:, 0] - ox, tr[:, 1] - oy).min() - R - 0.12), 1) for ox, oy, R in OB])
    j = 22
    print(len(fr))
    write_gif(fr[j:] + fr[:j], GIF + 'B1_part1_slide30_topic7_mppi.gif', 16, 32, dither='none')
import B1_part1_drawing_robots_from_above as top


def dark(on=True):
    top.TC[0] = (0.62, 0.70, 0.77) if on else INK


DKC = [(0.27, 0.78, 0.80), (0.96, 0.45, 0.28), (0.95, 0.66, 0.23), (0.62, 0.57, 0.95)]

# FIGURE B1_part1_slide04_topic1_opener.gif
#        B1, part 1, slide 4 "What can wheels do?" | topic B1.1 Wheeled bases
#        only this one: python3 B1/B1_part1_animations_openers_path_following_recording.py o1
if do('o1'):
    from B1_part1_animations_omnidirectional_and_odometry import omni

    dark()
    S = 900
    N = 120
    fr = []
    for k in range(N):
        u = 2 * pi * k / N
        c = Cv(S, S, DK)
        T = lambda f, o, s=1.0, m=34: [(o[0] + f(u - j * 0.05)[0] * s, o[1] - f(u - j * 0.05)[1] * s) for j in range(m)]
        fs = [
            (lambda t: (120 * c_(t), 120 * s_(t)), (240, 240)),
            (lambda t: (150 * s_(t), 78 * s_(2 * t)), (660, 240)),
            (
                lambda t: (
                    (
                        lambda z: [
                            (-110 + 220 * z * 4, -110),
                            (110, -110 + 220 * (z * 4 - 1)),
                            (110 - 220 * (z * 4 - 2), 110),
                            (-110, 110 - 220 * (z * 4 - 3)),
                        ][min(3, int(z * 4))]
                    )((t / (2 * pi)) % 1)
                ),
                (240, 660),
            ),
            (lambda t: (120 * s_(t), 120 * s_(t + pi / 2)), (660, 660)),
        ]
        for i, (f, o) in enumerate(fs):
            P = T(f, o)
            [
                c.line([P[j], P[j + 1]], DKC[i], 7 * (1 - j / 36) + 1, max(0.05, 0.9 - j / 36))
                for j in range(len(P) - 1)
                if math.hypot(P[j][0] - P[j + 1][0], P[j][1] - P[j + 1][1]) < 60
            ]
            p = P[0]
            q = f(u + 0.02)
            z = f(u - 0.02)
            h = math.atan2(q[1] - z[1], q[0] - z[0])
            ph = k * 7
            for w_ in (1,):
                pass
            if i == 0:
                diffbot(c, p, h, ph, ph * 1.4, 1.0, body=DKC[0])
            elif i == 1:
                wdot = (f(u + 0.1), f(u), f(u - 0.1))
                a1 = math.atan2(wdot[0][1] - wdot[1][1], wdot[0][0] - wdot[1][0])
                a0 = math.atan2(wdot[1][1] - wdot[2][1], wdot[1][0] - wdot[2][0])
                st = ((a1 - a0 + pi) % (2 * pi) - pi) * 3.2
                car(c, (p[0] - 36 * c_(h), p[1] + 36 * s_(h)), h, max(-0.6, min(0.6, st)), 0.78, ph, body=DKC[1])
            elif i == 2:
                omni(c, p, 0, [ph, ph, ph], 0.82)
            else:
                with At(c, p, pi / 2, 0.68):
                    c.rrect(-86, -64, 172, 128, 16, fill=DKC[3])
                    c.circ(66, 0, 9, fill=AMB)
                    [tread(c, x, y, 0, 84, 34, ph * s_(u + x), 'mec', dirn=d) for x, y, d in ((76, 82, -1), (76, -82, 1), (-76, 82, 1), (-76, -82, -1))]
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_slide04_topic1_opener.gif', 18, 96, dither='none')

# FIGURE B1_part1_slide13_topic2_opener.gif
#        B1, part 1, slide 13 "Where have I been?" | topic B1.2 Odometry
#        only this one: python3 B1/B1_part1_animations_openers_path_following_recording.py o2
if do('o2'):
    from B1_part1_odometry_simulation import cloud

    dark()
    Q = cloud(220, 7.5, seed=4, bend=0.9)
    S = 900
    fr = []
    sc = 108.0
    c0 = Q[:, :, :].mean(1)
    mn, mx = c0[:, :2].min(0), c0[:, :2].max(0)
    sc = min(720 / (mx[0] - mn[0]), 560 / (mx[1] - mn[1]))
    X = lambda p: (90 + (p[0] - mn[0]) * sc, 730 - (p[1] - mn[1]) * sc)
    for i in range(0, 151, 2):
        c = Cv(S, S, DK)
        c.line([X(p) for p in c0[: i + 1, :2]], DKC[0], 6, 0.8) if i > 2 else None
        for d_ in (40, 80, 120):
            if i > d_:
                [c.circ(*X(p), 4, fill=DKC[3], a=0.35) for p in Q[d_]]
        for p in Q[i]:
            c.circ(*X(p), 5, fill=DKC[1], a=0.6)
        diffbot(c, X(c0[i]), math.atan2(*(c0[min(150, i + 1), :2] - c0[max(0, i - 1), :2])[::-1]), i * 8, i * 8, 0.7, body=DKC[0])
        fr.append(c.arr())
    fr = fr + [fr[-1]] * 22
    fr = fr[58:] + fr[:58]
    write_gif(fr, GIF + 'B1_part1_slide13_topic2_opener.gif', 18, 96, dither='none')

# FIGURE B1_part1_slide21_topic7_opener.gif
#        B1, part 1, slide 21 "How do I stay on the path?" | topic B1.7 Path tracking
#        only this one: python3 B1/B1_part1_animations_openers_path_following_recording.py o7
if do('o7'):
    dark()
    path = np.vstack([LOOP, LOOP[:110]])
    o, _ = run(path=path, L=0.6, V=0.6, delay=0.0, lag=0.03, lost=9, x0=(0, 0, -0.1))
    st = 0
    n = int(len(LOOP) / 60 / 0.01)
    fr = []
    S = 900
    sc = 172.0
    X = lambda p: (235 + p[0] * sc, 630 - p[1] * sc)
    for f in range(0, n, 14):
        c = Cv(S, S, DK)
        c.line([X(p) for p in LOOP[::4]] + [X(LOOP[0])], (0.40, 0.48, 0.55), 12)
        T = o[max(0, f - 150) : f + 1 : 5, 1:3]
        [c.line([X(T[j]), X(T[j + 1])], DKC[0], 8, 0.1 + 0.9 * j / len(T)) for j in range(len(T) - 1)]
        ppframe(c, X, sc, o, f, path, 0.6, dark=True, k=0.95, body=DKC[0])
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_slide21_topic7_opener.gif', 18, 96, dither='none')

# FIGURE B1_part1_slide33_simulation_ex1.gif
#        B1, part 1, slide 33 "Follow the path!" | Exercise and wrap-up | book: Figure 10.13 (page 157)
#        only this one: python3 B1/B1_part1_animations_openers_path_following_recording.py ex
if do('ex'):
    f = sorted(glob.glob((ROOT + '/B1/rec1/*.jpg')))
    fr = []
    for p in f:
        a = cv2.imread(p)[..., ::-1].copy()
        q = a[:246, :866].astype(int)
        yy, xx = np.mgrid[0:246, 0:866]
        cy = ((q[..., 1] - q[..., 0] > 45) & (q[..., 2] > 200)) & ((xx > 838) | (yy < 6) | (yy > 222) | (xx < 4))
        a[:246, :866][cv2.dilate(cy.astype(np.uint8), np.ones((3, 3))) > 0] = (241, 244, 246)
        s = cv2.resize(a[246:781, 120:1440], (1000, 405), interpolation=cv2.INTER_AREA)
        m = cv2.resize(a[2:239, 2:858], (1000, 277), interpolation=cv2.INTER_AREA)
        o = np.full((694, 1000, 3), 255, np.uint8)
        o[:405] = s
        o[417:] = m
        fr.append(o)
    write_gif([np.ascontiguousarray(x) for x in [fr[-1]] * 16 + fr], GIF + 'B1_part1_slide33_simulation_ex1.gif', 14, 160)
