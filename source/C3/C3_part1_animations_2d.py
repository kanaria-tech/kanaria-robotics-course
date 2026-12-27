"""Flat figures of deck 1. python3 C3/C3_part1_animations_2d.py name ...  (floor ransac o3 pat ttc flip)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json

do = do_(sys.argv[1:])
PF = ROOT + '/C3/C3_part1_animations_2d.json'
try:
    J = json.load(open(PF))
except Exception:
    J = {}
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
V_ = (0.60, 0.55, 0.92)
GR = (0.55, 0.63, 0.70)


def camera(c, x, y, s=1, col=INK):
    c.rrect(x - 62 * s, y - 30 * s, 54 * s, 60 * s, 10 * s, fill=col)
    poly(c, [(x - 10 * s, y - 12 * s), (x + 12 * s, y - 24 * s), (x + 12 * s, y + 24 * s), (x - 10 * s, y + 12 * s)], col)


def chair2(c, x, y, h, col=SENSE, w=None):
    """side view of a chair, y = floor, h = full height"""
    s = h / 100.0
    k = max(2.5, 4.6 * s)
    c.line([(x - 20 * s, y), (x - 20 * s, y - 100 * s)], col, k)
    c.line([(x + 22 * s, y), (x + 22 * s, y - 48 * s)], col, k)
    c.line([(x - 20 * s, y - 48 * s), (x + 24 * s, y - 48 * s)], col, k * 1.5)
    c.line([(x - 20 * s, y - 66 * s), (x - 20 * s, y - 100 * s)], col, k * 1.8)


# FIGURE C3_part1_slide08_topic1_floor.gif
#        C3, part 1: "The floor is a ruler"; "Far away the ruler gets coarse" | C3.1 Camera model, stereo and depth | book: topic1_floor.png
#        only this one: python3 C3/C3_part1_animations_2d.py floor
if do('floor'):
    W, H = 1240, 640
    N = 100
    fr = []
    hc = 0.62
    F = 554.3
    cy = 240
    sc = 205
    ox, fy = 110, 560
    oy = fy - hc * sc * 1.75  # the drawing exaggerates the height
    ky = 1.75
    k0 = math.acos(1 - 2 * (hc * F / 120 - 1.55) / 3.1)  # the first picture shows the example of the slide: row 360, 2.86 m
    for k in range(N):
        u = 0.5 - 0.5 * c_(2 * pi * k / N + k0)
        d = 1.55 + 3.1 * u
        v = cy + F * hc / d
        X_ = ox + sc * d
        c = Cv(W, H, PBf)
        c.line([(0, fy), (W, fy)], GRY, 5)
        [c.line([(ox + sc * m, fy), (ox + sc * m, fy + 14)], GRY, 4) for m in range(0, 6)]
        [c.text(ox + sc * m, fy + 48, f'{m} m', 28, GRY, al='c') for m in range(0, 6)]
        camera(c, ox, oy, 0.8)
        c.line([(ox, oy + 26), (ox, fy)], THINK, 4, 1, [10, 9])
        c.text(ox - 52, (oy + fy) / 2 + 30, 'h', 34, THINK, True, 'c')
        c.line([(ox, oy), (W - 560, oy)], GRY, 3, 0.8, [10, 9])
        c.line([(ox, oy), (X_, fy)], ACT, 5)
        c.circ(X_, fy, 13, fill=ACT)
        c.line([(ox, fy - 0), (X_, fy)], SENSE, 9)
        # picture inset
        x0, y0, w, h = W - 410, 30, 380, 285
        c.rrect(x0, y0, w, h, 12, fill=WHITE, stroke=INK, lw=4)
        hz = y0 + h / 2
        poly(c, [(x0 + 3, hz), (x0 + w - 3, hz), (x0 + w - 3, y0 + h - 4), (x0 + 3, y0 + h - 4)], (0.90, 0.88, 0.84))
        c.line([(x0, hz), (x0 + w, hz)], GRY, 3, 1, [8, 8])
        y = y0 + v / 480 * h
        c.line([(x0 + w * 0.62, hz), (x0 + w * 0.62, y)], SENSE, 8)
        c.circ(x0 + w * 0.62, y, 12, fill=ACT)
        c.text(x0 + 16, y0 + 38, 'picture', 28, GRY)
        c.text(x0 + 16, hz - 10, 'horizon', 28, GRY)
        c.text(x0 + w * 0.62 - 20, (hz + y) / 2 + 14, f'{v-cy:.0f} px', 32, SENSE, True, 'r')
        c.text(x0, y0 + h + 48, f'row {v:.0f}', 34, INK, True)
        c.text(x0 + w, y0 + h + 48, f'{d:.2f} m', 38, ACT, True, 'r')
        fr.append(c.arr())
    J['floor'] = dict(h=hc, F=F, ex=[(v, round(hc * F / (v - cy), 3), round(hc * F / (v - cy - 1) - hc * F / (v - cy), 4)) for v in (310, 360, 440)])
    print(J['floor'])
    write_gif(fr, GIF + 'C3_part1_slide08_topic1_floor.gif', 18, 96, dither='none', hold_first=0)

# FIGURE C3_part1_slide24_topic7_ransac.gif
#        C3, part 1: "Let the points vote"; "Why fitting all points fails" | C3.7 Features, optical flow, visual odometry | book: topic7_ransac.png
#        only this one: python3 C3/C3_part1_animations_2d.py ransac
if do('ransac'):
    W, H = 1240, 700
    r = np.random.default_rng(5)
    n1, n2 = 26, 30
    x = r.uniform(90, 1150, n1)
    t = lambda x: 560 - 0.36 * x
    p1 = np.column_stack([x, t(x) + r.normal(size=n1) * 7])
    p2 = np.column_stack([r.uniform(90, 1150, n2), r.uniform(130, 610, n2)])
    P = np.vstack([p1, p2])
    n = len(P)
    fr = []
    best = (-1, None)
    tol = 17
    tries = []
    A_ = np.column_stack([P[:, 0], np.ones(n)])
    ls = np.linalg.lstsq(A_, P[:, 1], rcond=None)[0]
    rr = np.random.default_rng(11)
    for q in range(12):
        i, j = rr.choice(n, 2, replace=False)
        tries.append((i, j))
    inl = []

    def ln(p, q):
        d = q - p
        d = d / np.hypot(*d)
        return p, d

    cnts = []
    for ti, (i, j) in enumerate(tries):
        p, d = ln(P[i], P[j])
        e = np.abs((P[:, 0] - p[0]) * d[1] - (P[:, 1] - p[1]) * d[0])
        m = e < tol
        cnt = int(m.sum())
        cnts.append(cnt)
        if cnt > best[0]:
            best = (cnt, (p, d, m))
        for stage in range(7):
            c = Cv(W, H, PBf)
            c.text(30, 52, f'try {ti+1}', 36, INK, True)
            c.text(W - 30, 52, f'best so far: {best[0]} votes', 36, GREEN, True, 'r')
            bp, bd, _ = best[1]
            c.line([tuple(bp - bd * 2000), tuple(bp + bd * 2000)], GREEN, 5, 0.55)
            if stage >= 1:
                c.line([tuple(p - d * 2000), tuple(p + d * 2000)], ACT, 2 * tol, 0.16)
                c.line([tuple(p - d * 2000), tuple(p + d * 2000)], ACT, 5)
            for a, (X_, Y_) in enumerate(P):
                c.circ(X_, Y_, 11, fill=(ACT if (stage >= 3 and m[a]) else (0.62, 0.68, 0.73)))
            for a in (i, j):
                c.circ(*P[a], 19, stroke=ACT, w=6)
            if stage >= 3:
                c.rrect(420, 14, 250, 54, 12, fill=WHITE)
                c.text(545, 52, f'{cnt} votes', 36, ACT, True, 'c')
            fr.append(c.arr())
    bp, bd, m = best[1]
    B = np.linalg.lstsq(A_[m], P[m][:, 1], rcond=None)[0]
    c = Cv(W, H, PBf)
    c.line([(0, ls[1]), (W, ls[0] * W + ls[1])], THINK, 5, 1, [16, 12])
    c.line([(0, B[1]), (W, B[0] * W + B[1])], GREEN, 8)
    [c.circ(X_, Y_, 11, fill=GREEN if m[a] else (0.70, 0.75, 0.79)) for a, (X_, Y_) in enumerate(P)]
    c.text(30, 52, 'after 12 tries', 36, INK, True)
    c.text(W - 30, 52, f'{best[0]} of {n} points agree', 36, GREEN, True, 'r')
    yy = ls[0] * 760 + ls[1]
    c.rrect(690, H - 68, 520, 50, 10, fill=WHITE)
    c.text(950, H - 32, 'dashed: line through all points', 32, THINK, True, 'c')
    fr.append(c.arr())
    ang = lambda s: math.degrees(math.atan(s))
    J['ransac'] = dict(n=n, true=n1, best=best[0], cnts=cnts, slope_err_ransac=ang(B[0]) - ang(-0.36), slope_err_ls=ang(ls[0]) - ang(-0.36))
    print(J['ransac'])
    write_gif(fr, GIF + 'C3_part1_slide24_topic7_ransac.gif', 10, 96, dither='none', hold_last=22)

# FIGURE C3_part1_slide21_topic7_opener.gif
#        C3, part 1: "What moved, and how far?" | C3.7 Features, optical flow, visual odometry
#        only this one: python3 C3/C3_part1_animations_2d.py o3
if do('o3'):
    S = 760
    N = 64
    r = np.random.default_rng(3)
    M = 190
    pts = np.column_stack([r.uniform(-1.6, 1.6, M), r.uniform(-1.6, 1.6, M), r.uniform(0, 3, M)])
    fr = []
    cols = [T_, T_, T_, V_, O_]
    for k in range(N):
        c = Cv(S, S, DK)
        for i, (x, y, z0) in enumerate(pts):
            z = (z0 - 3 * k / N) % 3 + 0.35
            z2 = z + 0.16
            p = (S / 2 + x / z * 250, S / 2 + y / z * 250)
            q = (S / 2 + x / z2 * 250, S / 2 + y / z2 * 250)
            if not (-60 < p[0] < S + 60 and -60 < p[1] < S + 60):
                continue
            a = min(1, (3.35 - z) / 0.9)
            e = min(1, min(p[0], p[1], S - p[0], S - p[1]) / 70.0)
            e = max(0, e)
            cl = cols[i % 5]
            c.line([q, p], cl, min(9, 3.0 / z + 1.5), 0.75 * a * e)
            c.circ(*p, min(9, 3.4 / z + 1.2), fill=cl, a=a * e)
        c.circ(S / 2, S / 2, 15, stroke=(0.95, 0.96, 0.97), w=4, a=0.9)
        c.line([(S / 2 - 28, S / 2), (S / 2 + 28, S / 2)], (0.95, 0.96, 0.97), 3, 0.9)
        c.line([(S / 2, S / 2 - 28), (S / 2, S / 2 + 28)], (0.95, 0.96, 0.97), 3, 0.9)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C3_part1_slide21_topic7_opener.gif', 16, 96, dither='none')

# FIGURE C3_part1_slide27_topic7_pat.png
#        C3, part 1: "The pattern tells the robot how it moves"; "The motion field of a moving camera" | C3.7 Features, optical flow, visual odometry, Go deeper | book: topic7_patterns.png
#        only this one: python3 C3/C3_part1_animations_2d.py pat
if do('pat'):
    W, H, G_ = 400, 300, 20
    c = Cv(3 * W + 2 * G_, H, WHITE)
    for i, (vx, vz, wz) in enumerate([(0, 1, 0), (0, 0, 0.32), (0.8, 0, 0)]):  # forward, turn left, slide right
        x0 = i * (W + G_)
        c.rrect(x0 + 1, 1, W - 2, H - 2, 16, fill=LT)
        hz = H * 0.42
        c.line([(x0, hz), (x0 + W, hz)], (0.80, 0.84, 0.87), 4)
        c.c.save()
        c.c.rectangle(x0 + 4, 4, W - 8, H - 8)
        c.c.clip()
        for u in np.linspace(-0.82, 0.82, 8):
            for v in np.linspace(-0.34, 0.52, 5):
                z = 2.6 if v <= 0.02 else min(2.6, 0.55 / v)  # wall far away, floor
                X_, Y_ = u * W / 2 * 1.0, v * H
                F_ = W / 2
                du = (-F_ * vx + X_ * vz) / z * 0.62 + (F_ + X_ * X_ / F_) * wz * 0.42
                dv = (Y_ * vz) / z * 0.62 + X_ * Y_ / F_ * wz * 0.42
                p = (x0 + W / 2 + X_, hz + Y_)
                L = math.hypot(du, dv)
                if not (8 < p[1] < H - 10):
                    continue
                (c.arrow(p[0], p[1], p[0] + du, p[1] + dv, ACT, 4, 13) if L > 9 else c.circ(*p, 4, fill=ACT))
        c.c.restore()
        if i == 0:
            c.circ(x0 + W / 2, hz, 13, stroke=INK, w=4)
    wr = lambda n, a: cv2.imwrite(AS + n, a[..., ::-1])
    wr('C3_part1_slide27_topic7_pat.png', c.arr())

# FIGURE C3_part1_slide28_topic7_ttc.gif
#        C3, part 1: "Time left before the crash"; "Time to contact: where the metres go" | C3.7 Features, optical flow, visual odometry, Go deeper
#        only this one: python3 C3/C3_part1_animations_2d.py ttc
if do('ttc'):
    W, H = 1240, 560
    N = 90
    fr = []
    Wb = 0.60
    F = 554.0
    v = 0.5
    Z0 = 3.2
    dt = (Z0 - 0.55) / v / N
    ws = []
    rng = np.random.default_rng(2)
    for k in range(N):
        t = k * dt
        Z = Z0 - v * t
        w = F * Wb / Z
        ws.append(w + rng.normal() * 0.35)
    taus = [None] * N
    m = 12
    for k in range(m, N):
        p = np.polyfit(np.arange(k - m, k + 1) * dt, ws[k - m : k + 1], 1)
        wk = np.polyval(p, k * dt - m * dt / 2)
        taus[k] = wk / p[0] - m * dt / 2
    tr = [(Z0 - v * k * dt) / v for k in range(N)]
    for k in range(m, N):
        c = Cv(W, H, PBf)
        x0, y0, w_, h_ = 20, 20, 600, 450
        c.rrect(x0, y0, w_, h_, 14, fill=WHITE, stroke=INK, lw=4)
        hz = y0 + 190
        poly(c, [(x0 + 4, hz + 20), (x0 + w_ - 4, hz + 20), (x0 + w_ - 4, y0 + h_ - 6), (x0 + 4, y0 + h_ - 6)], (0.90, 0.88, 0.84))
        w = ws[k] * 600 / 640 * 0.62
        k_ = c.c
        k_.save()
        k_.rectangle(x0 + 4, y0 + 4, w_ - 8, h_ - 8)
        k_.clip()
        bx, by = x0 + w_ / 2, hz + 20
        c.rrect(bx - w / 2, by - w * 0.40, w, w * 0.8, 4, fill=AMB)
        c.line([(bx - w / 2, by - w * 0.40 + w * 0.8 / 2), (bx + w / 2, by - w * 0.40 + w * 0.8 / 2)], (0.80, 0.52, 0.12), 4)
        k_.restore()
        c.arrow(bx, by + w * 0.55, bx - w / 2, by + w * 0.55, ACT, 5, 16)
        c.arrow(bx, by + w * 0.55, bx + w / 2, by + w * 0.55, ACT, 5, 16)
        c.text(x0 + w_ / 2, y0 + h_ + 56, f'width {ws[k]:.0f} pixels', 34, ACT, True, 'c')
        X_ = lambda t: 700 + t / 6 * 500
        Y_ = lambda q: 470 - q / 7 * 400
        [c.line([(700, Y_(q)), (1200, Y_(q))], (0.85, 0.88, 0.90), 2) for q in (0, 2, 4, 6)]
        [c.text(690, Y_(q) + 10, str(q), 28, GRY, al='r') for q in (0, 2, 4, 6)]
        c.line([(X_(i * dt), Y_(tr[i])) for i in range(k + 1)], GRY, 4, 1, [4, 12])
        c.line([(X_(i * dt), Y_(max(0, min(7, taus[i])))) for i in range(m, k + 1)], SENSE, 6)
        c.circ(X_(k * dt), Y_(taus[k]), 11, fill=SENSE)
        c.text(705, 48, 'time left (s)', 30, GRY)
        c.text(1200, 48, f'{taus[k]:.1f} s', 40, SENSE, True, 'r')
        c.text(1200, 470 + 44, 'time', 28, GRY, al='r')
        fr.append(c.arr())
    e = np.array([taus[i] - tr[i] for i in range(m, N)])
    J['ttc'] = dict(err=float(np.abs(e).mean()), err_last=float(np.abs(e[-20:]).mean()), w0=F * Wb / Z0, w1=F * Wb / 0.55)
    print(J['ttc'])
    j = int(N * 0.45)
    write_gif(fr, GIF + 'C3_part1_slide28_topic7_ttc.gif', 15, 96, dither='none', hold_last=16)

# FIGURE C3_part1_slide19_topic6_flip.png
#        C3, part 1: "Far away the angle flips" | C3.6 Fiducial markers | book: topic6_flip.png
#        only this one: python3 C3/C3_part1_animations_2d.py flip
if do('flip'):
    F = 554.3
    L = 0.16
    W, H = 1240, 500
    c = Cv(W, H, PBf)
    q = np.array([[-1, 1, 0], [1, 1, 0], [1, -1, 0], [-1, -1, 0]]) * L / 2
    J['flip'] = {}
    for i, z in enumerate((0.5, 4.0)):
        x0 = 20 + i * 620
        panel(c, x0, 600, H - 20, f'{str(z).rstrip("0").rstrip(".")} m away', '', INK, y=10, sz=36)
        sc = 300 / (F * L / z)
        P = []
        for a, col in ((25, ACT), (-25, SENSE)):
            R_ = ry(math.radians(a))
            p = q @ R_.T
            p[:, 2] += z
            uv = np.column_stack([p[:, 0] * F / p[:, 2], -p[:, 1] * F / p[:, 2]])
            P.append(uv)
            c.line([(x0 + 300 + u * sc, 290 + v * sc) for u, v in uv], col, 8, 0.9, close=True)
        D_ = np.linalg.norm(P[0] - P[1], axis=1).max()  # how far the corners lie apart, the largest of the four
        J['flip'][str(z)] = float(D_)
        c.text(x0 + 576, 56, f'corners differ by {D_:.2f} px' if D_ < 10 else f'corners differ by {D_:.0f} px', 34, ACT if D_ < 2 else GREEN, True, 'r')
    print(J['flip'])
    cv2.imwrite(AS + 'C3_part1_slide19_topic6_flip.png', c.arr()[..., ::-1])
json.dump(J, open(PF, 'w'))
