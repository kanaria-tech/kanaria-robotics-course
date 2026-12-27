import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from C1_shared_drawing_helpers import *
import glob

do = do_(sys.argv[1:])


def ax(c, o, th, L, sc=1, w=6):
    c.arrow(o[0], o[1], o[0] + L * c_(th), o[1] - L * s_(th), (0.85, 0.23, 0.17), w, 15)
    c.arrow(o[0], o[1], o[0] - L * s_(th), o[1] - L * c_(th), (0.18, 0.62, 0.36), w, 15)


# tf: one point, three frames

# FIGURE C1_part1_slide23_topic2_tf.gif
#        C1, part 1, slide 23 "One box, three answers" | topic C1.2 Frames, robot description, RViz | book: Figure 14.4 (page 213)
#        only this one: python3 C1/C1_part1_animations_tf_rviz_bags_qos.py tf
if do('tf'):
    W, H = 1240, 640
    N = 130
    fr = []
    sc = 142.0
    O = (90, 560)
    X = lambda x, y: (O[0] + x * sc, O[1] - y * sc)
    box = (4.9, 2.55)
    path = lambda u: (1.1 + 2.2 * u, 0.75 + 0.75 * s_(pi * u * 0.9), 0.15 + 0.9 * s_(pi * u))
    for k in range(N):
        u = 0.5 - 0.5 * c_(2 * pi * k / N)
        x, y, th = path(u)
        lx, ly = x + 0.32 * c_(th), y + 0.32 * s_(th)
        r = math.hypot(box[0] - lx, box[1] - ly)
        a = math.atan2(box[1] - ly, box[0] - lx) - th
        c = Cv(W, H)
        c.rrect(1, 1, 818, H - 2, 18, fill=LT)
        ax(c, X(0, 0), 0, 86)
        c.text(O[0] - 52, O[1] + 40, 'map', 31, INK, True)
        p = X(x, y)
        c.line([X(0, 0), p], THINK, 4, 0.8, [8, 12])
        c.bot(*p, -th, 34)
        ax(c, p, th, 64)
        q = X(lx, ly)
        c.line([q, X(*box)], ACT, 4)
        c.circ(*q, 10, fill=SENSE)
        b = X(*box)
        c.rrect(b[0] - 24, b[1] - 24, 48, 48, 6, fill=AMB)
        c.text(b[0], b[1] - 40, 'box', 31, INK, True, 'c')
        c.rrect(840, 1, 398, H - 2, 18, fill=LT)
        f = lambda v: mi(f'{v:.2f}')
        L = [
            ('in laser_link', r * c_(a), r * s_(a), ACT, 'what the laser measures'),
            ('in base_link', 0.32 + r * c_(a), r * s_(a), SENSE, '+ mounting of the laser'),
            ('in map', *box, THINK, '+ place of the robot'),
        ]
        for i, (t, vx, vy, col, s) in enumerate(L):
            y0 = 30 + i * 205
            c.text(866, y0 + 34, t, 34, col, True)
            c.text(866, y0 + 72, s, 28, GRY)
            c.text(866, y0 + 128, f'x {f(vx)}   y {f(vy)}', 42, INK, True)
        c.text(24, 46, 'The robot moves, the box does not', 34, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part1_slide23_topic2_tf.gif', 16, 64, dither='none')
# odom drifts, map jumps

# FIGURE C1_part1_slide25_topic2_odom.gif
#        C1, part 1, slide 25 "Why does a robot have two positions?" | topic C1.2 Frames, robot description, RViz | book: Figure 14.6 (page 214)
#        only this one: python3 C1/C1_part1_animations_tf_rviz_bags_qos.py odom
if do('odom'):
    W, H = 1240, 640
    N = 160
    fr = []
    r = np.random.default_rng(4)
    T = np.linspace(0, 1, N)
    tr = np.stack([0.5 + 7 * T, 1.7 + 0.55 * np.sin(2 * pi * T * 1.1)], 1)
    d = np.diff(tr, axis=0, prepend=tr[:1])
    ang = 0.24 * T
    od = tr[0] + np.cumsum(np.stack([d[:, 0] * np.cos(ang) - d[:, 1] * np.sin(ang), d[:, 0] * np.sin(ang) + d[:, 1] * np.cos(ang)], 1) * 1.01, 0)
    corr = [0, 27, 54, 80, 107, 134]
    mp = []
    for i in range(N):
        j = max(q for q in corr if q <= i)
        mp.append(tr[j] + od[i] - od[j] + (r.normal(size=2) * 0.0))
    mp = np.array(mp)
    eo = np.hypot(*(od - tr).T) * 100
    em = np.hypot(*(mp - tr).T) * 100
    print('odom error cm end', eo[-1].round(), 'map max', em.max().round())
    for k in range(4, N):
        c = Cv(W, H)
        panel(c, 0, 1240, 400, 'Where does the robot believe to be?')
        Xo = lambda p: (40 + p[0] * 150, 392 - p[1] * 105)
        c.line([Xo(p) for p in tr], LINE, 22)
        c.line([Xo(p) for p in od[: k + 1]], SENSE, 6)
        i0 = 0
        for a, b in zip(corr, corr[1:] + [N]):
            if a <= k:
                c.line([Xo(p) for p in mp[a : min(k + 1, b)]] if min(k + 1, b) - a > 1 else [Xo(mp[a]), Xo(mp[a])], ACT, 7)
            if 0 < a <= k:
                c.circ(*Xo(tr[a]), 16, stroke=ACT, w=5)
        c.text(700, 50, 'grey: the truth', 30, GRY, True)
        c.text(910, 50, 'odom', 30, SENSE, True)
        c.text(1010, 50, 'map, with corrections', 30, ACT, True) if 0 else c.text(1010, 50, 'map', 30, ACT, True)
        c.rrect(1, 421, 1238, 218, 18, fill=LT)
        c.text(24, 460, 'error (cm)', 30, INK, True)
        P = lambda i, e: (262 + i * 5.9, 610 - e * 1.35)
        c.line([P(0, 0), P(N, 0)], LINE, 4)
        c.line([P(i, eo[i]) for i in range(k + 1)], SENSE, 6)
        for a, b in zip(corr, corr[1:] + [N]):
            if a + 1 <= k:
                c.line([P(i, em[i]) for i in range(a, min(k + 1, b))], ACT, 6)
        c.text(24, 540, 'odom: smooth,', 28, SENSE, True)
        c.text(24, 572, 'but it drifts', 28, SENSE, True)
        c.text(24, 610, 'map: corrected', 28, ACT, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part1_slide25_topic2_odom.gif', 16, 64, dither='none', hold_last=30)
# scans of a turning robot, transformed with the right time or with the latest pose

# FIGURE C1_part1_slide26_topic2_smear.gif
#        C1, part 1, slide 26 "Ask for the moment, not only for the place" | topic C1.2 Frames, robot description, RViz | book: Figure 14.7 (page 215)
#        only this one: python3 C1/C1_part1_animations_tf_rviz_bags_qos.py smear
if do('smear'):
    sys.path.insert(0, (ROOT + '/C1/C1_ros2_programs'))
    import re

    SEG = [
        ((-2, -1.5), (3, -1.5)),
        ((3, -1.5), (3, 1.6)),
        ((3, 1.6), (-2, 1.6)),
        ((-2, 1.6), (-2, -1.5)),
        ((1.6, 0.3), (2.1, 0.3)),
        ((1.6, 0.3), (1.6, 0.8)),
        ((1.6, 0.8), (2.1, 0.8)),
        ((2.1, 0.8), (2.1, 0.3)),
        ((-0.9, -1.5), (-0.9, -0.9)),
        ((-0.9, -0.9), (-0.4, -0.9)),
        ((-0.4, -0.9), (-0.4, -1.5)),
    ]

    def ray(x, y, a):
        c, q = c_(a), s_(a)
        best = 9
        for (x1, y1), (x2, y2) in SEG:
            dx, dy = x2 - x1, y2 - y1
            de = c * dy - q * dx
            if abs(de) < 1e-9:
                continue
            t = ((x1 - x) * dy - (y1 - y) * dx) / de
            u = ((x1 - x) * q - (y1 - y) * c) / de
            if t > 0 and 0 <= u <= 1:
                best = min(best, t)
        return best

    W, H = 1240, 600
    N = 96
    fr = []
    w = math.radians(90)
    late = 0.1
    A = [[], []]
    err = []
    r = np.random.default_rng(1)
    for k in range(N):
        t = k / 12
        th = w * min(t, 5.0) if t < 5 else w * 5
        mov = t < 5
        if k % 1 == 0 and t < 5.0:
            for i in range(0, 360, 3):
                a = math.radians(i)
                q = ray(0, 0, th + a) + r.normal() * 0.008
                A[0].append((q * c_(th + a), q * s_(th + a)))
                A[1].append((q * c_(th + a + w * late), q * s_(th + a + w * late)))
        c = Cv(W, H)
        for s, (t1, t2, col) in enumerate(
            (('Pose at the time of the scan', 'lookup_transform(…, scan.header.stamp)', GRN), ('Latest pose, 0.1 s newer', 'lookup_transform(…, Time())', ACT))
        ):
            x0 = s * 630
            panel(c, x0, 610, H, t1, t2, INK)
            P = lambda p: (x0 + 250 + p[0] * 112, 350 - p[1] * 112)
            for a, b in SEG:
                c.line([P(a), P(b)], LINE, 9)
            for p in A[s]:
                c.circ(*P(p), 2.6, fill=col)
            c.bot(*P((0, 0)), -(th + (w * late if s and mov else 0)), 24)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part1_slide26_topic2_smear.gif', 12, 48, dither='none', hold_last=26)
    print('shift at 3 m cm', 300 * math.sin(w * late))

# FIGURE C1_part1_slide29_topic2_rviz.gif
#        C1, part 1, slide 29 "RViz: look through the eyes of the robot" | topic C1.2 Frames, robot description, RViz | book: Figure 14.8 (page 216)
# FIGURE C1_notonslide_rviz_full.png
#        not on a slide
#        only this one: python3 C1/C1_part1_animations_tf_rviz_bags_qos.py rviz
if do('rviz'):
    fr = []
    for f in sorted(glob.glob(ROOT + '/C1/rviz/*.png'))[6:]:
        a = cv2.imread(f)[58:874, 364:1484, ::-1]
        fr.append(cv2.resize(a, (960, 700), interpolation=cv2.INTER_AREA))
    fr = fr[:96:1]
    write_gif([np.ascontiguousarray(x) for x in fr], GIF + 'C1_part1_slide29_topic2_rviz.gif', 10, 96, hold_last=10, dither='none')
    cv2.imwrite(AS + 'C1_notonslide_rviz_full.png', cv2.imread(ROOT + '/C1/rviz/070.png'))
# bag: record once, replay often

# FIGURE C1_part1_slide32_topic3_bag.gif
#        C1, part 1, slide 32 "A bag is the black box of a robot" | topic C1.3 Recording, quality of service, debugging | book: Figure 14.9 (page 217)
#        only this one: python3 C1/C1_part1_animations_tf_rviz_bags_qos.py bag
if do('bag'):
    W, H = 1240, 640
    N = 150
    fr = []
    D = 21.6
    tk = [('/scan', 10, ACT), ('/odom', 50, SENSE), ('/tf', 50, THINK), ('/cmd_vel', 10, (0.72, 0.47, 0.05))]
    for k in range(N):
        t = k / N
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        rec = t < 0.42
        u = t / 0.42 if rec else (t - 0.42) / 0.58
        c.circ(48, 40, 14, fill=ACT) if rec and k % 8 < 5 else None
        c.text(78, 52, 'recording' if rec else 'playing back: same data, new program', 34, ACT if rec else GRN, True)
        x0, x1 = 210, 1200
        P = lambda v: x0 + (x1 - x0) * v
        for i, (nm, hz, col) in enumerate(tk):
            y = 130 + i * 78
            c.rrect(x0 - 8, y - 24, x1 - x0 + 16, 48, 8, fill=WHITE)
            c.text(24, y + 10, nm, 30, col, True)
            n = int(hz * D / (1 if hz < 20 else 3))
            end = u if rec else 1
            for j in range(n):
                v = (j + 0.5) / n
                if v <= end:
                    c.line([(P(v), y - 15), (P(v), y + 15)], col, 2.4, 0.85 if rec or v <= u else 0.35)
        X = P(u)
        c.line([(X, 96), (X, 396)], INK, 5)
        c.text(x0 - 8, 446, '0 s', 28, GRY)
        c.text(x1 + 8, 446, '21.6 s', 28, GRY, False, 'r')
        if rec:
            c.text(24, 530, '2,253 messages, 1.2 MB, one file', 36, INK, True)
            c.text(24, 580, 'the robot drives once', 30, GRY)
        else:
            for i, (lim, ts, col) in enumerate(((1.5, 15.3, ACT), (1.0, 17.0, SENSE))):
                y = 520 + i * 62
                on = u * D >= ts * 21.6 / 21.6
                c.text(24, y + 10, f'stop at {lim} m:', 32, INK, True)
                c.text(270, y + 10, f'would stop after {ts} s' if on else 'drives on …', 32, col if on else GRY, True)
                if on:
                    XX = P(ts / D)
                    c.circ(XX, 96 + 0, 10, fill=col)
                    c.line([(XX, 96), (XX, 396)], col, 4)
            c.text(1200, 592, 'no robot needed', 32, GRN, True, 'r')
        fr.append(c.arr())
    write_gif([fr[-1]] * 22 + fr, GIF + 'C1_part1_slide32_topic3_bag.gif', 16, 64, dither='none')
# quality of service: a radio that loses every third message

# FIGURE C1_part1_slide35_topic3_qos.gif
#        C1, part 1, slide 35 "Lost or late? You have to choose" | topic C1.3 Recording, quality of service, debugging | book: Figure 14.11 (page 218)
#        only this one: python3 C1/C1_part1_animations_tf_rviz_bags_qos.py qos
if do('qos'):
    W, H = 1240, 640
    N = 196
    fr = []
    r = np.random.default_rng(5)
    n = 12
    dt = 12
    lost = [1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1]
    fl = 14
    # best effort: sent at i*dt, arrives +fl unless lost;  reliable: one after the other, resend after 16
    BE = [(i * dt, i * dt + fl, lost[i]) for i in range(n)]
    RE = []
    free = 0
    for i in range(n):
        s = max(free, i * dt)
        tries = []
        l = lost[i]
        if l:
            tries.append((s, s + fl, 1))
            s += 20
        tries.append((s, s + fl, 0))
        free = s + fl * 0.45
        RE.append((tries, s + fl))
    for k in range(N):
        c = Cv(W, H)
        for q, (t1, t2, col) in enumerate(
            (('Best effort', 'what is lost is lost, the next one is already coming', ACT), ('Reliable', 'what is lost is sent again, the others wait', SENSE))
        ):
            y0 = q * 325
            c.rrect(1, y0 + 1, 1238, 312, 18, fill=LT)
            c.text(24, y0 + 44, t1, 34, col, True)
            c.text(24, y0 + 80, t2, 29, GRY)
            xa, xb = 130, 690
            y = y0 + 165
            nd(c, 24, y - 46, 120, 92, 'robot', INK, None, 28)
            nd(c, xb + 8, y - 46, 130, 92, 'laptop', INK, None, 28)
            c.line([(xa + 20, y), (xb, y)], LINE, 8)
            got = []
            if q == 0:
                for i, (a, b, l) in enumerate(BE):
                    if a <= k < b:
                        z = (k - a) / (b - a)
                    else:
                        z = None
                    if z is not None and not (l and z > 0.55):
                        msg(c, lerp((xa + 30, y), (xb, y), z), 20, col, str(i + 1))
                    if l and z is not None and z > 0.55 and z < 0.95:
                        p = lerp((xa + 30, y), (xb, y), 0.55)
                        c.text(p[0], p[1] + 66, 'lost', 28, GRY, True, 'c')
                        c.line([(p[0] - 16, p[1] - 16), (p[0] + 16, p[1] + 16)], GRY, 6)
                        c.line([(p[0] - 16, p[1] + 16), (p[0] + 16, p[1] - 16)], GRY, 6)
                    if k >= b and not l:
                        got.append(i + 1)
                age = None
            else:
                for i, (tr, arr) in enumerate(RE):
                    for a, b, l in tr:
                        if a <= k < b:
                            z = (k - a) / (b - a)
                            if not (l and z > 0.55):
                                msg(c, lerp((xa + 30, y), (xb, y), z), 20, col, str(i + 1))
                            elif z < 0.95:
                                p = lerp((xa + 30, y), (xb, y), 0.55)
                                c.text(p[0], p[1] + 66, 'lost', 28, GRY, True, 'c')
                                c.line([(p[0] - 16, p[1] - 16), (p[0] + 16, p[1] + 16)], GRY, 6)
                                c.line([(p[0] - 16, p[1] + 16), (p[0] + 16, p[1] - 16)], GRY, 6)
                    if k >= arr:
                        got.append(i + 1)
            made = min(n, k // dt + 1)
            wait = max(0, made - (got[-1] if got else 0) - 1)
            c.text(870, y0 + 120, 'newest: ' + (str(got[-1]) if got else '–'), 36, INK, True)
            c.text(870, y0 + 162, f'made: {made}', 30, GRY)
            for i in range(n):
                X = 860 + i * 30
                g_ = i + 1 in got
                c.rrect(X, y0 + 196, 25, 34, 5, fill=col if g_ else (0.86, 0.89, 0.92))
            c.text(870, y0 + 276, f'{len(got)} of {n} arrive' if (q == 0 and k >= 11 * 12 + 14) or (q and len(got) == n) else '', 30, col, True)
            c.text(24, y0 + 290, 'fresh, with holes' if q == 0 else 'complete, but late', 32, INK, True)
            fr_ = c
        fr.append(c.arr())
    write_gif([fr[-1]] * 36 + fr, GIF + 'C1_part1_slide35_topic3_qos.gif', 20, 64, dither='none')
