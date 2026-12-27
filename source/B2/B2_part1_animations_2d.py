import os, sys

sys.dont_write_bytecode = True  # the script reads the exercise and must not leave files in its folder
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
import types

m_ = types.ModuleType('controller')
m_.Supervisor = None
sys.modules['controller'] = m_
sys.path.insert(0, (ROOT + '/webots_exercises/B2_1_around_the_post/controllers/pick'))
import tools as T
from canvas2d import *

do = do_(sys.argv[1:])


def steps(a, b, size):
    """the points on the straight line from a to b on the joint map, at most size degrees apart"""
    n = max(1, math.ceil(T.far(a, b) / size))
    return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]


def link(c, a, b, w, col):
    c.line([a, b], col, w)


# ---- configuration space of the arm of the exercise
CW, CH = 560, 494


def cmap():
    a = np.zeros((CH, CW, 3), np.uint8)
    a[:] = (255, 255, 255)
    Q1 = np.linspace(-170, 170, CW // 4)
    Q2 = np.linspace(150, -150, CH // 4)
    for i, x in enumerate(Q1):
        for j, y in enumerate(Q2):
            if T.clearance((x, y)) <= 0:
                a[j * 4 : j * 4 + 4 + 2, i * 4 : i * 4 + 4] = (240, 185, 170)
    return a


def px(q):
    return (640 + 20 + (q[0] + 170) / 340 * CW, 100 + (150 - q[1]) / 300 * CH)


def arm2(c, q, o=(170, 330), sc=560, al=1.0, full=True):
    e, h = T.forward(q)
    X = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
    O = X((0, 0))
    E = X(e)
    Hh = X(h)
    hit = T.clearance(q) < 0
    c.line([O, E], (0.66, 0.71, 0.76) if not hit else (0.95, 0.70, 0.62), 36, al)
    c.line([E, Hh], (0.74, 0.78, 0.82) if not hit else (0.97, 0.78, 0.72), 30, al)
    if full:
        c.circ(*O, 26, fill=INK)
        c.circ(*E, 18, fill=SENSE)
        c.circ(*Hh, 15, fill=THINK)
    return Hh


def base(t1='The arm, seen from above', t2='two joints, one post', r1='The same arm as one point', r2='shoulder angle → , elbow angle ↑'):
    c = Cv(1240, 620)
    panel(c, 0, 620, 620, t1, t2)
    panel(c, 640, 600, 620, r1, r2)
    a = c.arr()
    a[100 : 100 + CH, 660 : 660 + CW] = CM
    c = from_arr(a)
    c.circ(170 + 0.40 * 560, 330, 0.025 * 560, fill=ACT)
    return c


if do('cspace') or do('rrt'):
    CM = cmap()
inv = lambda p, s=-1: (lambda q: q)(T.Cell.inverse(type('X', (), {'sign': s})(), p))
A_ = inv((0.42 * c_(math.radians(-50)), 0.42 * s_(math.radians(-50))))
B_ = inv((0.42 * c_(math.radians(50)), 0.42 * s_(math.radians(50))))

# FIGURE B2_part1_slide21_topic2_cspace.gif
#        B2, part 1, slide 21 "The whole arm becomes one point" | topic B2.2 Motion planning with MoveIt 2 | book: Figure 12.7 (page 181)
#        only this one: python3 B2/B2_part1_animations_2d.py cspace
if do('cspace'):
    pl = T.planner(A_, B_, 0.02)
    den = [q for a, b in zip(pl, pl[1:]) for q in steps(a, b, 1.0)[1:]]
    den = [A_] + den
    st = steps(A_, B_, 1.0)
    fr = []
    print('start', A_, B_, [tuple(round(v) for v in q) for q in pl])

    def seq(path, n):
        return [path[int(round(quintic_(k / (n - 1)) * (len(path) - 1)))] for k in range(n)]

    quintic_ = lambda u: u**3 * (10 - 15 * u + 6 * u * u)
    hit = [i for i, q in enumerate(st) if T.clearance(q) < 0][0]
    for lab, path, n, col in (('straight: touches the post', st[: hit + 1], 26, ACT), ('around: free all the way', den, 56, GRN)):
        P = seq(path, n)
        tr = []
        for k, q in enumerate(P + [P[-1]] * 12):
            c = base()
            h = arm2(c, q)
            tr.append(h)
            c.line(tr[:n], AMB, 5, 0.9) if len(tr) > 1 else None
            full = [px(z) for z in (st if col == ACT else pl)]
            c.line(full, col, 4, 0.9, [4, 11])
            c.line([px(z) for z in P[: min(k, n - 1) + 1]], col, 6) if k else None
            c.circ(*px(A_), 9, fill=INK)
            c.circ(*px(B_), 9, stroke=INK, w=4)
            c.circ(*px(q), 13, fill=col, stroke=INK, w=3)
            c.text(24, 596, lab, 32, col, True)
            c.text(px((0, 0))[0] + 40, 130, 'red: collision', 28, ACT, True)
            fr.append(c.arr())
    write_gif(fr[38:] + fr[:38], GIF + 'B2_part1_slide21_topic2_cspace.gif', 14, 64, dither='none')

# FIGURE B2_part1_slide22_topic2_rrt.gif
#        B2, part 1, slide 22 "Two trees that grow towards each other" | topic B2.2 Motion planning with MoveIt 2 | book: Figure 12.8 (page 182)
#        only this one: python3 B2/B2_part1_animations_2d.py rrt
if do('rrt'):
    r = np.random.default_rng(3)
    V = [A_]
    Pn = [-1]
    E = []
    done = None
    free = lambda a, b: all(T.clearance(q) > 0.01 for q in steps(a, b, 2.0))
    while done is None and len(V) < 900:
        x = B_ if r.random() < 0.06 else (r.uniform(-170, 170), r.uniform(-150, 150))
        i = min(range(len(V)), key=lambda k: (V[k][0] - x[0]) ** 2 + (V[k][1] - x[1]) ** 2)
        v = (x[0] - V[i][0], x[1] - V[i][1])
        L = math.hypot(*v)
        if L < 1e-6:
            continue
        n = (V[i][0] + v[0] * min(1, 16 / L), V[i][1] + v[1] * min(1, 16 / L))
        okk = free(V[i], n)
        E.append((V[i], n if okk else None, x))
        if okk:
            V.append(n)
            Pn.append(i)
            if math.hypot(n[0] - B_[0], n[1] - B_[1]) < 16 and free(n, B_):
                V.append(B_)
                Pn.append(len(V) - 2)
                done = len(V) - 1
    path = []
    i = done
    while i >= 0:
        path.append(V[i])
        i = Pn[i]
    path = path[::-1]
    sh = [path[0]]
    i = 0
    while i < len(path) - 1:
        j = len(path) - 1
        while j > i + 1 and not free(path[i], path[j]):
            j -= 1
        i = j
        sh.append(path[i])
    print('tries', len(E), 'nodes', len(V), 'path', len(path), 'short', len(sh))
    fr = []
    g_ = []

    def draw(k, ph, q=None):
        c = base('The arm tries the way' if ph == 2 else 'A random planner', 'the path is found' if ph == 2 else f'{k} random attempts', r2='red: collision')
        for a, b, x in E[:k]:
            if b:
                c.line([px(a), px(b)], THINK, 3, 0.75)
        if ph == 0 and k:
            c.circ(*px(E[k - 1][2]), 7, fill=GRY)
        if ph >= 1:
            c.line([px(z) for z in path], AMB, 8)
        if ph == 2:
            c.line([px(z) for z in sh], GRN, 8)
        c.circ(*px(A_), 11, fill=INK)
        c.circ(*px(B_), 11, stroke=INK, w=5)
        q = q or A_
        if ph < 2:
            arm2(c, A_, al=0.9)
            arm2(c, B_, al=0.35, full=False)
            c.text(24, 596, 'start: solid,  goal: pale', 30, INK, True)
        else:
            arm2(c, q)
            c.text(24, 596, 'green: after cutting corners', 30, GRN, True)
        if ph == 2:
            c.circ(*px(q), 13, fill=GRN, stroke=INK, w=3)
        return c.arr()

    st_ = max(1, len(E) // 60)
    fr = [draw(k, 0) for k in range(0, len(E) + 1, st_)] + [draw(len(E), 1)] * 14
    den = [sh[0]] + [q for a, b in zip(sh, sh[1:]) for q in steps(a, b, 2.0)[1:]]
    n = 44
    fr += (
        [draw(len(E), 2, den[int(quintic(k / (n - 1)) * (len(den) - 1))]) for k in range(n)]
        if 0
        else [draw(len(E), 2, den[int((lambda u: u**3 * (10 - 15 * u + 6 * u * u))(k / (n - 1)) * (len(den) - 1))]) for k in range(n)]
    )
    write_gif(fr, GIF + 'B2_part1_slide22_topic2_rrt.gif', 12, 64, dither='none', hold_last=24)
# ---- shapes of the workspaces

# FIGURE B2_part1_slide07_topic1_ws.png
#        B2, part 1, slide 7 "Every family has its own space" | topic B2.1 Arm types | book: Figure 12.2 (page 177)
#        only this one: python3 B2/B2_part1_animations_2d.py ws
if do('ws'):
    W, H = 1240, 560
    c = Cv(W, H)
    for i, (t, sub) in enumerate(
        (
            ('6 or 7 axes', 'a thick shell, seen from the side'),
            ('SCARA', 'a ring, seen from above'),
            ('delta', 'a flat bowl, seen from the side'),
            ('gantry', 'a box, as large as you build it'),
        )
    ):
        x = i * 312
        panel(c, x, 304, H, t, '', INK, sz=33)
        w = sub.split(', ')
        c.text(x + 22, 80, w[0] + (',' if len(w) > 1 else ''), 26, GRY)
        c.text(x + 22, 110, w[1] if len(w) > 1 else '', 26, GRY)
        o = (x + 152, 360)
        S = 150
        yy, xx = np.mgrid[0:H, 0:W]
        X = (xx - o[0]) / S
        Y = -(yy - o[1]) / S
        if i == 0:
            m = (np.hypot(X, Y) < 0.93) & (np.hypot(X, Y) > 0.28) & (Y > -0.62)
        elif i == 1:
            r_ = np.hypot(X, Y)
            m = (r_ < 0.93) & (r_ > 0.33) & (np.abs(np.degrees(np.arctan2(X, Y))) < 142)
        elif i == 2:
            from math import hypot

            m = np.zeros((H, W), bool)
            Rb, Re, L, l = 0.26, 0.07, 0.46, 1.10
            for u in range(x + 6, x + 298, 2):
                for v_ in range(130, 540, 2):
                    px_, pz = (u - o[0]) / S, -(v_ - (o[1] - 190)) / S
                    ok = True
                    for q in range(3):
                        a = 2 * pi * q / 3 + pi / 2
                        e = (c_(a), s_(a))
                        tt = (-s_(a), c_(a))
                        wx, wy = px_ + e[0] * Re - e[0] * Rb, 0 + e[1] * Re - e[1] * Rb
                        p = wx * e[0] + wy * e[1]
                        y_ = wx * tt[0] + wy * tt[1]
                        z = pz
                        ll = l * l - y_ * y_
                        K = (p * p + z * z + L * L - ll) / (2 * L)
                        ro = math.hypot(p, z)
                        if abs(K) > ro:
                            ok = False
                            break
                        th = math.atan2(z, p) + math.acos(K / ro)
                        if not (-1.35 < th < 0.75):
                            ok = False
                            break
                    if ok and pz < -0.35:
                        m[v_ : v_ + 2, u : u + 2] = True
        else:
            m = (np.abs(X) < 0.86) & (np.abs(Y) < 0.62)
        a = c.arr()
        mm = m & (xx > x + 4) & (xx < x + 300) & (yy < H - 6)
        a[mm] = (a[mm] * 0.35 + np.array([11, 138, 143]) * 0.65).astype(np.uint8)
        c = from_arr(a)
        if i == 0:
            c.rrect(o[0] - 20, o[1] + 60, 40, 36, 5, fill=INK)
            c.line([(o[0], o[1] + 70), (o[0], o[1]), (o[0] + 62, o[1] - 62), (o[0] + 118, o[1] - 22)], INK, 13)
            [c.circ(*p, 9, fill=ACT) for p in ((o[0], o[1]), (o[0] + 62, o[1] - 62), (o[0] + 118, o[1] - 22))]
        if i == 1:
            c.line([o, (o[0] + 58, o[1] - 52), (o[0] + 30, o[1] - 112)], INK, 15)
            c.circ(*o, 20, fill=INK)
            c.circ(o[0] + 58, o[1] - 52, 9, fill=ACT)
            c.circ(o[0] + 30, o[1] - 112, 9, fill=ACT)
        if i == 2:
            y0 = o[1] - 190
            c.rrect(o[0] - 52, y0 - 12, 104, 20, 6, fill=INK)
            [c.line([(o[0] + s * 39, y0), (o[0] + s * 100, y0 + 40), (o[0] + s * 10, y0 + 168)], INK if s else GRY, 7) for s in (-1, 1)]
            c.rrect(o[0] - 16, y0 + 164, 32, 12, 4, fill=ACT)
        if i == 3:
            c.line([(x + 14, o[1] - 108), (x + 290, o[1] - 108)], INK, 10)
            c.line([(o[0] + 30, o[1] - 108), (o[0] + 30, o[1] + 10)], INK, 9)
            c.circ(o[0] + 30, o[1] + 16, 9, fill=ACT)
            c.line([(x + 18, o[1] - 108), (x + 18, o[1] + 110)], INK, 8)
            c.line([(x + 286, o[1] - 108), (x + 286, o[1] + 110)], INK, 8)
    a = c.arr()
    cv2.imwrite(AS + 'B2_part1_slide07_topic1_ws.png', a[..., ::-1])
# ---- ladder logic scan

# FIGURE B2_part1_slide44_topic6_ladder.gif
#        B2, part 1, slide 44 "The PLC: simple, slow, never tired" | topic B2.6 Industrial practice
#        only this one: python3 B2/B2_part1_animations_2d.py ladder
if do('ladder'):
    W, H = 1240, 600
    fr = []
    N = 132
    # timeline: door closed, start pressed for a moment, part arrives, robot busy, done
    for k in range(N):
        t = k / N
        door = not (0.62 < t < 0.80)
        start = 0.12 < t < 0.19 or 0.86 < t < 0.92
        run = (0.12 < t < 0.62) or t > 0.86
        part = 0.26 < t < 0.40
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        c.text(24, 46, 'A PLC checks every line, again and again', 34, INK, True)
        c.text(24, 84, 'power flows from left to right if every contact on the way is closed', 28, GRY)
        x0, x1 = 70, 1170
        c.line([(x0, 120), (x0, 560)], INK, 8)
        c.line([(x1, 120), (x1, 560)], INK, 8)

        def con(x, y, n, on, neg=False):
            col = GRN if on else GRY
            c.line([(x - 14, y - 24), (x - 14, y + 24)], col, 6)
            c.line([(x + 14, y - 24), (x + 14, y + 24)], col, 6)
            c.line([(x - 20, y + 22), (x + 20, y - 22)], col, 5) if neg else None
            c.text(x, y - 38, n, 27, INK if on else GRY, on, 'c')

        def coil(x, y, n, on):
            c.circ(x, y, 25, fill=GRN if on else LT, stroke=GRN if on else GRY, w=6)
            c.text(x, y - 38, n, 27, INK if on else GRY, on, 'c')

        def wire(p, on):
            c.line(p, GRN if on else (0.72, 0.76, 0.80), 7 if on else 4)

        y1, y2, yb = 220, 470, 320
        L = start or run
        a = door
        on1 = L and a and run
        wire([(x0, y1), (236, y1)], True)
        wire([(264, y1), (420, y1)], start)
        con(250, y1, 'start button', start)
        wire([(150, y1), (150, yb), (236, yb)], True)
        wire([(264, yb), (420, yb), (420, y1)], run)
        con(250, yb + 0, '', run)
        c.text(250, yb + 58, 'running', 27, INK if run else GRY, run, 'c')
        wire([(420, y1), (606, y1)], L)
        con(620, y1, 'door closed', door)
        wire([(634, y1), (975, y1)], L and door)
        coil(1000, y1, 'running', run)
        wire([(1025, y1), (x1, y1)], True)
        busy = 0.40 < t < 0.60
        wire([(x0, y2), (236, y2)], True)
        con(250, y2, 'running', run)
        wire([(264, y2), (486, y2)], run)
        con(500, y2, 'part is there', part)
        wire([(514, y2), (736, y2)], run and part)
        con(750, y2, 'robot free', not busy)
        wire([(764, y2), (975, y2)], run and part and not busy)
        coil(1000, y2, 'robot: start!', run and part and not busy)
        wire([(1025, y2), (x1, y2)], True)
        msg = (
            'stopped: the door is open'
            if not door
            else 'the robot gets its order' if (run and part) else 'the robot is working' if busy else 'running, waiting for a part' if run else 'press start'
        )
        c.text(24, 584, msg, 32, ACT if not door else GRN if run else GRY, True)
        fr.append(c.arr())
    j = int(0.33 * N)
    write_gif(fr[j:] + fr[:j], GIF + 'B2_part1_slide44_topic6_ladder.gif', 10, 48, dither='none')
# ---- handshake timing

# FIGURE B2_part1_slide45_topic6_shake.png
#        B2, part 1, slide 45 "Two computers shake hands" | topic B2.6 Industrial practice | book: Figure 12.12 (page 187)
#        only this one: python3 B2/B2_part1_animations_2d.py shake
if do('shake'):
    W, H = 1240, 520
    c = Cv(W, H)
    c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
    S = [
        ('robot: ready', THINK, [(0, 1), (0.20, 0), (0.80, 1)]),
        ('PLC: start', ACT, [(0, 0), (0.16, 1), (0.28, 0)]),
        ('robot: busy', THINK, [(0, 0), (0.20, 1), (0.70, 0)]),
        ('robot: done', THINK, [(0, 0), (0.70, 1), (0.80, 0)]),
        ('PLC: belt', ACT, [(0, 1), (0.12, 0), (0.80, 1)]),
    ]
    x0, x1 = 300, 1200
    X = lambda t: x0 + (x1 - x0) * t
    for i, (n, col, ev) in enumerate(S):
        y = 96 + i * 92
        c.text(24, y + 4, n, 33, col, True)
        pts = []
        for (t, v), nx in zip(ev, ev[1:] + [(1, None)]):
            Yv = y + 18 - 52 * v
            pts += [(X(t), Yv), (X(nx[0]), Yv)]
        c.line(pts, col, 6)
    for t, l in ((0.12, '1'), (0.16, '2'), (0.20, '3'), (0.70, '4'), (0.80, '5')):
        c.line([(X(t), 46), (X(t), 490)], GRY, 2, 0.7, [5, 9])
        c.circ(X(t), 30, 17, fill=INK)
        c.text(X(t), 40, l, 27, WHITE, True, 'c')
    a = c.arr()
    cv2.imwrite(AS + 'B2_part1_slide45_topic6_shake.png', a[..., ::-1])

# FIGURE B2_part1_slide42_topic6_opener.gif
#        B2, part 1, slide 42 "What does a factory want?" | topic B2.6 Industrial practice
#        only this one: python3 B2/B2_part1_animations_2d.py o4
if do('o4'):
    S = 900
    N = 100
    fr = []
    o = (450, 560)
    L1, L2 = 215, 185

    def ik2(p):
        x, y = p[0] - o[0], o[1] - p[1]
        D = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2)
        q2 = math.atan2(-math.sqrt(max(0, 1 - D * D)), D)
        return math.atan2(y, x) - math.atan2(L2 * s_(q2), L1 + L2 * c_(q2)), q2

    qq = lambda u: (lambda v: v**3 * (10 - 15 * v + 6 * v * v))(min(1, max(0, u)))
    for k in range(N):
        u = k / N
        c = Cv(S, S, DK)
        c.rrect(60, 60, 780, 780, 30, stroke=(0.40, 0.47, 0.54), lw=6)
        c.rrect(395, 833, 110, 14, 4, fill=DK)
        c.line([(395, 840), (505, 840)], AMB, 8, 1, [4, 16])
        c.rrect(80, 250, 740, 110, 14, fill=(0.25, 0.32, 0.38))
        [c.line([(80 + ((j * 62 + u * 310) % 740), 258), (80 + ((j * 62 + u * 310) % 740), 352)], (0.33, 0.41, 0.48), 4) for j in range(12)]
        c.rrect(640, 560, 150, 190, 14, fill=(0.25, 0.32, 0.38))
        pick = (450, 305)
        px_ = [pick[0] - 310 + 310 * 1.0 * u * 1.0 + 0]
        put = (715, 655)
        # part arrives at pick at u=.40 (belt keeps moving slowly up to there), robot meets it
        bx = lambda w: 140 + 310 * w / 0.42 if w < 0.42 else 450
        if u < 0.42:
            h = (450 + (put[0] - 450) * (1 - qq(u / 0.30)), 305 + (put[1] - 305) * (1 - qq(u / 0.30)))
        elif u < 0.50:
            h = pick
        elif u < 0.84:
            w = qq((u - 0.50) / 0.34)
            a0 = math.atan2(o[1] - 305, 0)
            r0 = o[1] - 305
            r1 = math.hypot(put[0] - o[0], put[1] - o[1])
            a1 = math.atan2(o[1] - put[1], put[0] - o[0])
            a = pi / 2 + (a1 - pi / 2) * w
            r_ = r0 + (r1 - r0) * w
            h = (o[0] + r_ * c_(a), o[1] - r_ * s_(a))
        else:
            h = put
        if u < 0.30:
            w = 1 - qq(u / 0.30)
            a1 = math.atan2(o[1] - put[1], put[0] - o[0])
            r0 = o[1] - 305
            r1 = math.hypot(put[0] - o[0], put[1] - o[1])
            a = pi / 2 + (a1 - pi / 2) * w
            r_ = r0 + (r1 - r0) * w
            h = (o[0] + r_ * c_(a), o[1] - r_ * s_(a))
        elif u < 0.42:
            h = pick
        for j in range(3):
            c.rrect(660 + 0, 580 + j * 0, 0.1, 0.1, 0.01, fill=DK)
        part = (bx(u), 305) if u < 0.46 else h if u < 0.88 else put
        [c.rrect(bx(u) - 310 * (1) / 0.42 * 0.42 - 24 + (-310) * (j - 1) * 0 - 0, 281, 48, 48, 8, fill=AMB) for j in (1,)] if 0 else None
        nx = 140 - 310 * (1 - u) / 0.42 * 0.42 + 310 * 0
        if u > 0.60:
            c.rrect(140 - 24 - (1 - u) / 0.40 * 80, 281, 48, 48, 8, fill=AMB)
        c.rrect(part[0] - 24, part[1] - 24, 48, 48, 8, fill=AMB)
        q1, q2 = ik2(h)
        e = (o[0] + L1 * c_(q1), o[1] - L1 * s_(q1))
        hh = (e[0] + L2 * c_(q1 + q2), e[1] - L2 * s_(q1 + q2))
        c.line([o, e], (0.86, 0.89, 0.92), 52)
        c.line([e, hh], (0.93, 0.95, 0.97), 42)
        c.circ(*o, 46, fill=(0.043, 0.62, 0.64))
        c.circ(*e, 27, fill=(0.043, 0.62, 0.64))
        c.circ(*hh, 21, fill=(0.55, 0.50, 0.92))
        on = 0.42 <= u < 0.88
        c.circ(140, 760, 17, fill=(0.30, 0.80, 0.45) if not on else (0.25, 0.32, 0.38))
        c.circ(190, 760, 17, fill=AMB if on else (0.25, 0.32, 0.38))
        fr.append(c.arr())
    write_gif(fr, GIF + 'B2_part1_slide42_topic6_opener.gif', 18, 64, dither='none')

# FIGURE B2_part1_slide43_topic6_cell.png
#        B2, part 1, slide 43 "A work cell from above" | topic B2.6 Industrial practice | book: Figure 12.11 (page 187)
#        only this one: python3 B2/B2_part1_animations_2d.py cell
if do('cell'):
    W, H = 1240, 900
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    fx0, fy0, fx1, fy1 = 90, 90, 890, 800
    c.rrect(fx0, fy0, fx1 - fx0, fy1 - fy0, 16, fill=WHITE, stroke=INK, lw=7)
    c.rrect(fx0 - 3, 300, 7, 170, 1, fill=LT)
    [c.line([(fx0, 310 + j * 25), (fx0 + 0, 310 + j * 25 + 12)], ACT, 8) for j in range(7)]
    c.rrect(520, fy1 - 6, 150, 13, 4, fill=AMB)
    c.rrect(20, 330, 560, 110, 12, fill=(0.74, 0.79, 0.83))
    [c.line([(60 + j * 56, 336), (60 + j * 56, 434)], (0.62, 0.68, 0.73), 4) for j in range(10)]
    [c.rrect(x - 22, 363, 44, 44, 7, fill=AMB) for x in (70, 250, 430)]
    c.rrect(610, 560, 200, 170, 12, fill=(0.74, 0.79, 0.83))
    [c.rrect(632 + i * 58, 582 + j * 58, 44, 44, 7, fill=AMB) for i in range(3) for j in range(2) if i + 2 * j < 4]
    o = (520, 600)
    e = (400, 520)
    h = (430, 392)
    c.line([o, e], (0.66, 0.71, 0.76), 52)
    c.line([e, h], (0.74, 0.78, 0.82), 42)
    c.circ(*o, 48, fill=INK)
    c.circ(*e, 26, fill=SENSE)
    c.circ(*h, 22, fill=THINK)
    c.rrect(395, 250, 70, 46, 8, fill=INK)
    c.circ(430, 273, 14, fill=SENSE)
    c.line([(430, 296), (430, 340)], SENSE, 3, 0.7, [4, 9])
    c.rrect(930, 110, 290, 120, 14, fill=THINK)
    c.text(1075, 165, 'PLC', 40, WHITE, True, 'c')
    c.text(1075, 203, 'decides the order', 27, WHITE, False, 'c')
    c.rrect(930, 270, 290, 120, 14, fill=INK)
    c.text(1075, 325, 'robot controller', 35, WHITE, True, 'c')
    c.text(1075, 363, 'moves the arm', 27, WHITE, False, 'c')
    c.rrect(980, 610, 190, 230, 20, fill=INK)
    c.rrect(1000, 632, 150, 110, 8, fill=(0.70, 0.86, 0.87))
    c.circ(1030, 785, 17, fill=ACT)
    [c.circ(1078 + i * 34, 770 + j * 32, 9, fill=GRY) for i in range(3) for j in range(2)]
    c.line([(1075, 230), (1075, 270)], GRY, 5)
    c.line([(1075, 390), (1075, 610)], GRY, 5)
    c.line([(930, 330), (700, 330), (560, 560)], GRY, 4, 0.8, [6, 10])
    c.line([(930, 170), (780, 170), (780, 60), (300, 60), (300, 330)], GRY, 4, 0.8, [6, 10])

    def lab(x, y, n, col=ACT):
        c.circ(x, y, 23, fill=col)
        c.text(x, y + 12, str(n), 33, WHITE, True, 'c')

    [lab(*p) for p in ((140, 250, 1), (520, 500, 2), (500, 250, 3), (850, 660, 4), (595, 770, 5), (140, 500, 6), (955, 600, 7), (955, 100, 8))]
    a = c.arr()
    cv2.imwrite(AS + 'B2_part1_slide43_topic6_cell.png', a[..., ::-1])
