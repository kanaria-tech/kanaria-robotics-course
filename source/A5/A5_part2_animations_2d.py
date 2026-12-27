import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json

A_ = sys.argv
sys.argv = ['x', 'none']
from A5_part1_animations_2d import *

do = do_(A_[1:])
PWR = YL
LB = (0.86, 0.91, 0.94)
BLU = (0.35, 0.62, 0.83)


def lerp(a, b, t):
    t = min(1, max(0, t))
    return tuple(p + (q - p) * t for p, q in zip(a, b))


# FIGURE A5_part2_slide04_topic3_opener.gif
#        A5, part 2, slide 4 "How long will it run?" | topic A5.3 Energy
#        only this one: python3 A5/A5_part2_animations_2d.py o1
if do('o1'):
    S = 900
    N = 110
    fr = []
    for k in range(N):
        u = k / N
        dis = u < 0.62
        lv = 1 - 0.92 * (u / 0.62) if dis else 0.08 + 0.92 * ease((u - 0.62) / 0.38)
        c = Cv(S, S, DK)
        col = T_ if lv > 0.45 else YL if lv > 0.2 else O_
        c.rrect(150, 230, 560, 270, 34, stroke=(0.80, 0.84, 0.88), lw=10)
        c.rrect(722, 310, 34, 110, 12, fill=(0.80, 0.84, 0.88))
        for i in range(5):
            f = min(1, max(0, lv * 5 - i))
            x = 180 + i * 103
            c.rrect(x, 260, 90, 210, 14, fill=(0.18, 0.25, 0.31))
            if f > 0.03:
                h = 210 * f
                c.rrect(x, 260 + 210 - h, 90, h, min(14, h / 2), fill=col)
        g = 0.35 + 0.35 * s_(2 * pi * u * 6) if not dis or lv < 0.2 else 0
        if g > 0:
            c.rrect(150, 230, 560, 270, 34, stroke=YL if not dis else O_, lw=22, a=0.25 * g + 0.05)
        y = 720
        c.line([(90, y), (810, y)], GR, 5, 0.7)
        x = 190 + 530 * (1 - lv) / 0.92 if dis else 720 - 530 * ease((u - 0.62) / 0.38)
        c.rrect(x - 52, y - 74, 104, 46, 10, fill=T_)
        c.rrect(x - 34, y - 112, 68, 42, 8, fill=(0.80, 0.84, 0.88))
        [(c.circ(x + d, y - 20, 20, fill=(0.80, 0.84, 0.88)), c.circ(x + d, y - 20, 7, fill=YL)) for d in (-32, 32)]
        c.rrect(96, y - 120, 16, 120, 4, fill=GR)
        c.circ(104, y - 132, 11, fill=YL if not dis else GR)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part2_slide04_topic3_opener.gif', 18, 64, dither='none')

# FIGURE A5_part2_slide05_topic3_ion.gif
#        A5, part 2, slide 5 "A battery is a rocking chair" | topic A5.3 Energy | book: Figure 9.1 (page 128)
#        only this one: python3 A5/A5_part2_animations_2d.py ion
if do('ion'):
    W, H = 1240, 620
    N = 120
    fr = []
    r = np.random.default_rng(3)
    n = 26
    ys = r.permutation(np.linspace(200, 560, n))
    off = r.uniform(0, 0.45, n)
    lx = r.uniform(130, 330, n)
    rx = r.uniform(910, 1110, n)
    for k in range(N):
        u = k / N
        dis = u < 0.5
        w = (u * 2) % 1
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.rrect(100, 170, 260, 420, 10, fill=(0.78, 0.82, 0.85))
        [c.line([(100, 170 + q), (360, 170 + q)], GRY, 3, 0.45) for q in range(35, 420, 38)]
        c.rrect(880, 170, 260, 420, 10, fill=(0.80, 0.78, 0.93))
        [c.line([(880, 170 + q), (1140, 170 + q)], THINK, 3, 0.30) for q in range(35, 420, 38)]
        c.line([(620, 170), (620, 556)], GRY, 8, 0.7, [14, 12])
        c.text(230, 150, 'graphite', 29, INK, True, 'c')
        c.text(1010, 150, 'metal oxide', 29, INK, True, 'c')
        c.text(620, 150, 'separator', 26, GRY, False, 'c')
        c.line([(230, 112), (230, 52), (520, 52)], INK, 6)
        c.line([(720, 52), (1010, 52), (1010, 112)], INK, 6)
        col = ACT if dis else GRN
        c.rrect(520, 18, 200, 70, 14, fill=col)
        c.text(620, 64, 'motor' if dis else 'charger', 34, WHITE, True, 'c')
        pr = 0
        for i in range(n):
            p = ease((w - off[i]) / 0.5)
            pr += p
            p = p if dis else 1 - p
            x = lx[i] + (rx[i] - lx[i]) * p
            y = ys[i] + (22 * s_(p * pi * 2 + i) if 0 < p < 1 else 0)
            c.circ(x, y, 15, fill=THINK)
            c.text(x, y + 8, '+', 24, WHITE, True, 'c')
        for i in range(7):
            q = (u * 4 + i / 7) % 1
            q = q if dis else 1 - q
            L = 230 + 780 * q
            y = 52
            if not (505 < L < 735) and 0.04 < w < 0.96:
                c.circ(L, y, 10, fill=PWR)
        c.text(620, 600, 'the robot drives' if dis else 'the robot rests', 30, col, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part2_slide05_topic3_ion.gif', 16, 96, dither='none')

# FIGURE A5_part2_slide10_topic3_bms.gif
#        A5, part 2, slide 10 "The weakest cell decides" | topic A5.3 Energy | book: Figure 9.3 (page 130)
#        only this one: python3 A5/A5_part2_animations_2d.py bms
if do('bms'):
    W, H = 1240, 640
    N = 150
    fr = []
    o = np.array([0, -0.06, -0.18, -0.03])

    def left(u):  # returns levels,label,color
        full = np.clip(1 + o, 0, 1)
        em = full - (full.min() - 0.0) * 1.0
        if u < 0.42:
            a = ease(u / 0.40)
            return em + (full - em) * a, 'charging', GRN
        if u < 0.52:
            return full, 'stop: cell 1 is full', ACT
        if u < 0.90:
            a = ease((u - 0.52) / 0.38)
            return full + (em - full) * a, 'the robot drives', THINK
        return em, 'stop: cell 3 is empty', ACT

    def right(u):
        full = np.ones(4)
        em = np.zeros(4) + 0.0
        st = np.clip(o - o.min(), 0, 1)
        if u < 0.34:  # the same start and the same current as on the left: every cell gets the same charge
            a = ease(u / 0.32)
            return st + (1 + o - st) * a, 'first charge, still unequal', GRN, 0
        if u < 0.52:
            a = (u - 0.34) / 0.18
            return np.minimum(1, 1 + o + 0.18 * a), 'waiting for cell 3', PWR, 1
        if u < 0.90:
            a = ease((u - 0.52) / 0.38)
            return full * (1 - a), 'the robot drives', THINK, 0
        return em, 'all empty together', GRN, 0

    for k in range(N):
        u = k / N
        c = Cv(W, H)
        for i in range(2):
            x0 = i * 630
            panel(c, x0, 610, H, ('Without balancing', 'With balancing')[i], '')
            z = left(u) if i == 0 else right(u)
            lv = np.array(z[0])
            for j in range(4):
                x = x0 + 54 + j * 132
                c.rrect(x, 140, 108, 350, 12, fill=WHITE)
                c.rrect(x + 34, 122, 40, 18, 5, fill=GRY)
                h = 350 * max(0.012, lv[j])
                bad = i == 0 and ((0.42 <= u < 0.52 and j == 0) or (u >= 0.90 and j == 2))
                c.rrect(x, 140 + 350 - h, 108, h, min(12, h / 2), fill=ACT if bad else SENSE)
                c.text(x + 54, 530, f'cell {j+1}', 29, INK, j == 2, 'c')
                c.text(x + 54, 480, f'{lv[j]*100:.0f}%', 28, WHITE if lv[j] > 0.10 else INK, True, 'c')
                if i == 1 and z[3] and lv[j] > 0.995 and j != 2:
                    g = 0.5 + 0.5 * s_(k * 1.1)
                    c.line([(x + 30 + q * 8, 116 - (8 if q % 2 else -4)) for q in range(7)], PWR, 5, 0.5 + 0.5 * g)
            c.text(x0 + 24, 578, z[1], 35, z[2], True)
            c.text(x0 + 24, 616, ('usable: 82%', 'usable: 100%')[i], 32, INK, True)
            c.text(x0 + 586, 46, 'battery management' if i else '', 27, GRY, False, 'r')
        fr.append(c.arr())
    j = int(N * 0.46)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part2_slide10_topic3_bms.gif', 14, 96, dither='none', hold_first=4)

# FIGURE A5_part2_slide16_topic4_opener.gif
#        A5, part 2, slide 16 "Would you let it near a child?" | topic A5.4 People and places
#        only this one: python3 A5/A5_part2_animations_2d.py o2
if do('o2'):
    S = 900
    N = 72
    fr = []
    r = np.random.default_rng(8)
    D = [(r.uniform(40, 860), r.integers(0, N), r.uniform(0.8, 1.2)) for _ in range(46)]
    cx, cy, R = 450, 560, 230
    for k in range(N):
        c = Cv(S, S, DK)
        c.rrect(60, 770, 780, 8, 4, fill=GR, a=0.7)
        # robot: rounded body with eye
        c.rrect(cx - 190, cy - 60, 380, 220, 40, fill=T_)
        kc = c.c
        kc.move_to(cx - R, cy - 20)
        kc.arc(cx, cy - 20, R, pi, 0)
        kc.close_path()
        c.col((0.88, 0.91, 0.94))
        kc.fill()
        c.rrect(cx - R - 16, cy - 34, 2 * R + 32, 30, 15, fill=(0.70, 0.76, 0.80))
        c.rrect(cx - 120, cy + 20, 240, 74, 37, fill=(0.09, 0.13, 0.17))
        e = 1 if not 30 < k < 34 else 0.15
        for d in (-48, 48):
            c.rrect(cx + d - 13, cy + 57 - 22 * e, 26, 44 * e, min(13, 22 * e), fill=YL)
        for d in (-120, 120):
            c.circ(cx + d, 725, 45, fill=(0.80, 0.84, 0.88))
            c.circ(cx + d, 725, 15, fill=YL)
        for x, o, v in D:
            dx = x - cx
            top = (cy - 20 - math.sqrt(R * R - dx * dx)) if abs(dx) < R else (cy - 34 if abs(dx) < R + 16 else 770)
            t = ((k + o) % N) / N
            T = 0.55 * top / 770
            if t < T:
                y = top * (t / T)
                c.line([(x, y - 34), (x, y)], BLU, 5, 0.85)
                c.circ(x, y, 5, fill=BLU)
            elif t < T + 0.16:
                q = (t - T) / 0.16
                for a in (-1, 0, 1):
                    vx = a * 46 + dx * 0.22
                    c.circ(x + vx * q, top - 60 * q * (1 - q) * 1.9 - 4, 5 * (1 - q) + 1.5, fill=BLU, a=1 - q * 0.7)
                if top >= 770:
                    c.c.save()
                    c.c.translate(x, 776)
                    c.c.scale(1, 0.28)
                    c.circ(0, 0, 44 * q + 4, stroke=BLU, w=4, a=1 - q)
                    c.c.restore()
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part2_slide16_topic4_opener.gif', 18, 96, dither='none')

# FIGURE A5_part2_slide17_topic4_gap.gif
#        A5, part 2, slide 17 "Gaps: large, or none at all" | topic A5.4 People and places | book: Figure 9.5 (page 132)
#        only this one: python3 A5/A5_part2_animations_2d.py gap
if do('gap'):
    W, H = 1240, 600
    N = 72
    fr = []
    for k in range(N):
        u = k / N
        q = 0.5 - 0.5 * c_(2 * pi * u)
        c = Cv(W, H)
        ps = 400
        mm = 5.2
        for i, (t, t2, gmin) in enumerate(
            (('Gap closes to 8 mm', 'a finger is caught', 8), ('Gap stays at 25 mm', 'a finger has room', 25), ('Gap is covered', 'nothing can get in', 0))
        ):
            x0 = i * 420
            panel(c, x0, ps, H, t, '', sz=33)
            o = (x0 + 70, 440)
            base = 0
            # lower jaw fixed, upper jaw rotates; gap measured at the finger position 190 px from the hinge
            g = (gmin + (70 - gmin) * (1 - q)) if i == 0 else gmin
            fx = x0 + 262
            a = math.asin(min(0.9, (g * mm) / 192)) if i == 0 else 0.26 * (1 - q) if i == 1 else 0.42 * (1 - q) + 0.12
            # design 2: the hinge sits so high that both links are parallel when closed. The gap is 25 mm or more everywhere
            up = gmin * mm if i == 1 else 0
            col = SENSE
            kc = c.c
            if i == 2:
                for f in np.linspace(0, 1, 2):
                    pass
                pts = [(o[0] + 300 * c_(-b), o[1] + 300 * s_(-b) - 22) for b in np.linspace(0, a, 12)]
                poly(c, [o] + pts, (0.55, 0.63, 0.70), 0.9)
                for b in np.linspace(0, a, 5):
                    c.line([o, (o[0] + 300 * c_(-b), o[1] + 300 * s_(-b) - 22)], GRY, 4)
            c.line([(o[0], o[1] + 22), (o[0] + 290, o[1] + 22)], INK, 44)
            kc.save()
            if up:
                c.rrect(o[0] - 40, o[1] - up - 22, 80, up + 62, 20, fill=GRY)
            kc.translate(o[0], o[1] - up)
            kc.rotate(-a)
            c.line([(0, -22), (290, -22)], col, 44)
            kc.restore()
            c.circ(o[0], o[1] - up - (22 if up else 0), 40, fill=GRY)
            c.circ(o[0], o[1] - up - (22 if up else 0), 14, fill=YL)
            if i < 2:
                fd = 16 * mm
                hit = g * mm < fd
                h = min(fd, g * mm)
                if i == 1:
                    c.line([(fx + 90, o[1] - 4), (fx + 90, o[1] - up + 4)], GRN, 5)
                    [c.line([(fx + 78, Y), (fx + 102, Y)], GRN, 5) for Y in (o[1] - 4, o[1] - up + 4)]
                cc = ACT if hit else (0.93, 0.72, 0.58)
                c.rrect(fx - 60 - (40 if i else 0), o[1] - h, 190 - (30 if i else 0), h, min(h / 2, 42), fill=cc)
                c.text(fx + 10 - (30 if i else 0), o[1] - h / 2 + 10, 'finger', 28, WHITE if hit else INK, True, 'c')
                c.text(x0 + 24, 560, t2 if (hit or i == 1) else 'still open', 34, ACT if hit else GRN if i == 1 else GRY, True)
                c.text(x0 + ps - 24, 92, f'{g:.0f} mm', 38, INK, True, 'r')
            else:
                c.rrect(x0 + 230, 200, 150, 16 * mm * 0.6, 24, fill=(0.93, 0.72, 0.58))
                c.text(x0 + 300, 234, 'finger', 28, INK, True, 'c')
                c.text(x0 + 24, 560, t2, 34, GRN, True)
        fr.append(c.arr())
    write_gif(fr[36:] + fr[:36], GIF + 'A5_part2_slide17_topic4_gap.gif', 16, 80, dither='none', hold_first=6)

# FIGURE A5_part2_slide18_topic4_pad.gif
#        A5, part 2, slide 18 "Padding buys time" | topic A5.4 People and places | book: Figure 9.6 (page 133)
#        only this one: python3 A5/A5_part2_animations_2d.py pad
if do('pad'):
    W, H = 1240, 660
    N = 110
    fr = []
    m, v = 4.0, 1.0
    K = [75e3, 10e3]
    T = 0.09
    F = lambda k, t: v * math.sqrt(k * m) * max(0, s_(math.sqrt(k / m) * t)) if 0 <= t <= pi / math.sqrt(k / m) else 0
    for k in range(N):
        t = -0.03 + (0.12) * min(1, k / 90)
        c = Cv(W, H)
        for i, kk in enumerate(K):
            x0 = i * 630
            w = math.sqrt(kk / m)
            tc = pi / w
            pk = v * math.sqrt(kk * m)
            panel(c, x0, 610, H, ('Hard cover', 'Soft padding')[i], ('', '2 to 3 cm of foam')[i])
            f = F(kk, t)
            d = f / kk
            wall = x0 + 430
            sc = 1900
            th = [14, 72][i]
            x = wall - th - (-t * v * sc if t < 0 else -d * sc if t < tc else (t - tc) * v * sc)
            comp = max(8, th - (d * sc if 0 <= t <= tc else 0))
            c.rrect(wall, 120, 60, 190, 10, fill=(0.93, 0.72, 0.58))
            c.text(wall + 30, 342, 'arm', 28, INK, True, 'c')
            bx = min(x, wall - comp) - 0
            c.rrect(max(x0 + 30, bx - 150), 150, min(150, bx - x0 - 30), 130, 12, fill=SENSE)
            c.rrect(bx, 150, comp, 130, 6 if i == 0 else 14, fill=INK if i == 0 else PWR)
            c.text(max(x0 + 30, bx - 150) + min(150, bx - x0 - 30) / 2, 224, '4 kg', 30, WHITE, True, 'c') if bx - x0 > 120 else None
            gx, gy, gw, gh = x0 + 70, 600, 500, 200
            X = lambda q: gx + gw * q / T
            Y = lambda q: gy - gh * q / 600
            [c.line([(gx, Y(q)), (gx + gw, Y(q))], LINE, 2) for q in (0, 200, 400, 600)]
            [c.text(gx - 10, Y(q) + 9, str(q), 24, GRY, False, 'r') for q in (0, 200, 400, 600)]
            q = np.linspace(0, max(0, t), 80)
            c.line([(X(a), Y(F(kk, a))) for a in q], ACT if i == 0 else GRN, 7) if t > 0 else None
            c.text(gx, gy + 42, 'force in newtons, 0 to 90 ms', 25, GRY)
            if t > tc / 2:
                c.text(
                    X(tc / 2) + (14 if i == 0 else 0), Y(pk) - 14 + (0 if i else 20), f'{pk:.0f} N', 38, ACT if i == 0 else GRN, True, 'l' if i == 0 else 'c'
                )
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part2_slide18_topic4_pad.gif', 16, 80, dither='none', hold_first=1, hold_last=6)

# FIGURE A5_part2_slide19_topic4_ip.gif
#        A5, part 2, slide 19 "Two digits against dust and water" | topic A5.4 People and places
#        only this one: python3 A5/A5_part2_animations_2d.py ip
if do('ip'):
    W, H = 1240, 620
    N = 40
    fr = []
    r = np.random.default_rng(4)
    ST = [
        ('IP 20', 'Office', 'no finger gets in', 'water: no protection'),
        ('IP 54', 'Rain and dust', 'dust does no harm', 'splashes do no harm'),
        ('IP 65', 'Cleaning with a hose', 'no dust gets in', 'a water jet does no harm'),
        ('IP 67', 'Falls into a puddle', 'no dust gets in', 'a short bath does no harm'),
    ]
    D = r.uniform(0, 1, (60, 3))
    for si, (a, b, d1, d2) in enumerate(ST):
        for k in range(N):
            u = k / N
            c = Cv(W, H)
            c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
            wx = 0
            bx, by, bw, bh = 200, 230, 300, 210
            if si == 3:
                c.rrect(24, 120, 650, 440, 14, fill=(0.72, 0.84, 0.92))
                c.line([(24 + q, 120 + 6 * s_(q / 40 + 2 * pi * u)) for q in range(0, 651, 10)], BLU, 6)
                [c.circ(560 + 18 * s_(6 * D[i][0] + 4 * u), 540 - ((u + D[i][1]) % 1) * 400, 5 + 4 * D[i][2], stroke=BLU, w=3) for i in range(9)]
            c.rrect(bx, by, bw, bh, 16, fill=WHITE, stroke=INK, lw=12)
            wet = si == 0
            if si == 0:
                for q in range(4):
                    c.line([(bx + 70 + q * 50, by), (bx + 70 + q * 50 + 24, by)], WHITE, 14)
                lv = min(1, u * 1.2) * 60
                c.rrect(bx + 8, by + bh - 8 - lv, bw - 16, lv, 4, fill=BLU, a=0.75)
            else:
                c.rrect(bx - 14, by + 26, bw + 28, 14, 5, fill=ACT)
            c.rrect(bx + 90, by + 100, 120, 70, 8, fill=ACT if (si == 0 and u > 0.45) else GRN)
            c.text(bx + 150, by + 145, 'board', 28, WHITE, True, 'c')
            if si in (0, 1):
                for i in range(34):
                    x = 60 + D[i][0] * 580
                    t = (u * (2) + D[i][1]) % 1
                    y = 30 + t * 560
                    if (
                        bx - 16 < x < bx + bw + 16
                        and y > by - 20
                        and not (si == 0 and (int(x - bx - 70) % 50) < 24 and bx + 70 < x < bx + 250 and y < by + bh - 60)
                    ):
                        continue
                    c.line([(x, y - 26), (x, y)], BLU, 5, 0.8)
            if si == 1:
                for i in range(40):
                    x = 40 + ((D[i][2] + u) % 1) * 150
                    c.circ(x if x < bx - 24 else bx - 24, 240 + D[i][0] * 190, 4, fill=PWR)
            if si == 2:
                c.rrect(20, 300, 60, 34, 8, fill=GRY)
                for i in range(46):
                    t = (u * 4 + D[i][1]) % 1
                    L = t * 330
                    y = 317 + (D[i][0] - 0.5) * L * 0.45
                    if 84 + L < bx - 16:
                        c.line([(84 + L, y), (84 + L + 22, y + (D[i][0] - 0.5) * 8)], BLU, 6, 0.85)
                    else:
                        q = (84 + L - bx + 16) / 214
                        c.circ(bx - 18 - q * 70, y + (D[i][0] - 0.5) * 300 * q, 6 * (1 - q) + 2, fill=BLU, a=1 - q)
            c.text(720, 150, a, 92, INK, True)
            c.text(720, 212, b, 40, THINK, True)
            c.rrect(720, 262, 440, 92, 12, fill=WHITE)
            c.rrect(720, 374, 440, 92, 12, fill=WHITE)
            c.rrect(735, 280, 56, 56, 8, fill=PWR)
            c.text(763, 320, a[3], 40, INK, True, 'c')
            c.rrect(735, 392, 56, 56, 8, fill=BLU)
            c.text(763, 432, a[4], 40, WHITE, True, 'c')
            c.text(808, 318, d1, 30, INK)
            c.text(808, 430, d2, 30, INK)
            c.text(720, 540, 'water in the box' if si == 0 else 'the board stays dry', 38, ACT if si == 0 else GRN, True)
            fr.append(c.arr())
    j = N + 20
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part2_slide19_topic4_ip.gif', 12, 96, dither='none')

# FIGURE A5_part2_slide20_topic4_drip.gif
#        A5, part 2, slide 20 "Water is patient" | topic A5.4 People and places | book: Figure 9.7 (page 134)
#        only this one: python3 A5/A5_part2_animations_2d.py drip
if do('drip'):
    W, H = 1240, 620
    N = 60
    fr = []

    def path(P, n=200):
        P = np.array(P, float)
        out = []
        for i in range(len(P) - 1):
            p0 = P[max(0, i - 1)]
            p1 = P[i]
            p2 = P[i + 1]
            p3 = P[min(len(P) - 1, i + 2)]
            for t in np.linspace(0, 1, 40, endpoint=False):
                out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t**3))
        return np.array(out + [P[-1]])

    A = path([(20, 130), (110, 150), (200, 215), (300, 330), (360, 345)])
    B = path([(20, 130), (90, 190), (140, 400), (200, 520), (262, 470), (300, 392), (362, 372)])
    for k in range(N):
        u = k / N
        c = Cv(W, H)
        for i, (P, t, t2) in enumerate(
            ((A, 'Cable comes from above', 'the water follows it into the box'), (B, 'Cable hangs in a loop', 'the water drips off below'))
        ):
            x0 = i * 630
            panel(c, x0, 610, H, t)
            bx = x0 + 310
            c.rrect(bx, 230, 260, 250, 16, fill=WHITE, stroke=INK, lw=12)
            q = [(x0 + a, b) for a, b in P]
            c.line(q, (0.25, 0.31, 0.36), 17)
            if i == 0:
                lv = 70
                c.rrect(bx + 8, 480 - 8 - lv, 244, lv, 4, fill=BLU, a=0.75)
            c.rrect(bx + 90, 300, 120, 74, 8, fill=ACT if i == 0 else GRN)
            c.text(bx + 150, 347, 'board', 28, WHITE, True, 'c')
            c.rrect(bx - 16, (326 if i == 0 else 352), 30, 40, 6, fill=GRY)
            if i:
                c.rrect(bx - 12, 250, 284, 13, 5, fill=ACT)
                c.text(bx + 130, 216, 'seal', 26, ACT, True, 'c')
            n = len(q)
            low = int(np.argmax(P[:, 1])) if i else n - 1
            for j in range(6):
                s = (u + j / 6) % 1
                m = s * low
                p = q[min(n - 1, int(m))]
                c.circ(p[0], p[1] + 12, 9, fill=BLU)
            if i == 0:
                for j in range(2):
                    t_ = (u * 2 + j / 2) % 1
                    c.circ(bx + 50, 362 + t_ * 50, 8, fill=BLU)
            else:
                for j in range(2):
                    t_ = (u * 2 + j / 2) % 1
                    c.circ(q[low][0], q[low][1] + 14 + t_ * t_ * 70, 9, fill=BLU, a=1 - t_ * 0.4)
            c.text(x0 + 24, 104, t2, 31, ACT if i == 0 else GRN, True)
            fr.append(c.arr()) if i else None
    write_gif(fr, GIF + 'A5_part2_slide20_topic4_drip.gif', 14, 64, dither='none')

# FIGURE A5_part2_slide21_topic4_heat.gif
#        A5, part 2, slide 21 "Heat wants to go out" | topic A5.4 People and places | book: Figure 9.8 (page 135)
#        only this one: python3 A5/A5_part2_animations_2d.py heat
if do('heat'):
    import scipy.sparse as sp, scipy.sparse.linalg as sl

    dx = 0.002
    nx, ny = 100, 64
    Tamb = 25
    hh = 10
    P = 10
    dep = 0.10

    def build(alu):
        k = np.full((ny, nx), 0.50)
        rc = np.full((ny, nx), 1.2e3)
        w = 2
        kw = 200 if alu else 0.2
        cw = 2.4e6 if alu else 1.6e6
        for sl_ in ((slice(0, w), slice(None)), (slice(-w, None), slice(None)), (slice(None), slice(0, w)), (slice(None), slice(-w, None))):
            k[sl_] = kw
            rc[sl_] = cw
        ch = (slice(26, 31), slice(42, 58))
        k[31:33, 18:82] = 2.0
        rc[31:33, 18:82] = 1.8e6
        k[ch] = 120
        rc[ch] = 1.7e6
        if alu:
            k[2:26, 44:56] = 200
            rc[2:26, 44:56] = 2.4e6
        q = np.zeros((ny, nx))
        q[ch] = P / (dep * dx * dx * q[ch].size)
        return k, rc, q

    def solve(alu, times):
        k, rc, q = build(alu)
        N_ = nx * ny
        id_ = lambda j, i: j * nx + i
        I = []
        J_ = []
        V = []
        b = q.ravel() * dx * dx
        for j in range(ny):
            for i in range(nx):
                a = id_(j, i)
                dg = 0
                for dj, di in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                    jj, ii = j + dj, i + di
                    if 0 <= jj < ny and 0 <= ii < nx:
                        g = 2 * k[j, i] * k[jj, ii] / (k[j, i] + k[jj, ii])
                        I.append(a)
                        J_.append(id_(jj, ii))
                        V.append(-g)
                        dg += g
                    else:
                        ho = hh * (1.0 if not alu else 1.0 + (2.5 if j == 0 else 0))
                        g = 1 / (1 / (ho * dx) + 0.5 / k[j, i])
                        dg += g
                        b[a] += g * Tamb
                I.append(a)
                J_.append(a)
                V.append(dg)
        K = sp.csr_matrix((V, (I, J_)), shape=(N_, N_))
        M = sp.diags(rc.ravel() * dx * dx)
        ss = sl.spsolve(K.tocsc(), b).reshape(ny, nx)
        T = np.full(N_, float(Tamb))
        out = []
        dt = 20.0
        lu = sl.splu((M / dt + K).tocsc())
        t = 0
        for tt in times:
            while t < tt - 1e-6:
                T = lu.solve(M @ T / dt + b)
                t += dt
            out.append(T.reshape(ny, nx).copy())
        return out, ss

    times = np.arange(0, 31) * 120.0
    R = [solve(a, times) for a in (False, True)]
    print(
        'chip steady',
        [r[1][28, 50].round(1) for r in R],
        'wall max',
        [r[1][0].max().round(1) for r in R],
        't=10,30,60 min',
        [[r[0][i][28, 50].round(1) for i in (5, 15, 30)] for r in R],
    )
    J = dict(
        t=(times / 60).tolist(),
        a=[round(float(x[28, 50]), 1) for x in R[0][0]],
        b=[round(float(x[28, 50]), 1) for x in R[1][0]],
        sa=float(R[0][1][28, 50]),
        sb=float(R[1][1][28, 50]),
    )
    json.dump(J, open((ROOT + '/A5/A5_part2_heat_simulation.json'), 'w'))
    st = np.array([(0.90, 0.94, 0.96), (0.55, 0.80, 0.80), (0.95, 0.80, 0.35), (0.93, 0.45, 0.22), (0.62, 0.12, 0.10)])
    lv = np.array([25, 45, 70, 100, 140.0])
    cm = lambda T: np.stack([np.interp(T, lv, st[:, i]) for i in range(3)], -1)
    W, H = 1240, 620
    fr = []
    for i in range(31):
        c = Cv(W, H)
        for p, (t, col) in enumerate((('Closed plastic box', ACT), ('Aluminium box, chip on the wall', GRN))):
            panel(c, p * 630, 610, H, t)
        a = c.arr().copy()
        for p in range(2):
            im = (cm(cv2.resize(R[p][0][i].astype(np.float32), (560, 358), interpolation=cv2.INTER_LINEAR)) * 255).astype(np.uint8)
            yy = 130
            xx = p * 630 + 25
            a[yy : yy + 358, xx : xx + 560] = im
        c = from_arr(a)
        for p in range(2):
            x = p * 630 + 25
            s = 5.6
            c.rrect(x + 4, 134, 552, 350, 4, stroke=(INK if p == 0 else GRY), lw=9)
            c.rrect(x + 42 * s, 130 + 26 * s, 16 * s, 5 * s, 3, stroke=INK, lw=4)
            c.text(x + 61 * s, 130 + 30 * s, 'chip', 30, INK, True)
            c.line([(x + 18 * s, 130 + 32 * s), (x + 82 * s, 130 + 32 * s)], INK, 6, 0.8)
            if p:
                for q in range(24):
                    c.line([(x + 12 + q * 23.3, 128), (x + 12 + q * 23.3, 106)], GRY, 7)
                c.text(x + 36 * s, 130 + 16 * s, 'metal', 26, GRY, True, 'r')
            T = R[p][0][i][28, 50]
            c.text(x, 560, f'{T:.0f} °C', 58, (ACT if T > 70 else INK) if p == 0 else GRN, True)
            c.text(x + 560, 556, f'after {2*i} min', 32, GRY, False, 'r')
        fr.append(c.arr())
    write_gif([fr[-1]] * 8 + fr, GIF + 'A5_part2_slide21_topic4_heat.gif', 6, 128, dither='bayer:bayer_scale=4')

# FIGURE A5_part2_slide27_topic6_joints.gif
#        A5, part 2, slide 27 "Four joints are enough" | topic A5.6 The robot description file | book: Figure 9.10 (page 136)
#        only this one: python3 A5/A5_part2_animations_2d.py joints
if do('joints'):
    W, H = 1240, 430
    N = 72
    fr = []
    L = [
        ('Fixed', 'a camera on a bracket', GRY),
        ('Revolute', 'an elbow, with two limits', SENSE),
        ('Continuous', 'a wheel, without limits', THINK),
        ('Prismatic', 'a lift or a drawer', ACT),
    ]
    for k in range(N):
        u = k / N
        q = s_(2 * pi * u)
        c = Cv(W, H)
        for i, (t, t2, col) in enumerate(L):
            x0 = i * 313
            panel(c, x0, 300, H, t, '', col, sz=35)
            c.text(x0 + 24, 84, t2, 24, GRY)
            ox, oy = x0 + 150, 290
            if i == 0:
                c.rrect(ox - 90, oy + 30, 180, 34, 6, fill=INK)
                c.rrect(ox - 16, oy - 60, 32, 94, 4, fill=GRY)
                c.rrect(ox - 60, oy - 120, 120, 70, 12, fill=GRY)
                c.circ(ox + 10, oy - 85, 22, fill=INK)
            if i == 1:
                for a in (-0.35, 1.75):
                    c.line([(ox - 60, oy + 20), (ox - 60 + 170 * c_(-a), oy + 20 + 170 * s_(-a))], LINE, 5, 1, [10, 8])
                a = 0.7 + 0.98 * q * 1.0
                c.rrect(ox - 100, oy + 20, 80, 90, 8, fill=INK)
                c.line([(ox - 60, oy + 20), (ox - 60 + 150 * c_(-a), oy + 20 + 150 * s_(-a))], col, 34)
                c.circ(ox - 60, oy + 20, 28, fill=INK)
                c.circ(ox - 60, oy + 20, 10, fill=PWR)
            if i == 2:
                c.circ(ox, oy - 10, 92, fill=INK)
                c.circ(ox, oy - 10, 66, fill=LT)
                for w in range(5):
                    b = 2 * pi * (w / 5 + u)
                    c.line([(ox, oy - 10), (ox + 70 * c_(b), oy - 10 + 70 * s_(b))], col, 16)
                c.circ(ox, oy - 10, 20, fill=INK)
                c.circ(ox, oy - 10, 8, fill=PWR)
                c.line([(x0 + 24, oy + 84), (x0 + 276, oy + 84)], GRY, 5)
            if i == 3:
                y = oy - 55 - 62 * q
                c.rrect(ox - 22, oy - 150, 44, 250, 6, fill=INK)
                c.rrect(ox - 100, y - 26, 200, 52, 10, fill=col)
                c.rrect(ox - 60, y - 76, 120, 48, 6, fill=PWR)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part2_slide27_topic6_joints.gif', 18, 80, dither='none')

# FIGURE A5_part2_slide30_topic6_iner.gif
#        A5, part 2, slide 30 "The number that nobody checks" | topic A5.6 The robot description file
#        only this one: python3 A5/A5_part2_animations_2d.py iner
if do('iner'):
    W, H = 1240, 600
    N = 80
    fr = []
    tau = 0.0025
    rng = np.random.default_rng(2)
    L = [
        ('Right: 0.0017', 1 / 6 * 0.01, GRN, 'turns as it should'),
        ('Too large: 1.0', 1.0, ACT, 'hardly moves'),
        ('Far too small', None, ACT, 'the simulation explodes'),
    ]
    for k in range(N):
        t = k / N * 3.0
        c = Cv(W, H)
        for i, (tt, I, col, t2) in enumerate(L):
            x0 = i * 420
            panel(c, x0, 400, H, tt, '')
            o = (x0 + 200, 330)
            th = 0.5 * tau / I * t * t if I else 0
            th *= 1.0
            if I is None:
                g = max(0, (k - 18) / N)
                th = rng.uniform(-1, 1) * min(3, g * 14)
                jx, jy = rng.uniform(-1, 1, 2) * min(70, g * 260)
                sc = 1 + rng.uniform(-0.3, 0.8) * min(1, g * 3)
                if k > 52:
                    c.text(o[0], o[1] + 20, 'NaN', 88, ACT, True, 'c')
            else:
                jx = jy = 0
                sc = 1
            if not (I is None and k > 52):
                kc = c.c
                kc.save()
                kc.translate(o[0] + jx, o[1] + jy)
                kc.rotate(th)
                kc.scale(sc, sc)
                c.rrect(-92, -92, 184, 184, 14, fill=SENSE if i == 0 else GRY if i == 1 else ACT)
                c.line([(0, 0), (0, -92)], WHITE, 8)
                c.text(0, 54, '1 kg', 34, WHITE, True, 'c')
                kc.restore()
            c.circ(o[0], o[1], 18, fill=INK) if not (I is None and k > 18) else None
            c.circ(o[0], o[1], 7, fill=PWR) if not (I is None and k > 18) else None
            c.text(x0 + 24, 566, t2, 32, col, True)
        c.text(24, 100, 'kg m², cube of 10 cm', 27, GRY)
        fr.append(c.arr())
    j = 46
    write_gif(fr, GIF + 'A5_part2_slide30_topic6_iner.gif', 16, 80, dither='none', hold_last=5)
if do('data'):
    J = {}
    R0 = 0.015
    soc = np.linspace(0, 1, 101)
    xo = np.array([0, 0.03, 0.08, 0.15, 0.3, 0.5, 0.7, 0.85, 1.0])
    yo = np.array([2.6, 3.05, 3.3, 3.42, 3.58, 3.72, 3.92, 4.06, 4.2])
    ocv = lambda s: np.interp(s, xo, yo)
    from scipy.interpolate import PchipInterpolator as PI

    oc = PI(xo, yo)
    Q = 4.5
    J['cr'] = {'q': [round(q * Q, 3) for q in np.linspace(0, 1, 91)]}
    for C in (1, 5, 10):
        v = [float(oc(1 - q) - C * Q * R0) for q in np.linspace(0, 1, 91)]
        v = [round(z, 3) if z >= 2.5 else None for z in v]
        J['cr'][str(C)] = v
        e = sum((a or 0) * Q / 90 for a in v)
        print(
            C,
            'C current',
            C * Q,
            'sag',
            C * Q * R0,
            'cap until 3.0 V',
            max([q * Q for q, z in zip(np.linspace(0, 1, 91), v) if z and z > 3.0]),
            'heat W',
            (C * Q) ** 2 * R0,
            'Wh',
            round(e, 1),
        )
    print('two in series hold? ')
    k = [75e3, 10e3]
    print('padding', [(round(math.sqrt(4 * a)), round(1e3 * pi * math.sqrt(4 / a), 1), round(1e3 * math.sqrt(4 / a), 1)) for a in k])
    json.dump(J, open((ROOT + '/A5/A5_part2_chart_data.json'), 'w'))
