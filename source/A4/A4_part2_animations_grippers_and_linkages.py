import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from A4_shared_gear_shapes import *
import json

_d = do_(sys.argv[1:])
do = lambda *n: any(_d(x) for x in n)
ease = lambda x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, x)))
BL = (0.78, 0.82, 0.86)
TOM = (0.86, 0.24, 0.18)


def prev(fr, ks, n='b'):
    cv2.imwrite(f'/tmp/robotics/A4/{n}.jpg', np.vstack([np.hstack([fr[k] for k in ks[i : i + 2]]) for i in range(0, len(ks), 2)])[..., ::-1][::2, ::2])


def pin(c, p, r=13, col=WHITE):
    c.circ(*p, r, fill=INK)
    c.circ(*p, r * 0.48, fill=col)


def fixed(c, p, s=1.0):
    c.line([(p[0] - 24 * s, p[1] + 34 * s), (p[0], p[1]), (p[0] + 24 * s, p[1] + 34 * s)], GRY, 6, 1, None, True, LT)
    c.line([(p[0] - 38 * s, p[1] + 35 * s), (p[0] + 38 * s, p[1] + 35 * s)], GRY, 6)


def hit(P, Q, a, b, sgn):
    """intersection of two circles: |X-P|=a, |X-Q|=b"""
    d = np.hypot(*(Q - P))
    x = (a * a - b * b + d * d) / (2 * d)
    h = math.sqrt(max(a * a - x * x, 0))
    u = (Q - P) / d
    return P + u * x + sgn * h * np.array([-u[1], u[0]])


# ---- soft gripper
def softfinger(c, o, side, k, L=300, n=8, p=0.0):
    """o: root, side: -1 left finger +1 right finger, k: total bend angle (rad) inwards"""
    th = pi / 2
    P = [np.array(o, float)]
    A = [th]
    ds = L / 60
    for i in range(60):
        th += side * k / 60
        P.append(P[-1] + ds * np.array([c_(th), s_(th)]))
        A.append(th)
    P = np.array(P)
    N = np.array([[-s_(a), c_(a)] for a in A]) * (-side)  # outward normal
    for i in range(n):
        a, b = int(i * 60 / n) + 1, int((i + 1) * 60 / n) - 1
        h = 34 + 18 * p
        q = [tuple(P[a] + N[a] * 4), tuple(P[a] + N[a] * h)]
        mid = (a + b) // 2
        bul = 10 + 10 * p
        k_ = c.c
        k_.new_path()
        k_.move_to(*q[0])
        k_.line_to(*q[1])
        m1 = P[a] + N[a] * (h + bul)
        m2 = P[b] + N[b] * (h + bul)
        e = P[b] + N[b] * h
        k_.curve_to(*m1, *m2, *e)
        k_.line_to(*(P[b] + N[b] * 4))
        k_.close_path()
        c.col(tuple(np.array([0.20, 0.72, 0.73]) * (1 - p) + np.array([0.95, 0.55, 0.30]) * p))
        k_.fill()
    c.line([tuple(x) for x in P], INK, 14)
    return P


# FIGURE A4_part2_slide16_topic6_soft.gif
#        A4, part 2, slide 16 "A finger without a joint" | topic A4.6 Oil, air and rubber
#        only this one: python3 A4/A4_part2_animations_grippers_and_linkages.py soft
if do('soft'):
    W, H = 1240, 640
    fr = []
    N = 84
    for k in range(N):
        u = k / N
        p = ease((u - 0.08) / 0.22) * (1 - ease((u - 0.80) / 0.12))
        lift = ease((u - 0.36) / 0.16) * (1 - ease((u - 0.62) / 0.14))
        c = Cv(W, H)
        panel(c, 0, 770, 640, 'Air in, and the finger bends', 'the back stretches, the front does not')
        panel(c, 786, 454, 640, 'One finger', '')
        dy = -95 * lift
        y0 = 230 + dy + 18
        c.rrect(385 - 170, y0 - 46, 340, 46, 8, fill=GRY)
        c.line([(385, 112), (385, y0 - 46)], GRY, 30)
        ty = 478 + dy if u < 0.80 else 478
        tx = 385
        c.line([(120, 560), (650, 560)], LINE, 8)
        c.circ(tx, ty, 80, fill=TOM)
        c.circ(tx - 26, ty - 28, 16, fill=(1, 0.62, 0.55))
        [c.line([(tx, ty - 78), (tx + 34 * c_(a), ty - 78 - 20 * s_(a) - 4)], GRN, 9) for a in (0.2, 1.2, 2.0, 2.95)]

        def okk(q):
            P = softfinger(Cv(4, 4), (385 + 138, y0), 1, q, 300, 8, 0)
            return np.hypot(P[:, 0] - tx, P[:, 1] - ty).min() >= 89

        if k == 0:
            lo_, hi_ = 0.0, 1.6
            for _ in range(16):
                m_ = (lo_ + hi_) / 2
                lo_, hi_ = (m_, hi_) if okk(m_) else (lo_, m_)
            kmax = lo_
            print('bend at contact', kmax)
        for sd in (-1, 1):
            softfinger(c, (385 + sd * 138, y0), sd, 0.03 + (kmax - 0.03) * p, 300, 8, p)
        # enlarged finger, pressure
        softfinger(c, (900, 150), -1, 0.02 + 1.65 * p, 360, 8, p)
        c.rrect(860, 104, 86, 40, 6, fill=GRY)
        c.text(1030, 120, 'pressure', 32, GRY, True)
        c.rrect(1030, 138, 180, 28, 6, fill=WHITE, stroke=GRY, lw=3)
        c.rrect(1033, 141, max(1, 174 * p), 22, 4, fill=ACT)
        c.text(1216, 574, 'no joint, no motor,', 32, INK, False, 'r')
        c.text(1216, 614, 'no bearing', 32, INK, False, 'r')
        fr.append(c.arr())
    k0 = int(0.5 * N)
    write_gif([fr[k0]] * 12 + fr[k0:] + fr[:k0], GIF + 'A4_part2_slide16_topic6_soft.gif', 14, 64, dither='none')
    prev(fr, (0, 14, 28, 46))
# ---- suction

# FIGURE A4_part2_slide22_topic7_suc.gif
#        A4, part 2, slide 22 "Suction: the air of the room does the work" | topic A4.7 Grippers and hands
#        only this one: python3 A4/A4_part2_animations_grippers_and_linkages.py suc
if do('suc'):
    W, H = 1240, 640
    fr = []
    N = 96
    rng = np.random.default_rng(2)
    for k in range(N):
        t = k / N
        c = Cv(W, H)
        for j, (nm, sub, col) in enumerate(
            (('Smooth surface', 'air is pumped out, the room presses', SENSE), ('Rough surface', 'air leaks in as fast as it goes out', ACT))
        ):
            x0 = j * 626
            panel(c, x0, 614, 640, nm, sub)
            X = x0 + 307
            yt = 430
            down = ease(t / 0.16)
            vac = ease((t - 0.20) / 0.14) * (1 - ease((t - 0.86) / 0.05))
            lift = ease((t - 0.38) / 0.14) * (1 - ease((t - 0.74) / 0.11))
            ly = -150 * lift * (1 if j == 0 else 1)
            held = j == 0
            yb = yt + (ly if held else 0)
            c.line([(x0 + 60, 560), (x0 + 554, 560)], LINE, 8)
            if j == 0:
                c.rrect(X - 120, yb, 240, 126, 6, fill=AMB)
            else:
                P = [(X - 120 + i * 12, yb + (6 if i % 2 else -4) * (1 if 1 else 0)) for i in range(21)]
                poly(c, P + [(X + 120, yb + 126), (X - 120, yb + 126)], (0.72, 0.52, 0.34))
            yc = yt - 130 + 130 * down + ly if t < 0.92 else yt - 130 * ease((t - 0.92) / 0.08)
            yc = min(yc, yt)
            w = 86
            f = 0.0 if t < 0.16 else 1.0
            sq = 12 * vac if (held or t < 0.5) else 0
            c.line([(X, max(yc - 240, 112)), (X, yc - 70)], GRY, 28)
            k_ = c.c
            k_.new_path()
            k_.move_to(X - 22, yc - 74 + sq)
            k_.line_to(X + 22, yc - 74 + sq)
            k_.curve_to(X + 30, yc - 40 + sq, X + w, yc - 30 + sq, X + w, yc)
            k_.line_to(X - w, yc)
            k_.curve_to(X - w, yc - 30 + sq, X - 30, yc - 40 + sq, X - 22, yc - 74 + sq)
            c.col(INK)
            k_.fill()
            k_.new_path()
            k_.move_to(X - w + 14, yc)
            k_.curve_to(X - 40, yc - 26 + sq, X - 12, yc - 46 + sq, X, yc - 54 + sq)
            k_.curve_to(X + 12, yc - 46 + sq, X + 40, yc - 26 + sq, X + w - 14, yc)
            k_.close_path()
            c.col((0.70, 0.86, 0.90) if vac < 0.5 or (j and t > 0.4) else (0.90, 0.95, 0.97))
            k_.fill()
            if 0.20 < t < 0.86:
                for q in range(5):
                    yy = yc - 80 - ((k * 9 + q * 36) % 170)
                    c.circ(X + 4 * s_(q * 2.0), yy, 6, fill=WHITE) if yy > 120 else None
                if j and t < 0.42:
                    for q in range(4):
                        z = ((k * 5 + q * 22) % 90) / 90
                        sd = 1 if q % 2 else -1
                        c.circ(X + sd * (w + 70 - 88 * z), yt - 6, 7, fill=ACT) if z < 0.95 else None
            if vac > 0.5 and (held or t < 0.44):
                (
                    [c.arrow(X + dx, yb + 126 + 50, X + dx, yb + 132, SENSE if held else GRY, 7, 20) for dx in (-80, -27, 27, 80)]
                    if yb + 180 < 620 and held and lift > 0.3
                    else None
                )
            msg = ('holds up to 75 N', 'the box stays')[j]
            c.text(x0 + 24, 612, msg, 34, col, True) if 0.5 < t < 0.86 else None
        fr.append(c.arr())
    k0 = int(0.70 * N)
    write_gif([fr[k0]] * 16 + fr[k0:] + fr[:k0], GIF + 'A4_part2_slide22_topic7_suc.gif', 14, 64, dither='none')
    prev(fr, (6, 30, 44, 68))


# ---- underactuated finger: one tendon, three joints
def closing(obst, ln=(150, 115, 95), base=(0.0, 0.0), r=19, steps=900):
    """the joints close one after the other: each joint turns until its own link or a link further out touches something. returns list of joint angles"""
    q = [0.0, 0.0, 0.0]
    out = []

    def pts(q):
        p = np.array(base, float)
        a = pi / 2
        P = []
        for L, t in zip(ln, q):
            a -= t
            e = p + L * np.array([c_(a), s_(a)])
            P.append(np.linspace(p, e, 14))
            p = e
        return P

    free = lambda q, i: all(obst(x) > r for x in np.vstack(pts(q)[i:]))
    lim = (2.0, 2.0, 2.0)  # not reached here: in all three pictures the touch stops the joints
    for s in range(steps):
        moved = False
        w = (1.0, 0.10, 0.07)
        for i in range(3):
            d = 0.004 * (w[i] if moved is False and i == 0 else 1.0 if not moved else w[i])
            t = list(q)
            t[i] += d
            if t[i] < lim[i] and free(t, i):
                q = t
                moved = True
        out.append(list(q))
        if not moved:
            break
    return out, pts


# FIGURE A4_part2_slide23_topic7_und.gif
#        A4, part 2, slide 23 "Fewer motors than joints" | topic A4.7 Grippers and hands | book: Figure 7.9 (page 104)
#        only this one: python3 A4/A4_part2_animations_grippers_and_linkages.py und
if do('und'):
    W, H = 1240, 640
    circ_ = lambda o, R: (lambda x: math.hypot(x[0] - o[0], x[1] - o[1]) - R)

    def box(o, w, h):
        return lambda x: math.hypot(max(abs(x[0] - o[0]) - w, 0), max(abs(x[1] - o[1]) - h, 0))

    def support(sh):  # the grey post behind the object. The finger can touch it, too
        xr, hh = sh[1][0] + sh[2], sh[1][1] + 24
        return box((xr + 14, hh / 2 - 14), 14, hh / 2 + 14)

    objs = [
        ('A ball', circ_((125, 100), 70), ('c', (125, 100), 70)),
        ('A box', box((130, 66), 54, 54), ('b', (130, 66), 54, 54)),
        ('A thin pen', circ_((100, 80), 24), ('c', (100, 80), 24)),
    ]
    runs = [closing(lambda x, o=o, w=support(o[2]): min(o[1](x), w(x)), steps=1500) for o in objs]
    print([len(r[0]) for r in runs], [np.degrees(r[0][-1]).round() for r in runs])
    fr = []
    N = 70
    for k in range(N):
        u = min(1, k / (N * 0.62))
        back = ease((k / N - 0.88) / 0.12)
        c = Cv(W, H)
        for i, ((nm, _, sh), (Q, pts)) in enumerate(zip(objs, runs)):
            x0 = i * 418
            panel(c, x0, 404, 640, nm)
            o = (x0 + 70, 470)
            T = lambda p: (o[0] + p[0] * 1.08, o[1] - p[1] * 1.08)
            f = u * (1 - back)
            q = Q[min(len(Q) - 1, int(f * (len(Q) - 1)))]
            if sh[0] == 'c':
                c.circ(*T(sh[1]), sh[2] * 1.08, fill=AMB)
            else:
                a = T((sh[1][0] - sh[2], sh[1][1] + sh[3]))
                c.rrect(*a, 2 * sh[2] * 1.08, 2 * sh[3] * 1.08, 8, fill=AMB)
            xr = sh[1][0] + sh[2]
            hh = sh[1][1] + 24
            a = T((xr, hh))
            c.rrect(a[0], a[1], 30, o[1] + 30 - a[1], 10, fill=GRY)
            c.rrect(x0 + 30, o[1] + 18, 344, 58, 10, fill=GRY)
            P = pts(q)
            J_ = [P[0][0], P[1][0], P[2][0], P[2][-1]]
            cols = (INK, (0.22, 0.30, 0.38), (0.32, 0.41, 0.50))
            [c.line([T(a), T(b)], cols[n], 41) for n, (a, b) in enumerate(zip(J_[:-1], J_[1:]))]
            c.line(
                [(o[0] - 18, o[1] + 76), (o[0] - 18, o[1] + 4)]
                + [T(np.array(j) + np.array([-13 * c_(sum(q[: n + 1]) * 0.6), 13 * s_(sum(q[: n + 1]) * 0.6)])) for n, j in enumerate(J_[:3])][1:]
                + [T(J_[3])],
                ACT,
                5,
            )
            [pin(c, T(j), 12) for j in J_[:3]]
            c.text(x0 + 24, 612, ' '.join(f'{math.degrees(v):.0f}°' for v in q), 36, INK, True)
            c.text(x0 + 380, 612, 'one motor', 30, ACT, True, 'r')
        fr.append(c.arr())
    write_gif([fr[int(N * 0.70)]] * 12 + fr, GIF + 'A4_part2_slide23_topic7_und.gif', 14, 64, dither='none')
    prev(fr, (0, 18, 30, 50))
# ---- forces on a gripped block

# FIGURE A4_part2_slide20_topic7_fric.png
#        A4, part 2, slide 20 "Only friction holds the cup" | topic A4.7 Grippers and hands
#        only this one: python3 A4/A4_part2_animations_grippers_and_linkages.py fric
if do('fric'):
    c = Cv(1240, 600)
    c.rrect(1, 1, 1238, 598, 18, fill=LT)
    X, Y = 620, 290
    c.rrect(X - 120, Y - 130, 240, 260, 8, fill=(0.62, 0.68, 0.73))
    for sd in (-1, 1):
        c.rrect(X - 182 if sd < 0 else X + 122, Y - 95, 60, 190, 10, fill=INK)
        c.arrow(X + sd * 380, Y + 20, X + sd * 196, Y + 20, ACT, 17, 44)
        c.arrow(X + sd * 88, Y + 86, X + sd * 88, Y - 96, SENSE, 14, 36)
    c.text(X - 380, Y - 22, 'press', 40, ACT, True)
    c.text(X + 380, Y - 22, 'press', 40, ACT, True, 'r')
    c.text(X - 250, Y - 176, 'friction', 40, SENSE, True, 'c')
    c.text(X + 250, Y - 176, 'friction', 40, SENSE, True, 'c')
    for sd in (-1, 1):
        c.line([(X + sd * 176, Y - 158), (X + sd * 102, Y - 74)], SENSE, 3)
    c.arrow(X, Y + 134, X, Y + 268, INK, 15, 38)
    c.text(X + 34, Y + 244, 'weight', 40, INK, True)
    c.text(X - 212, Y + 146, 'finger', 34, INK, False, 'c')
    c.text(X + 212, Y + 146, 'finger', 34, INK, False, 'c')
    cv2.imwrite(AS + 'A4_part2_slide20_topic7_fric.png', c.arr()[..., ::-1])
    cv2.imwrite('/tmp/robotics/A4/b.jpg', c.arr()[::2, ::2, ::-1])


# ---- counting degrees of freedom
def bars(c, P, col, w=26):
    for a, b in P:
        c.line([tuple(a), tuple(b)], col, w)


# FIGURE A4_part2_slide29_topic8_cnt.gif
#        A4, part 2, slide 29 "How many motors does a machine need?" | topic A4.8 Linkages | book: Figure 7.10 (page 106)
#        only this one: python3 A4/A4_part2_animations_grippers_and_linkages.py cnt
if do('cnt'):
    W, H = 1240, 560
    fr = []
    N = 96
    for k in range(N):
        t = 2 * pi * k / N
        c = Cv(W, H)
        panel(c, 0, 404, H, '3 bars', 'a frame')
        A = np.array([90, 430.0])
        B = np.array([314, 430.0])
        C = hit(A, B, 210, 250, -1)
        q = 5 * max(0, s_(3 * t)) ** 6
        bars(c, [(A, C), (B, C)], SENSE)
        bars(c, [(A, B)], GRY)
        [pin(c, p) for p in (A, B, C)]
        c.arrow(C[0] - 130 + q * 5, C[1], C[0] - 34 + q * 2, C[1], ACT, 10, 28)
        c.text(24, 536, '0 movements', 38, ACT, True)
        panel(c, 418, 404, H, '4 bars', 'one motor is enough')
        A = np.array([536, 372.0])
        B = np.array([746, 372.0])
        D = A + 92 * np.array([c_(t), -s_(t)])
        C = hit(D, B, 230, 170, -1)
        bars(c, [(A, B)], GRY)
        bars(c, [(D, C)], SENSE)
        bars(c, [(B, C)], SENSE)
        bars(c, [(A, D)], ACT)
        [pin(c, p) for p in (A, B, C, D)]
        c.text(442, 536, '1 movement', 38, SENSE, True)
        panel(c, 836, 404, H, '5 bars', 'needs two motors')
        A = np.array([956, 430.0])
        B = np.array([1120, 430.0])
        a1 = 1.95 + 0.28 * s_(t)
        a2 = 1.15 + 0.28 * s_(2 * t + 0.6)
        D = A + 130 * np.array([c_(a1), -s_(a1)])
        E = B + 130 * np.array([c_(a2), -s_(a2)])
        C = hit(D, E, 176, 176, 1)
        C = C if C[1] < D[1] else hit(D, E, 176, 176, -1)
        bars(c, [(A, B)], GRY)
        bars(c, [(D, C), (E, C)], SENSE)
        bars(c, [(A, D), (B, E)], ACT)
        [pin(c, p) for p in (A, B, C, D, E)]
        c.text(860, 536, '2 movements', 38, THINK, True)
        fr.append(c.arr())
    write_gif(fr[26:] + fr[:26], GIF + 'A4_part2_slide29_topic8_cnt.gif', 16, 48, dither='none')
    prev(fr, (0, 24, 48, 72))
# ---- the same four bars, another one held fixed

# FIGURE A4_part2_slide31_topic8_four.gif
#        A4, part 2, slide 31 "Four bars, many machines" | topic A4.8 Linkages
#        only this one: python3 A4/A4_part2_animations_grippers_and_linkages.py four
if do('four'):
    W, H = 1240, 640
    fr = []
    N = 100
    a, b, c3, d = 78.0, 236.0, 196.0, 252.0  # crank, coupler, rocker, ground: s+l <= p+q
    print('Grashof', a + d, '<=', b + c3)
    tr = []
    for k in range(N + N):
        t = 2 * pi * k / N + 0.4
        A = np.array([150, 470.0])
        B = A + [d, 0]
        D = A + a * np.array([c_(t), -s_(t)])
        C = hit(D, B, b, c3, -1)
        u = (C - D) / b
        nrm = np.array([u[1], -u[0]])
        Pp = D + u * b * 0.55 + nrm * 150
        tr.append(Pp)
        if k < N:
            continue
        c = Cv(W, H)
        panel(c, 0, 612, 640, 'Long bar fixed', 'the short one turns, the other swings')
        c.line([tuple(p) for p in tr[-N:]], AMB, 6, 0.9)
        poly(c, [tuple(D), tuple(C), tuple(Pp)], SENSE, 0.30)
        bars(c, [(D, C), (D, Pp), (C, Pp)], SENSE, 14)
        bars(c, [(A, B)], GRY, 18)
        bars(c, [(B, C)], THINK, 24)
        bars(c, [(A, D)], ACT, 24)
        fixed(c, A)
        fixed(c, B)
        [pin(c, p) for p in (A, B, C, D)]
        c.circ(*Pp, 14, fill=AMB)
        c.text(24, 580, 'crank and rocker', 36, INK, True)
        c.text(24, 618, 'yellow: the path of one point', 30, (0.72, 0.48, 0.05), True)
        # shortest link is the frame: both neighbours turn fully
        panel(c, 628, 612, 640, 'Short bar fixed', 'now two bars turn all the way round')
        A2 = np.array([895, 345.0])
        B2 = A2 + [a * 0.8, 0]
        D2 = A2 + b * 0.80 * np.array([c_(t), -s_(t)])
        C2 = hit(D2, B2, c3 * 0.80, d * 0.80, 1)
        bars(c, [(D2, C2)], THINK, 24)
        bars(c, [(B2, C2)], GRY, 24)
        bars(c, [(A2, D2)], SENSE, 24)
        c.line([tuple(A2), tuple(B2)], ACT, 24)
        fixed(c, A2, 0.7)
        fixed(c, B2, 0.7)
        [pin(c, p) for p in (A2, B2, C2, D2)]
        c.text(652, 580, 'double crank', 36, INK, True)
        c.text(652, 618, 'same colour, same bar', 30, GRY, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part2_slide31_topic8_four.gif', 16, 64, dither='none')
    prev(fr, (0, 25, 50, 75))
# ---- a leg found by a search program (A4/A4_part2_leg_linkage_search.py)
LEG = (1.0, 3.054, 1.309, 2.926, -0.331, 3.373, 4.329, 1.0)


def leg(t, p=LEG):
    a, b, c_3, d, ang, px, py, sg = p
    A = np.array([a * c_(t), a * s_(t)])
    B = d * np.array([c_(ang), s_(ang)])
    v = B - A
    D = np.hypot(*v)
    x = (b * b - c_3 * c_3 + D * D) / (2 * D)
    h = math.sqrt(b * b - x * x)
    u = v / D
    n = np.array([-u[1], u[0]])
    C = A + u * x + sg * h * n
    w = (C - A) / b
    m = np.array([-w[1], w[0]])
    return np.zeros(2), B, A, C, A + w * px + m * py


if do('leg', 'cheb', 'o8'):
    PT = np.array([leg(2 * pi * j / 720)[4] for j in range(720)])
    lo = PT[:, 1].max()
    st = np.ptp(PT[:, 0])
    on = PT[:, 1] > lo - 0.035 * st
    vx = np.gradient(PT[:, 0]) * 720
    print(
        'flat',
        on.mean().round(3),
        'stride',
        st.round(2),
        'speed on ground per turn',
        vx[on].mean().round(2),
        'spread',
        vx[on].std().round(2),
        'x',
        PT[:, 0].min().round(2),
        PT[:, 0].max().round(2),
        'low',
        lo.round(2),
    )
    VG = vx[on].mean()

# FIGURE A4_part2_slide32_topic8_cheb.gif
#        A4, part 2, slide 32 "Nobody drew this leg" | topic A4.8 Linkages
#        only this one: python3 A4/A4_part2_animations_grippers_and_linkages.py cheb
if do('cheb'):
    W, H = 1240, 640
    fr = []
    N = 96
    s = 88
    o = np.array([250, 172.0])
    T = lambda p: (o[0] + p[0] * s, o[1] + p[1] * s)
    for k in range(N):
        t = 2 * pi * k / N
        O, B, A, C, E = leg(t)
        c = Cv(W, H)
        panel(c, 0, 830, 640, '')
        yg = T((0, lo))[1] + 20
        c.line([(40, yg), (790, yg)], GRY, 6)
        c.line([T(p) for p in PT[::4]] + [T(PT[0])], AMB, 7, 0.9)
        [c.circ(*T(leg(2 * pi * j / 24)[4]), 9, fill=(0.80, 0.52, 0.08)) for j in range(24)]
        poly(c, [T(A), T(C), T(E)], SENSE, 0.28)
        bars(c, [(T(A), T(C)), (T(A), T(E)), (T(C), T(E))], SENSE, 15)
        bars(c, [(T(B), T(C))], THINK, 24)
        bars(c, [(T(O), T(A))], ACT, 24)
        [(c.rrect(T(p)[0] - 34, T(p)[1] - 60, 68, 26, 6, fill=INK), c.line([T(p), (T(p)[0], T(p)[1] - 40)], INK, 14)) for p in (O, B)]
        [pin(c, T(p)) for p in (O, B, A, C)]
        c.circ(*T(E), 20, fill=INK)
        panel(c, 846, 394, 640, 'One turn of the crank', '24 dots, equal times')
        g_ = E[1] > lo - 0.035 * st
        cc = (1043, 312)
        for j in range(360):
            c.line([(cc[0] + 104 * c_(2 * pi * j / 360), cc[1] + 104 * s_(2 * pi * j / 360)), (cc[0] + 146 * c_(2 * pi * j / 360), cc[1] + 146 * s_(2 * pi * j / 360))], SENSE if on[2 * j] else ACT, 4)
        c.line([cc, (cc[0] + 96 * c_(t), cc[1] + 96 * s_(t))], INK, 14)
        c.circ(*cc, 16, fill=INK)
        c.text(870, 530, 'foot on the ground' if g_ else 'foot in the air', 38, SENSE if g_ else ACT, True)
        c.text(870, 584, 'on the ground: half the turn', 29, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part2_slide32_topic8_cheb.gif', 16, 64, dither='none')
    prev(fr, (0, 24, 48, 72))

# FIGURE A4_part2_slide28_topic8_opener.gif
#        A4, part 2, slide 28 "Can bars and pins think?" | topic A4.8 Linkages
#        only this one: python3 A4/A4_part2_animations_grippers_and_linkages.py o8
if do('o8'):
    S = 800
    N = 72
    fr = []
    s = 64
    per = abs(VG)
    n_ = 4
    tick = per / n_
    T_ = (0.27, 0.78, 0.80)
    O_ = (0.96, 0.45, 0.28)
    V_ = (0.60, 0.55, 0.92)
    for k in range(N):
        u = k / N
        c = Cv(S, S, DK)
        yg = 640
        y0 = yg - 18 - lo * s
        t = 2 * pi * u
        sh = (per * u) % tick * (1 if VG > 0 else -1)
        c.line([(0, yg), (S, yg)], (0.30, 0.38, 0.46), 5)
        [c.line([((x * tick + sh) * s, yg + 14), ((x * tick + sh) * s - 20, yg + 46)], (0.24, 0.31, 0.38), 7) for x in range(-1, 13)]
        for ph, xb in sorted(((0, 118), (pi, 118), (pi / 2, 392), (1.5 * pi, 392)), key=lambda q: -(q[0] >= pi)):
            O, B, A, C, E = leg(t + ph)
            dim = 0.50 if ph >= pi else 1.0
            f = lambda col: tuple(np.array(col) * dim + np.array(DK) * (1 - dim))
            X = lambda p: (xb + p[0] * s, y0 + p[1] * s)
            poly(c, [X(A), X(C), X(E)], f(T_), 0.32)
            bars(c, [(X(A), X(C)), (X(A), X(E)), (X(C), X(E))], f(T_), 12)
            c.line([X(B), X(C)], f(V_), 18)
            c.line([X(O), X(A)], f(O_), 18)
            [c.circ(*X(p), 7, fill=f(WHITE)) for p in (A, C)]
            c.circ(*X(E), 16, fill=f((0.85, 0.90, 0.94)))
        xB = B[0] * s
        yB = y0 + B[1] * s
        P = [(78, y0 + 30), (78, y0 - 56), (118 + xB - 20, yB - 46), (392 + xB + 42, yB - 46), (392 + xB + 42, yB + 28), (402, y0 + 30)]
        poly(c, P, (0.85, 0.90, 0.94))
        c.rrect(424, yB - 20, 116, 30, 12, fill=(0.95, 0.66, 0.23))
        [c.circ(xb + q[0] * s, y0 + q[1] * s, 12, fill=INK) for xb in (118, 392) for q in (np.zeros(2), B)]
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part2_slide28_topic8_opener.gif', 18, 96, dither='none')
    prev(fr, (0, 18, 36, 54))
# ---- six machines to count

# FIGURE A4_part2_slide35_topic8_six.png
#        A4, part 2, slide 35 "Count yourself: how many movements?" | topic A4.8 Linkages | book: Figure 7.11 (page 107)
#        only this one: python3 A4/A4_part2_animations_grippers_and_linkages.py six
if do('six'):
    c = Cv(1240, 660)
    names = ['a  door', 'b  desk lamp', 'c  roof truss', 'd  piston and crank', 'e  lifting table', 'f  drawing robot']
    for i, nm in enumerate(names):
        x = (i % 3) * 418
        y = (i // 3) * 334
        panel(c, x, 404, 320, nm, '', INK, y)

    def P(i, x, y):
        return np.array([(i % 3) * 418 + x, (i // 3) * 334 + y], float)

    # a door from above
    a = P(0, 96, 250)
    c.line([tuple(P(0, 40, 250)), tuple(a)], GRY, 24)
    c.line([tuple(P(0, 310, 250)), tuple(P(0, 372, 250))], GRY, 24)
    e = a + 214 * np.array([c_(0.6), -s_(0.6)])
    c.line([tuple(a), tuple(e)], SENSE, 24)
    arc(c, a, 214, 0.03, 0.56, GRY, 4, 0.6)
    pin(c, a)
    a = P(1, 110, 262)
    b_ = a + 130 * np.array([c_(1.75), -s_(1.75)])
    d = b_ + 150 * np.array([c_(0.35), -s_(0.35)])
    e = d + 44 * np.array([c_(-1.1), s_(1.1)])
    c.rrect(a[0] - 60, a[1] + 6, 120, 20, 8, fill=GRY)
    c.line([tuple(a), tuple(b_)], SENSE, 20)
    c.line([tuple(b_), tuple(d)], THINK, 20)
    poly(c, [tuple(d + [-10, -24]), tuple(d + [30, -10]), tuple(d + [52, 50]), tuple(d + [-34, 34])], AMB)
    [pin(c, p) for p in (a, b_, d)]
    A, B, C, D, E = P(2, 60, 250), P(2, 200, 250), P(2, 340, 250), P(2, 130, 130), P(2, 270, 130)
    bars(c, [(A, B), (B, C), (A, D), (D, B), (B, E), (E, C), (D, E)], SENSE, 18)
    [pin(c, p) for p in (A, B, C, D, E)]
    a = P(3, 100, 190)
    t = 0.9
    q = a + 62 * np.array([c_(t), -s_(t)])
    y = a[1]
    px = q[0] + math.sqrt(175**2 - (q[1] - y) ** 2)
    c.circ(*a, 78, stroke=GRY, w=4)
    c.line([(px - 46, y - 34), (P(3, 385, 0)[0], y - 34)], GRY, 8)
    c.line([(px - 46, y + 34), (P(3, 385, 0)[0], y + 34)], GRY, 8)
    c.line([tuple(a), tuple(q)], ACT, 22)
    c.line([tuple(q), (px, y)], SENSE, 18)
    c.rrect(px - 34, y - 27, 68, 54, 6, fill=THINK)
    [pin(c, p) for p in (a, q, (px, y))]
    a = P(4, 84, 252)
    L = 220
    th = 0.60
    dx, dy = L * c_(th), L * s_(th)
    c.rrect(a[0] - 34, a[1] + 12, dx + 104, 18, 4, fill=GRY)
    c.rrect(a[0] - 34, a[1] - dy - 34, dx + 104, 18, 4, fill=INK)
    for yy, col in ((a[1] - 15, GRY), (a[1] - dy - 15, INK)):  # slots on the right side
        c.rrect(a[0] + dx - 46, yy, 108, 30, 15, fill=WHITE, stroke=col, lw=5)
    for yy, col in ((a[1], GRY), (a[1] - dy, INK)):
        c.line([(a[0], yy), (a[0], yy + (16 if col is GRY else -18))], col, 16)
    c.line([tuple(a), (a[0] + dx, a[1] - dy)], SENSE, 18)
    c.line([(a[0] + dx, a[1]), (a[0], a[1] - dy)], THINK, 18)
    [pin(c, (a[0] + dx * g_, a[1] - dy * q)) for g_ in (0, 1) for q in (0, 1)]
    pin(c, (a[0] + dx / 2, a[1] - dy / 2))
    A, B = P(5, 150, 110), P(5, 254, 110)
    D = A + 100 * np.array([c_(2.5), s_(2.5)])
    E = B + 100 * np.array([c_(0.55), s_(0.55)])
    C = hit(D, E, 150, 150, 1)
    C = C if C[1] > D[1] else hit(D, E, 150, 150, -1)
    c.rrect(A[0] - 40, A[1] - 34, 184, 24, 8, fill=GRY)
    bars(c, [(D, C), (E, C)], SENSE, 16)
    bars(c, [(A, D), (B, E)], ACT, 20)
    [pin(c, p) for p in (A, B, C, D, E)]
    c.circ(*C, 16, fill=AMB)
    cv2.imwrite(AS + 'A4_part2_slide35_topic8_six.png', c.arr()[..., ::-1])
    cv2.imwrite('/tmp/robotics/A4/b.jpg', c.arr()[..., ::-1])
