import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from B2_shared_arm_kinematics import *
import pickle, json, glob

do = do_(sys.argv[1:])
P = pickle.load(open((ROOT + '/B2/intermediate/p2.pkl'), 'rb'))
J = json.load(open((ROOT + '/B2/B2_part2_numbers.json')))
O_ = (0.894, 0.341, 0.18)
T_ = (0.043, 0.541, 0.561)
V_ = (0.357, 0.318, 0.722)
A_ = (0.949, 0.663, 0.231)


def out(fr, name, fps, col=64, hold=14):
    (
        write_gif(fr, GIF + name, fps, col, hold_last=hold, dither='none')
        if 'dither' in write_gif.__code__.co_varnames
        else write_gif(fr, GIF + name, fps, col, hold_last=hold)
    )


def spring(c, x0, x1, y, col=V_, n=9, h=13, w=4):
    L = x1 - x0
    pts = [(x0, y)] + [(x0 + L * (0.12 + 0.76 * (i + 0.5) / n), y + (h if i % 2 else -h)) for i in range(n)] + [(x1, y)]
    c.line(pts, col, w)


# FIGURE B2_part2_slide05_topic3_wall.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_2d_and_recording.py wall
if do('wall'):
    W, H = 1240, 620
    N = [
        ('pos', 'Position', 'drives to its number', O_),
        ('imp', 'Spring', 'pulls to its number, gently', V_),
        ('force', 'Force', 'presses with 15 N', T_),
    ]
    fr = []
    n = len(P['wall']['pos'][0])
    sc = 3.4
    for k in list(range(0, 130, 3)) + list(range(130, n, 8)):
        c = Cv(W, H)
        for i, (m, t, s1, col) in enumerate(N):
            x0 = i * 418
            panel(c, x0, 404, H, t, s1, col)
            X, F = P['wall'][m]
            x = float(X[k])
            f = float(F[k])
            wx = x0 + 300
            hx = wx + 1000 * max(-0.06, x) * sc
            y = 250
            c.rrect(wx, 125, 86, 230, 4, fill=(0.62, 0.67, 0.72))
            c.line([(wx + 10 * sc, 118), (wx + 10 * sc, 366)], INK, 3, 1, [8, 8])
            c.rrect(hx - 58, y - 34, 58, 68, 10, fill=col)
            c.rrect(x0 + 18, y - 9, max(2, hx - 58 - x0 - 18), 18, 4, fill=(0.74, 0.78, 0.82))
            if m == 'imp':
                spring(c, hx - 29, wx + 10 * sc, y + 58, V_)
            fmax = 150
            c.rrect(x0 + 26, 452, 350, 26, 6, fill=(0.86, 0.89, 0.91))
            c.rrect(x0 + 26, 452, max(3, 350 * min(1, f / fmax)), 26, 6, fill=col)
            c.text(x0 + 26, 436, 'force on the wall', 28, GRY)
            c.text(x0 + 26, 548, f'{f:.0f} N', 58, col, True)
            if k >= n - 9:
                c.text(x0 + 26, 592, ('far too much', 'soft, but how much?', 'exactly as ordered')[i], 29, INK)
        c.text(26, 398, 'dashed: the wall in the plan', 26, GRY)
        fr.append(c.arr())
    out(fr, 'B2_part2_slide05_topic3_wall.gif', 14)

# FIGURE B2_part2_slide17_topic5_tele.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_2d_and_recording.py tele
if do('tele'):
    W, H = 1240, 520
    fr = []
    D = P['tele']
    ks = (0, 0.3, 0.6)
    cols = (T_, A_, O_)
    n = min(len(D[k][0]) for k in ks)
    sc = 118
    R0 = [p for p in D[0][1]]
    for q in list(range(0, n, 14)) + [n - 1]:
        c = Cv(W, H)
        for i, t in enumerate(ks):
            x0 = i * 418
            panel(c, x0, 404, H, 'no delay' if t == 0 else f'{t:.1f} s delay', '', '' and INK or INK)
            o = (x0 + 202, 302)
            f = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
            X, B, d = D[t]
            c.line([f(p) for p in B[::8]], (0.78, 0.82, 0.86), 16)
            L = [f(p) for p in X[: q + 1 : 4]]
            if len(L) > 1:
                c.line(L, cols[i], 5)
            c.circ(*f(X[q]), 13, fill=cols[i], stroke=WHITE, w=3)
            e = 10 * float(d[: q + 1].mean())
            c.text(x0 + 202, 308, f'{e:.1f} cm', 40, cols[i], True, 'c')
            c.text(x0 + 202, 340, 'mean error', 26, GRY, False, 'c')
        fr.append(c.arr())
    out(fr, 'B2_part2_slide17_topic5_tele.gif', 14)

# FIGURE B2_part2_slide22_topic7_look.gif (first edition, not used any more; the new one is B2_part2_topic7_look.gif)
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_2d_and_recording.py look
if do('look'):
    W, H = 1240, 620
    fr = []
    A = 1.05 * rz(0.0873)[:2, :2]
    sc = 1000.0
    s0 = np.array([-0.21, -0.10])
    g0 = np.array([0.13, 0.02])
    g1 = np.array([0.06, 0.13])
    n = 60

    def tgt(k):
        return g0 + (g1 - g0) * ease((k - 26) / 12)

    a = s0.copy()
    goal = s0 + A @ (g0 - s0)
    La = []
    b = s0.copy()
    Lb = []
    for k in range(n):
        La.append(s0 + (goal - s0) * ease(k / 34))
        Lb.append(b.copy())
        b = b + 0.16 * A @ (tgt(k) - b)
    for k in range(n):
        c = Cv(W, H)
        for i, (t, s1, L, col) in enumerate(
            (
                ('Look once, then move', 'the camera is off by 5° and 5 percent', La, O_),
                ('Look while you move', 'the same camera, 30 pictures per second', Lb, T_),
            )
        ):
            x0 = i * 626
            panel(c, x0, 614, H, t, s1, col)
            o = (x0 + 300, 372)
            f = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
            q = f(tgt(k))
            c.rrect(q[0] - 30, q[1] - 30, 60, 60, 8, fill=A_)
            c.circ(*q, 6, fill=WHITE)
            pts = [f(p) for p in L[: k + 1]]
            if len(pts) > 1:
                c.line(pts, col, 4, 0.7, [4, 9])
            h = f(L[k])
            c.circ(h[0], h[1], 26, stroke=col, w=7)
            c.line([(h[0] - 38, h[1]), (h[0] + 38, h[1])], col, 4)
            c.line([(h[0], h[1] - 38), (h[0], h[1] + 38)], col, 4)
            if i == 0 and k < 10:
                c.circ(*f(s0), 46, stroke=V_, w=4, a=1 - k / 10)
            if i == 1 and k % 4 < 2 and k < n - 6:
                c.circ(h[0], h[1], 46, stroke=V_, w=4, a=0.6)
            e = 1000 * np.linalg.norm(tgt(k) - L[k])
            c.text(x0 + 580, H - 32, f'{e:.0f} mm' if k < n - 1 or i == 0 else f'{e:.0f} mm', 46, col, True, 'r')
            c.text(
                x0 + 30,
                H - 34,
                'the box is moved' if 26 <= k < 40 else ('missed' if i == 0 and k >= 50 else 'there' if i == 1 and k >= 50 else ''),
                32,
                INK if 26 <= k < 40 else col,
                True,
            )
        fr.append(c.arr())
    print('final errors mm', 1000 * np.linalg.norm(tgt(n) - La[-1]), 1000 * np.linalg.norm(tgt(n) - Lb[-1]))
    out(fr, 'B2_part2_slide22_topic7_look.gif', 12)

# FIGURE B2_part2_slide23_topic7_ibvs.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_2d_and_recording.py ibvs
if do('ibvs'):
    W, H = 1240, 620
    S, TT, RR, sg = P['ibvs']
    cam = Cam([0.02, 0.05, 0.47], 2.45, 215, -20, 27, 640, H)
    fr = []
    cl = [O_, A_, T_, V_]
    PT = np.array([[-0.1, -0.1, 0], [0.1, -0.1, 0], [0.1, 0.1, 0], [-0.1, 0.1, 0]])
    ks = [int(x) for x in np.r_[np.arange(0, 60, 3), np.arange(60, 220, 7), [299]]]
    for k in ks:
        c = Cv(W, H)
        panel(c, 0, 640, H, 'The camera on the hand', 'four points on a plate')
        panel(c, 652, 588, H, 'What it sees', 'crosses: where the points should be')
        f = lambda p: cam(p)
        poly(c, [f(p) for p in ((-0.16, -0.16, 0), (0.16, -0.16, 0), (0.16, 0.16, 0), (-0.16, 0.16, 0))], (0.80, 0.84, 0.87))
        [c.circ(*f(p), 9, fill=cl[i]) for i, p in enumerate(PT)]
        R, t = RR[k], TT[k]
        hw, hh, z = 0.62, 0.62, 0.13
        q = [t + R @ (np.array([a * hw, b * hh, 1.0]) * z) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        [c.line([f(t), f(p)], cl[i], 2, 0.55, [3, 7]) for i, p in enumerate(PT)]
        L = [f(x) for x in TT[: k + 1 : 2]]
        c.line(L, INK, 4, 0.6) if len(L) > 1 else None
        c.line([f(x) for x in q], INK, 4, 1, None, True, (0.86, 0.90, 0.93))
        [c.line([f(t), f(x)], INK, 4) for x in q]
        c.circ(*f(t), 12, fill=INK)
        I = (946, 356)
        sc = 232
        c.rrect(I[0] - 240, I[1] - 236, 480, 472, 6, fill=WHITE, stroke=(0.75, 0.79, 0.83), lw=2)
        G = lambda s: (I[0] + s[0] * sc, I[1] + s[1] * sc)
        for i in range(4):
            a = G(sg[i])
            c.line([(a[0] - 14, a[1]), (a[0] + 14, a[1])], cl[i], 4)
            c.line([(a[0], a[1] - 14), (a[0], a[1] + 14)], cl[i], 4)
            L = [G(x) for x in S[: k + 1, i]]
            c.line(L, cl[i], 3, 0.6) if len(L) > 1 else None
            c.circ(*G(S[k, i]), 12, fill=cl[i], stroke=WHITE, w=3)
        e = np.linalg.norm(S[k] - sg, axis=1).mean()
        fr.append(c.arr())
    print(len(fr))
    out(fr, 'B2_part2_slide23_topic7_ibvs.gif', 12)

# FIGURE B2_part2_slide35_topic8_roll.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_2d_and_recording.py roll
if do('roll'):
    W, H = 1240, 620
    fr = []
    r = 10.0
    sc = 8.0
    cyc = 66
    tot = 0

    def st(k):  # one stroke 0..39 roll, 40..52 third finger holds, reset, 53..65
        if k < 40:
            s = -20 + 40 * ease(k / 39)
            return s, s, 0.0
        u = ease((k - 42) / 18)
        return 20 - 40 * u, None, 1.0

    for k in range(2 * cyc):
        j, kk = k // cyc, k % cyc
        s, rl, th = st(kk)
        ang = (j * 40 + ((s + 20) if rl is not None else 40)) / r
        c = Cv(W, H)
        panel(c, 0, 820, H, 'Two fingers roll a stick', 'the upper one goes right, the lower one goes left')
        cx, cy = 410, 350
        open_ = 0 if rl is not None else 16 * math.sin(pi * min(1, max(0, (kk - 40) / 25)))
        for sg, col in ((-1, O_), (1, T_)):
            yy = cy + sg * (r * sc + open_) + (0 if sg > 0 else -46)
            x = cx - sg * s * sc / 1.0
            c.rrect(x - 26 * sc, yy, 52 * sc, 46, 20, fill=col)
            [c.line([(x + q * sc, yy + (6 if sg > 0 else 28)), (x + q * sc, yy + (18 if sg > 0 else 40))], WHITE, 3, 0.7) for q in range(-20, 21, 8)]
        c.circ(cx, cy, r * sc, fill=(0.80, 0.84, 0.88), stroke=INK, w=4)
        a = ang
        c.line([(cx, cy), (cx + r * sc * 0.9 * math.sin(a), cy - r * sc * 0.9 * math.cos(a))], V_, 7)
        c.circ(cx, cy, 8, fill=INK)
        if rl is None:
            c.rrect(cx - 26, cy - 26, 52, 52, 26, fill=V_, a=0.9)
        c.rrect(834, 1, 404, H - 2, 18, fill=LT)
        c.text(860, 60, 'the stick has turned', 30, GRY)
        c.text(860, 130, f'{math.degrees(ang):.0f}°', 64, V_, True)
        c.text(860, 250, 'finger position', 30, GRY)
        c.rrect(860, 276, 340, 22, 8, fill=(0.86, 0.89, 0.91))
        c.circ(860 + 340 * (s + 20) / 40, 287, 15, fill=O_)
        c.text(860, 392, 'rolling' if rl is not None else 'end of the finger:', 36, INK, True)
        c.text(860, 438, '' if rl is not None else 'a third finger holds', 32, V_, True)
        c.text(860, 478, '' if rl is not None else 'while two go back', 32, V_, True)
        fr.append(c.arr())
    fr = fr[::2]
    out(fr, 'B2_part2_slide35_topic8_roll.gif', 12)
    print('one stroke deg', math.degrees(40 / r))

# FIGURE B2_part2_slide38_simulation_ex2.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_2d_and_recording.py ex2
if do('ex2'):
    fs = sorted(glob.glob((ROOT + '/B2/rec2/*.jpg')))
    fr = []
    for p in fs:
        a = cv2.imread(p)[..., ::-1].copy()
        m = a[4:228, 4:884].copy()
        m[140:172, 2:122] = (241, 244, 246)
        m = cv2.resize(m, (1240, 316), interpolation=cv2.INTER_AREA)
        c = from_arr(m)
        c.text(10, 211, 'tool', 26, V_)
        c.text(10, 239, 'drawing', 26, GRY)
        m = c.arr()
        q = a[395:781, 150:1450].copy()
        q = cv2.resize(q, (1240, 368), interpolation=cv2.INTER_AREA)
        o = np.full((316 + 10 + 368, 1240, 3), 255, np.uint8)
        o[:316] = m
        o[326:] = q
        fr.append(o)
    write_gif([np.ascontiguousarray(x) for x in fr], GIF + 'B2_part2_slide38_simulation_ex2.gif', 12, 128, hold_last=14)

# FIGURE B2_part2_slide24_topic7_flow.png
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_2d_and_recording.py flow
if do('flow'):
    W, H = 1240, 360
    c = Cv(W, H)
    N = [
        ('Forward', 'points fly outwards', lambda x, y: (x, y)),
        ('To the left', 'points move right', lambda x, y: (1, 0)),
        ('Turn like a wheel', 'points go in a circle', lambda x, y: (-y, x)),
        ('Tilt up', 'points move down', lambda x, y: (0.35 * x * y, 0.75 + 0.35 * y * y)),
    ]
    cl = [O_, T_, V_, A_]
    for i, (t, s1, f) in enumerate(N):
        x0 = i * 313
        panel(c, x0, 301, H, t, s1, INK, 0, 33)
        o = (x0 + 150, 226)
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                u, v = f(a, b)
                p = (o[0] + a * 78, o[1] + b * 66)
                n = math.hypot(u, v)
                if n > 0.05:
                    c.arrow(p[0] - u * 16, p[1] - v * 16, p[0] + u * 24, p[1] + v * 24, cl[i], 5, 15)
                else:
                    c.circ(*p, 6, fill=cl[i])
    a = c.arr()
    cv2.imwrite(AS + 'B2_part2_slide24_topic7_flow.png', a[..., ::-1])
    cv2.imwrite('/tmp/robotics/B2/f.jpg', a[..., ::-1])
