import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from B1_part1_drawing_robots_from_above import *
import glob
from B1_part2_animations_walking import ik

do = do_(sys.argv[1:])

# FIGURE B1_part2_slide46_simulation_ex2.gif
#        B1, part 2, slide 46 "Your first flight" | Exercise and wrap-up | book: Figure 11.14 (page 173)
#        only this one: python3 B1/B1_part2_animations_mobile_manipulation_soft_robots_recording.py ex2
if do('ex2'):
    f = sorted(glob.glob((ROOT + '/B1/rec2/*.jpg')))
    fr = []
    for p in f:
        a = cv2.imread(p)[..., ::-1].copy()
        q = a[:246, :866].astype(int)
        yy, xx = np.mgrid[0:246, 0:866]
        cy = ((q[..., 1] - q[..., 0] > 45) & (q[..., 2] > 200)) & ((xx > 838) | (yy < 6) | (yy > 222) | (xx < 4))
        a[:246, :866][cv2.dilate(cy.astype(np.uint8), np.ones((3, 3))) > 0] = (241, 244, 246)
        s = cv2.resize(a[262:781, 150:1450], (1000, 399), interpolation=cv2.INTER_AREA)
        m = cv2.resize(a[2:239, 2:858], (1000, 277), interpolation=cv2.INTER_AREA)
        o = np.full((688, 1000, 3), 255, np.uint8)
        o[:399] = s
        o[411:] = m
        fr.append(o)
    write_gif([np.ascontiguousarray(x) for x in [fr[-1]] * 12 + fr], GIF + 'B1_part2_slide46_simulation_ex2.gif', 14, 160)

# FIGURE B1_part2_slide35_topic6_hand.gif
#        B1, part 2, slide 35 "The base moves, the hand stays" | topic B1.6 Mobile manipulators
#        only this one: python3 B1/B1_part2_animations_mobile_manipulation_soft_robots_recording.py hand
if do('hand'):
    # planar arm on a moving base. hand pose is fixed, the base moves 25 cm to each side. The lengths of the links are checked in every frame
    W, H = 1240, 620
    sc = 330.0
    yg = 560
    l1, l2, l3 = 0.40, 0.38, 0.16
    hx, hz = 0.70, 0.95
    A = 0.25
    N = 96
    fr = []
    for k in range(N):
        u = 2 * pi * k / N
        xb = 0.02 + A * s_(u)
        c = Cv(W, H)
        c.rrect(1, 1, 860, H - 2, 18, fill=LT)
        X = lambda x, z: (375 + x * sc, yg - z * sc)
        clipbox(c, 3, 3, 856, H - 6)
        c.line([(0, yg + 4), (860, yg + 4)], GRY, 5)

        def body(xb, al, col=SENSE, cl2=THINK):
            sh = X(xb + 0.02, 0.86)
            wr = X(hx - l3, hz)
            el = ik(sh, wr, l1 * sc, l2 * sc, 1)
            assert abs(math.dist(sh, el) - l1 * sc) < 0.1 and abs(math.dist(el, wr) - l2 * sc) < 0.1, 'the arm cannot reach the cup'
            c.rrect(X(xb, 0)[0] - 0.24 * sc, yg - 0.27 * sc, 0.48 * sc, 0.20 * sc, 18, fill=INK, a=al)
            [c.circ(X(xb + s * 0.14, 0)[0], yg - 0.065 * sc, 0.065 * sc, fill=(0.40, 0.47, 0.53), a=al) for s in (-1, 1)]
            c.rrect(sh[0] - 0.055 * sc, sh[1] - 10, 0.11 * sc, 0.62 * sc, 10, fill=(0.55, 0.62, 0.68), a=al)
            c.line([sh, el], col, 30, al)
            c.line([el, wr], col, 26, al)
            hp = X(hx - 0.03, hz)
            c.line([wr, hp], cl2, 20, al)
            for q in (sh, el, wr):
                c.circ(*q, 17, fill=WHITE, stroke=INK, w=5, a=al)
            for s in (-1, 1):
                c.line([(hp[0], hp[1] + s * 4), (hp[0] + 8, hp[1] + s * 24), (hp[0] + 44, hp[1] + s * 24)], cl2, 9, al)

        for z in (-1, 1):
            if abs(s_(u) - z) > 0.25:
                body(0.02 + A * z, 0.13)
        body(xb, 1.0)
        cu = X(hx + 0.055, hz)
        c.rrect(cu[0] - 19, cu[1] - 30, 40, 58, 7, fill=AMB)
        c.line([(cu[0] + 20, cu[1] - 14), (cu[0] + 34, cu[1] - 10), (cu[0] + 34, cu[1] + 10), (cu[0] + 20, cu[1] + 14)], AMB, 6)
        c.c.restore()
        c.text(24, 48, 'The base moves, the hand stays', 37, INK, True)
        c.rrect(881, 1, 358, H - 2, 18, fill=LT)
        for j, (nm, fn, col) in enumerate((('base', lambda t: A * s_(t), INK), ('hand', lambda t: 0.0, THINK))):
            y0 = 190 + j * 280
            c.text(905, y0 - 130, nm, 34, col, True)
            c.text(1215, y0 - 130, mi(f'{round(100*fn(u)):+d} cm'.replace('+0 ', '0 ')) if j == 0 else '0 cm', 36, col, True, 'r')
            c.line([(905, y0), (1215, y0)], GRY, 2)
            pts = [(905 + i * 310 / 60, y0 - fn(i / 60 * 2 * pi) * 270) for i in range(61)]
            c.line(pts, (0.76, 0.80, 0.84), 5)
            n = int(60 * k / N)
            c.line(pts[: n + 1], col, 8) if n > 0 else None
            c.circ(905 + 310 * k / N, y0 - fn(u) * 270, 12, fill=col, stroke=WHITE, w=3)
        fr.append(c.arr())
    fr = fr[30:] + fr[:30]
    write_gif(fr, GIF + 'B1_part2_slide35_topic6_hand.gif', 18, 64, dither='none')

# FIGURE B1_part2_slide36_topic6_err.gif
#        B1, part 2, slide 36 "The hand gets all the errors of the base" | topic B1.6 Mobile manipulators
#        only this one: python3 B1/B1_part2_animations_mobile_manipulation_soft_robots_recording.py err
if do('err'):
    r = np.random.default_rng(5)
    W, H = 1240, 600
    sc = 720.0
    n = 60
    E = np.c_[r.normal(0, 0.02, (n, 2)), r.normal(0, math.radians(2), n)]
    Lh = 0.8
    fr = []
    hs = np.array([(e[0] + Lh * c_(e[2]), e[1] + Lh * s_(e[2])) for e in E])
    d = np.hypot(hs[:, 0] - Lh, hs[:, 1])
    print('hand rms cm', 100 * np.sqrt((d**2).mean()), 'side std', 100 * hs[:, 1].std(), 'base side std', 100 * E[:, 1].std(), 'max', 100 * d.max())
    for k in range(n):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        clipbox(c, 3, 3, W - 6, H - 6)
        X = lambda x, y: (300 + x * sc, 320 - y * sc)
        [c.line([(0, 320 + j * 72), (W, 320 + j * 72)], LINE, 1.5) for j in range(-4, 5)]
        [c.line([(300 + j * 72, 0), (300 + j * 72, H)], LINE, 1.5) for j in range(-5, 14)]
        for j in range(k):
            c.circ(*X(*E[j, :2]), 6, fill=SENSE, a=0.55)
            c.circ(*X(*hs[j]), 6, fill=ACT, a=0.65)
        x, y, a = E[k]
        o = X(x, y)
        with At(c, o, a, 1.0):
            c.rrect(-125, -92, 220, 184, 34, fill=INK, a=0.88)
            [c.rrect(-60, s * 100 - 15, 70, 30, 8, fill=GRY) for s in (-1, 1)]
            c.line([(0, 0), (Lh * sc - 60, 0)], SENSE, 24)
            c.circ(0, 0, 34, stroke=SENSE, w=8)
            [c.line([(Lh * sc - 62, s * 6), (Lh * sc - 46, s * 28), (Lh * sc + 6, s * 28)], THINK, 10) for s in (-1, 1)]
        [c.circ(*X(*E[j, :2]), 6, fill=(0.45, 0.85, 0.86), a=0.9) for j in range(k + 1)]
        g = X(Lh, 0)
        c.circ(*g, 52, stroke=GRN, w=4, a=0.9)
        c.circ(*g, 8, fill=GRN)
        c.circ(*X(*hs[k]), 10, fill=ACT, stroke=WHITE, w=3)
        c.c.restore()
        c.text(24, 48, '60 attempts to stop at the same place', 36, INK, True)
        c.text(24, 576, 'the base: 2 cm and 2° of error', 32, SENSE, True)
        c.text(1216, 576, 'the hand, 80 cm in front', 32, ACT, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_slide36_topic6_err.gif', 7, 64, dither='none', hold_last=10)


def carc(k_, L, n=40, a0=pi / 2):
    s = np.linspace(0, L, n)
    th = a0 - k_ * s
    return np.r_[[(0, 0)], np.cumsum(np.c_[np.cos((th[1:] + th[:-1]) / 2), np.sin((th[1:] + th[:-1]) / 2)] * (L / (n - 1)), 0)]


def tube(c, P, col, w0, w1, al=1, rings=True, rc=WHITE):
    n = len(P)
    for i in range(n - 1):
        c.line([P[i], P[i + 1]], col, w0 + (w1 - w0) * i / (n - 1), al)
    if rings:
        for i in range(3, n - 2, 4):
            w = 0.5 * (w0 + (w1 - w0) * i / (n - 1))
            dx, dy = P[i + 1][0] - P[i - 1][0], P[i + 1][1] - P[i - 1][1]
            q = math.hypot(dx, dy)
            nx, ny = -dy / q, dx / q
            c.line([(P[i][0] + nx * w * 0.82, P[i][1] + ny * w * 0.82), (P[i][0] - nx * w * 0.82, P[i][1] - ny * w * 0.82)], rc, 4, 0.55 * al)


# FIGURE B1_part2_slide39_topic8_soft.gif
#        B1, part 2, slide 39 "Soft arms: one number instead of ten joints" | topic B1.8 Soft, modular, tiny | book: Figure 11.13 (page 171)
#        only this one: python3 B1/B1_part2_animations_mobile_manipulation_soft_robots_recording.py soft
if do('soft'):
    W, H = 1240, 620
    N = 90
    L = 0.40
    sc = 1050.0
    fr = []
    for k in range(N):
        u = 2 * pi * k / N
        kp = 5.6 * s_(u)
        c = Cv(W, H)
        c.rrect(1, 1, 800, H - 2, 18, fill=LT)
        clipbox(c, 3, 3, 796, 614)
        grid(c, 3, 3, 796, 614, 105, 85, -10)
        O = (400, 560)
        X = lambda p: (O[0] + p[0] * sc, O[1] - p[1] * sc)
        if abs(kp) > 0.4:
            R = 1 / kp
            c.circ(O[0] + R * sc, O[1], abs(R) * sc, stroke=THINK, w=3, a=0.45)
            c.circ(O[0] + R * sc, O[1], 7, fill=THINK) if abs(R) * sc < 390 else None
        for q in (-5.6, -2.8, 0, 2.8, 5.6):
            tube(c, [X(p) for p in carc(q, L)], SENSE, 60, 34, 0.07, False)
        TP = [X(carc(q, L, 24)[-1]) for q in np.linspace(-5.6, 5.6, 50)]
        c.line(TP, ACT, 4, 0.7, [4, 12])
        P = [X(p) for p in carc(kp, L)]
        tube(c, P, SENSE, 62, 36)
        c.circ(*P[-1], 20, fill=ACT, stroke=WHITE, w=4)
        c.rrect(O[0] - 70, O[1] - 6, 140, 70, 10, fill=INK)
        c.c.restore()
        c.text(24, 46, 'One air pressure, one curvature', 36, INK, True)
        c.rrect(821, 1, 418, H - 2, 18, fill=LT)
        c.text(845, 60, 'pressure left', 30, GRY)
        c.text(845, 176, 'pressure right', 30, GRY)
        for j, v in enumerate((max(0, s_(u)), max(0, -s_(u)))):
            y = 76 + j * 116
            c.rrect(845, y, 368, 40, 8, fill=WHITE)
            c.rrect(845, y, max(4, 368 * v), 40, 8, fill=ACT) if v > 0.02 else None
        for j, (t, v) in enumerate(
            (
                ('curvature', mi(f'{kp:+.1f} 1/m')),
                ('angle of the tip', mi(f'{math.degrees(kp*L):+.0f}°')),
                ('position of the tip', mi('x {:+.0f}, y {:.0f} cm'.format(*(100 * carc(kp, L)[-1])))),
            )
        ):
            y = 350 + j * 96
            c.text(845, y - 32, t, 29, GRY)
            c.text(845, y + 10, v, 38, (THINK, INK, ACT)[j], True)
        fr.append(c.arr())
    fr = fr[16:] + fr[:16]
    write_gif(fr, GIF + 'B1_part2_slide39_topic8_soft.gif', 18, 64, dither='none')

# FIGURE B1_part2_slide40_topic8_grip.gif
#        B1, part 2, slide 40 "The same command, three shapes" | topic B1.8 Soft, modular, tiny
#        only this one: python3 B1/B1_part2_animations_mobile_manipulation_soft_robots_recording.py grip
if do('grip'):
    # two soft fingers: chain of 16 links, every joint wants the same angle q; a link that would enter the object stops there
    W, H = 1240, 600
    N = 52
    n = 16
    Lf = 0.165
    th = 0.0095
    sc = 1700.0

    def sdc(p):
        return math.hypot(p[0], p[1]) - 0.036

    def sdb(p):
        x, y = rot(p, 0.35)
        qx, qy = abs(x) - 0.026, abs(y) - 0.026
        return math.hypot(max(qx, 0), max(qy, 0)) + min(max(qx, qy), 0) - 0.004

    def sdp(p):
        d1 = math.hypot(p[0], p[1] + 0.014) - 0.032
        d2 = math.hypot(p[0] - 0.004, p[1] - 0.026) - 0.018
        h = max(0, min(1, 0.5 + 0.5 * (d2 - d1) / 0.022))
        return d2 * (1 - h) + d1 * h - 0.022 * h * (1 - h)

    SH = [('Ball', sdc, AMB), ('Box, turned', sdb, THINK), ('Pear', sdp, GRN)]
    fr = []
    from scipy.optimize import least_squares

    dl = Lf / n
    MEM = {}

    def chain(side, th_):
        a = -pi / 2 - side * np.cumsum(th_)
        return np.r_[[(side * 0.050, 0.085)], np.array((side * 0.050, 0.085)) + dl * np.cumsum(np.c_[np.cos(a), np.sin(a)], 0)]

    def finger(side, q, sd, key):
        # elastic finger: every joint wants the angle q, the object pushes back (penalty)
        def res(z):
            P = chain(side, z)
            return np.r_[z - q, [90 * max(0, th + 0.0005 - sd(p)) for p in P[1:]]]

        s = least_squares(res, MEM.get(key, np.full(n, q)), max_nfev=40)
        MEM[key] = s.x
        return chain(side, s.x)

    for k in range(N):
        u = k / N
        g_ = ease(u / 0.45) if u < 0.7 else 1 - ease((u - 0.72) / 0.25)
        q = -0.03 + 0.19 * g_
        c = Cv(W, H)
        for i, (t, sd, col) in enumerate(SH):
            x0 = i * 420
            panel(c, x0, 400, H, t, 'the same command', INK)
            X = lambda p: (x0 + 200 + p[0] * sc, 385 - p[1] * sc)
            pts = []
            for z in np.linspace(0, 2 * pi, 90, endpoint=False):
                lo, hi = 0, 0.09
                for _ in range(22):
                    m_ = (lo + hi) / 2
                    lo, hi = (m_, hi) if sd((m_ * c_(z), m_ * s_(z))) < 0 else (lo, m_)
                pts.append(X((lo * c_(z), lo * s_(z))))
            poly(c, pts, col)
            c.rrect(x0 + 200 - 0.074 * sc, 385 - 0.118 * sc, 0.148 * sc, 0.036 * sc, 10, fill=INK)
            for s in (-1, 1):
                P = [X(p) for p in finger(s, q, sd, (i, s))]
                tube(c, P, SENSE, 0.022 * sc, 0.013 * sc, 1, True)
        fr.append(c.arr())
    fr = fr[28:] + fr[:28]
    write_gif(fr, GIF + 'B1_part2_slide40_topic8_grip.gif', 16, 64, dither='none', hold_first=10)

# FIGURE B1_part2_slide41_topic8_snake.gif
#        B1, part 2, slide 41 "How can something move without legs?" | topic B1.8 Soft, modular, tiny
#        only this one: python3 B1/B1_part2_animations_mobile_manipulation_soft_robots_recording.py snake
if do('snake'):
    # resistive force model: 24 links, drag along ct, across cn. zero net force and torque give the motion of the body
    n = 24
    l = 1 / n
    W, H = 1240, 600
    Tm = 9.0
    dt = 0.01
    A = 0.52
    be = 2 * pi * 1.5 / n
    om = 2 * pi / 1.5
    O = []

    def sim(ratio):
        x = np.zeros(2)
        ph = 0.0
        out, way = [], []  # joints of the body, place of its centre

        def shape(t):
            rel = A * np.sin(om * t - be * np.arange(n)) * 0.55
            return np.r_[0, np.cumsum(rel)[1:]] * 1.0

        def pts(t):
            a = shape(t)
            a = a - a.mean()
            d = l * np.c_[np.cos(a), np.sin(a)]
            J = np.r_[[np.zeros(2)], np.cumsum(-d, 0)]
            mid = (J[1:] + J[:-1]) / 2
            c0 = mid.mean(0)
            return a, J - c0, mid - c0

        for s in range(int(Tm / dt)):
            t = s * dt
            a, J, mid = pts(t)
            a2, J2, mid2 = pts(t + dt)
            vb = (mid2 - mid) / dt
            tn = np.c_[np.cos(a), np.sin(a)]
            nn = np.c_[-np.sin(a), np.cos(a)]
            M = np.zeros((3, 3))
            b_ = np.zeros(3)
            for i in range(n):
                D = np.outer(tn[i], tn[i]) + ratio * np.outer(nn[i], nn[i])
                r_ = mid[i]
                B = np.array([[1, 0, -r_[1]], [0, 1, r_[0]]])
                M += B.T @ D @ B
                b_ -= B.T @ D @ vb[i]
            v = np.linalg.solve(M, b_)
            R2 = np.array([[c_(ph), -s_(ph)], [s_(ph), c_(ph)]])
            out.append((x + J @ R2.T))
            way.append(x)
            x = x + R2 @ v[:2] * dt
            ph += v[2] * dt
        a, J, mid = pts(Tm)  # the state after exactly Tm seconds
        R2 = np.array([[c_(ph), -s_(ph)], [s_(ph), c_(ph)]])
        out.append((x + J @ R2.T))
        way.append(x)
        return out, way

    fr = []
    L_ = [('Belly with scales: 10 times more grip to the side', 10, GRN), ('Smooth belly: the same grip everywhere', 1, ACT)]
    for t, r_, col in L_:
        o, q = sim(r_)
        O.append((o, q))
        print(t, 'way after', Tm, 's:', np.linalg.norm(q[-1] - q[0]))
    sc = 330.0
    for k in range(0, int(Tm / dt) + 1, 9):
        c = Cv(W, H)
        for i, ((t, r_, col), (o, q)) in enumerate(zip(L_, O)):
            y0 = i * 304
            c.rrect(1, y0 + 1, W - 2, 294, 18, fill=LT)
            clipbox(c, 3, y0 + 3, W - 6, 290)
            grid(c, 3, y0 + 3, W - 6, 290, 82, 0, y0)
            X = lambda p: (260 + p[0] * sc, y0 + 172 - p[1] * sc)
            P = [X(p) for p in o[k]]
            tr = [X(q[j]) for j in range(0, k + 1, 9)]
            c.line(tr, col, 5, 0.6) if len(tr) > 1 else None
            for j in range(len(P) - 1, 0, -1):
                c.line([P[j], P[j - 1]], (SENSE if (j // 2) % 2 else (0.10, 0.44, 0.47)), 34 if 2 < j < 18 else 34 - (j - 17) * 2.6 if j >= 18 else 30)
            hd = P[0]
            a = math.atan2(P[0][1] - P[1][1], P[0][0] - P[1][0])
            c.circ(*hd, 21, fill=SENSE)
            [c.circ(hd[0] + 9 * c_(a + s * 0.9), hd[1] + 9 * s_(a + s * 0.9), 4.5, fill=AMB) for s in (-1, 1)]
            c.c.restore()
            c.text(24, y0 + 46, t, 34, col, True)
            c.text(1216, y0 + 46, f'{np.linalg.norm(q[k] - q[0]):.1f} body lengths', 32, INK, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_slide41_topic8_snake.gif', 16, 64, dither='none', hold_last=14)

# FIGURE B1_part2_slide42_topic8_mod.gif
#        B1, part 2, slide 42 "Robots made of robots" | topic B1.8 Soft, modular, tiny
#        only this one: python3 B1/B1_part2_animations_mobile_manipulation_soft_robots_recording.py mod
if do('mod'):
    # rolling cubes: every cube turns about an edge of its neighbour; terrain has a gap of 3 cells
    G = set((x, -1) for x in range(-1, 20) if not 7 <= x <= 9) | set((x, -2) for x in range(-1, 20) if not 7 <= x <= 9) | set((x, -3) for x in range(-1, 20))
    start = [(x, 0) for x in range(0, 6)]
    gap = [(7, -1), (8, -1), (9, -1)]
    goals = gap + [(15, 0), (14, 0), (13, 0)] + [(12, 0), (11, 0), (10, 0)]
    pos = {i: p for i, p in enumerate(start)}
    order = [0, 1, 2, 3, 4, 5, 0, 1, 2]
    plans = []
    for mv, gl in zip(order, goals):
        S = G | {p for j, p in pos.items() if j != mv}
        p = pos[mv]
        d = None
        for dd in ((1, 0), (0, -1), (-1, 0)):
            if (p[0] + dd[0], p[1] + dd[1]) in S:
                d = dd
                break
        steps = []
        for _ in range(60):
            if p == gl and steps:
                break
            t = (-d[1], d[0])
            a = (p[0] + t[0], p[1] + t[1])
            b_ = (a[0] + d[0], a[1] + d[1])
            if a in S:
                d = t
            elif b_ in S:
                steps.append((p, ((p[0] + 0.5 + (t[0] + d[0]) / 2), (p[1] + 0.5 + (t[1] + d[1]) / 2)), 1))
                p = a
            else:
                steps.append((p, ((p[0] + 0.5 + (t[0] + d[0]) / 2), (p[1] + 0.5 + (t[1] + d[1]) / 2)), 2))
                p = b_
                d = (-t[0], -t[1])
        print(mv, gl, p, len(steps))
        pos[mv] = p
        plans.append((mv, steps, p))
    ev = []
    t0 = 0
    T = 0
    for mv, steps, p in plans:
        q = sum(s[2] for s in steps)
        ev.append((mv, t0, t0 + q, steps, p))
        T = max(T, t0 + q)
        t0 += max(4, min(q, 5))
    # a cube may only start its second journey after the first
    f = 3
    W, H = 1240, 560
    cs = 66.0
    fr = []
    base = {i: p for i, p in enumerate(start)}
    CL = [SENSE, THINK, ACT, AMB, (0.10, 0.44, 0.47), (0.52, 0.48, 0.82)]
    # check schedule: second journey later than first arrival; shift if needed
    last = {}
    ev2 = []
    sh = 0
    for mv, a, b_, st, p in ev:
        a += sh
        b_ += sh
        if mv in last and a < last[mv]:
            k = last[mv] - a
            sh += k
            a += k
            b_ += k
        if mv == 0 and mv in last:
            k = max(0, max(x[2] for x in ev2) - a + 0)
            sh += k
            a += k
            b_ += k
        last[mv] = b_
        ev2.append((mv, a, b_, st, p))
    T = max(x[2] for x in ev2)
    print('ticks', T)
    for k in range(T * f + 1):
        t = k / f
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        clipbox(c, 3, 3, W - 6, H - 6)
        X = lambda p: (30 + p[0] * cs, 350 - p[1] * cs)
        c.c.set_source_rgb(0.36, 0.42, 0.47)
        [(c.c.rectangle(*X((x, y + 1)), cs + 1, cs + 1), c.c.fill()) for x, y in G]
        c.c.rectangle(0, 350 + 3 * cs - 2, W, 200)
        c.c.fill()
        c.line([X((-1, 0)), X((7, 0)), X((7, -2)), X((10, -2)), X((10, 0)), X((20, 0))], (0.27, 0.33, 0.38), 5)
        cur = dict(base)
        mot = {}
        for mv, a, b_, st, p in ev2:
            if t >= b_:
                cur[mv] = p
            elif t >= a:
                q = t - a
                for s, cn, m_ in st:
                    if q < m_:
                        mot[mv] = (s, cn, ease(q - int(q)) * pi / 2 + int(q) * pi / 2)
                        break
                    q -= m_
        for i in range(6):
            s, cn, an = mot.get(i, (cur[i], (0, 0), 0.0))
            kk = c.c
            kk.save()
            o = X(cn)
            kk.translate(*o)
            kk.rotate(an)
            kk.translate(-o[0], -o[1])
            q = X((s[0], s[1] + 1))
            c.rrect(q[0] + 3, q[1] + 3, cs - 6, cs - 6, 11, fill=CL[i])
            c.circ(q[0] + cs / 2, q[1] + cs / 2, 12, fill=WHITE, a=0.85)
            [c.circ(q[0] + cs / 2 + dx * 20, q[1] + cs / 2 + dy * 20, 4, fill=WHITE, a=0.8) for dx, dy in ((1, 1), (-1, 1), (1, -1), (-1, -1))]
            kk.restore()
        c.c.restore()
        c.text(24, 48, 'Six equal cubes: first a bridge, then a caravan', 36, INK, True)
        fr.append(c.arr())
    fr = fr[int(T * f * 0.42) :] + [fr[-1]] * 14 + [fr[0]] * 6 + fr[: int(T * f * 0.42)]
    write_gif(fr, GIF + 'B1_part2_slide42_topic8_mod.gif', 16, 64, dither='none')

# FIGURE B1_part2_slide38_topic8_opener.gif
#        B1, part 2, slide 38 "What else can a body be?" | topic B1.8 Soft, modular, tiny
#        only this one: python3 B1/B1_part2_animations_mobile_manipulation_soft_robots_recording.py o8
if do('o8'):
    S = 900
    N = 110
    fr = []
    q = np.linspace(0, 2 * pi, 4000, endpoint=False)
    PEG = [(300, 300), (600, 300), (300, 600), (600, 600), (450, 450)]
    cx = 450 + 300 * np.sin(q)
    cy = 450 + 235 * np.sin(2 * q)
    gx, gy = np.gradient(cx), np.gradient(cy)
    gn = np.hypot(gx, gy)
    wv = 30 * np.sin(13 * q)
    cx, cy = cx - gy / gn * wv, cy + gx / gn * wv
    d = np.r_[0, np.cumsum(np.hypot(np.diff(np.r_[cx, cx[0]]), np.diff(np.r_[cy, cy[0]])))]
    TL = d[-1]
    PX = lambda s: (np.interp(s % TL, d, np.r_[cx, cx[0]]), np.interp(s % TL, d, np.r_[cy, cy[0]]))
    body = TL * 0.46
    m = 58
    A_ = np.array((0.27, 0.78, 0.80))
    B_ = np.array((0.62, 0.57, 0.95))
    print('length', TL)
    for k in range(N):
        c = Cv(S, S, DK)
        h = TL * k / N
        c.line([(float(a), float(b)) for a, b in zip(cx[::25], cy[::25])], (0.24, 0.32, 0.39), 5, 0.9, [3, 14], close=True)
        for i in range(m, -1, -1):
            p = PX(h - body * i / m)
            w = (29 if i > 4 else 25 + i * 0.9) * (1 if i < m * 0.6 else 1 - 0.72 * (i - m * 0.6) / (m * 0.4))
            col = tuple(A_ * (1 - i / m) + B_ * (i / m))
            c.circ(p[0], p[1], w + 4, fill=DK)
            c.circ(p[0], p[1], w, fill=col)
            c.circ(p[0], p[1], w * 0.34, fill=DK, a=0.45) if i % 2 == 0 and i > 1 else None
        p, z = PX(h), PX(h + 6)
        a = math.atan2(z[1] - p[1], z[0] - p[0])
        [c.circ(p[0] + 15 * c_(a + s * 0.95), p[1] + 15 * s_(a + s * 0.95), 7, fill=AMB) for s in (-1, 1)]
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_slide38_topic8_opener.gif', 18, 96, dither='none')
