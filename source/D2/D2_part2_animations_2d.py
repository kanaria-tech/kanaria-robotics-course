import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from D2_shared_drawing_helpers import *
import D2_part2_winding_road as RD

W, H = 1240, 640
F1 = pickle.load(open(R2 + 'intermediate/road.pkl', 'rb'))  # D2_part2_drives_for_films.py
F2 = pickle.load(open(R2 + 'intermediate/f2.pkl', 'rb'))  # D2_part2_average_against_diffusion.py
BG = tuple(v / 255 for v in DKB)
GRS = (0.80, 0.87, 0.74)
RO = (0.42, 0.45, 0.49)


def roadpic(c, ox, oy, sc, grass=GRS, ro=RO, edge=(1, 1, 1), lw=1.0):
    P = [(ox + x * sc, oy - y * sc) for x, y in zip(RD.CX[::8], RD.CY[::8])]
    P.append(P[0])
    c.line(P, edge, RD.W * 2 * sc + 6 * lw)
    c.line(P, ro, RD.W * 2 * sc)


def strip(c, x, y, w, h, o):
    c.rrect(x - 5, y - 5, w + 8, h + 10, 6, fill=WHITE)
    for i, v in enumerate(o[::1]):
        g = 0.42 + 0.36 * (1 - v)
        c.rrect(x + i * w / 16, y, w / 16 - 2, h, 3, fill=(RO if v > 0.5 else GRS))


# FIGURE D2_part2_topic3_leave.gif
#        D2, part 2 "One push, and the copy may be lost" | topic D2.3 Copying a teacher
#        only this one: python3 D2/D2_part2_animations_2d.py leave
if do('leave'):
    j = 47  # comes back from the first push and leaves the road after the second one (step 113); the picture 'neighbours' is step 100 of this drive
    q = F1['copy'][j]
    tr = q[0]
    off = q[3]
    te = F1['teacher'][j]
    T1 = te[0]
    fr = []
    n = min(len(tr), off + 12)
    print('copy', j, 'off at', off * 0.05)
    sc = 93
    for k in range(0, 150, 2):
        c = Cv(W, H)
        for x, t, s, D, col, O in (
            (0, 'The teacher', 'knows the exact place', T1, SENSE, te[1]),
            (630, 'The copy', 'it sees 16 pixels and remembers one lap', tr[:n], ACT, q[1]),
        ):
            i = min(k, len(D) - 1)
            c.rrect(x + 1, 1, 608, H - 2, 18, fill=GRS)
            roadpic(c, x + 305, 330, sc)
            c.line([(x + 305 + a * sc, 330 - b * sc) for a, b in D[: i + 1, :2]] if i else [(x + 305 + D[0, 0] * sc, 330 - D[0, 1] * sc)] * 2, col, 6)
            car(c, x + 305 + D[i, 0] * sc, 330 - D[i, 1] * sc, D[i, 2], 30, col)
            for m in range(40, i + 1, 60):
                c.circ(x + 305 + D[m, 0] * sc, 330 - D[m, 1] * sc, 12, stroke=INK, w=4)
            c.text(x + 24, 46, t, 36, INK, True)
            c.text(x + 24, 82, s, 28, INK)
            strip(c, x + 24, H - 54, 350, 34, O[min(i, len(O) - 1)][::-1])
            if D is not T1 and i >= off:
                c.text(x + 586, H - 26, 'off the road', 38, ACT, True, 'r')
        c.text(24, H - 72, 'what the camera sees', 26, INK)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part2_topic3_leave.gif', 13, 64, dither='none', hold_last=12)

# FIGURE D2_part2_topic3_dagger.gif
#        D2, part 2 "Let the copy drive, let the teacher comment" | topic D2.3 Copying a teacher
#        only this one: python3 D2/D2_part2_animations_2d.py dagger
if do('dagger'):
    fr = []
    sc = 108
    for r in range(3):
        P = F1['rounds'][r]
        tests, n = P[0], P[1]
        ok = sum(o < 0 for _, o in tests)
        for k in list(range(0, 200, 8)) + [199] * 5:
            c = Cv(W, H)
            c.rrect(1, 1, 800, H - 2, 18, fill=GRS)
            roadpic(c, 400, 335, sc)
            for t, o in tests:
                i = min(k, (o + 8) if o >= 0 else 199, len(t) - 1)
                bad = o >= 0 and k >= o
                c.line(
                    [(400 + a * sc, 335 - b * sc) for a, b in t[: i + 1, :2]] if i else [(400 + t[0, 0] * sc, 335 - t[0, 1] * sc)] * 2,
                    ACT if bad else SENSE,
                    5,
                    0.85,
                )
                c.circ(400 + t[i, 0] * sc, 335 - t[i, 1] * sc, 10, fill=ACT if bad else SENSE, stroke=WHITE, w=3)
            c.rrect(820, 1, 419, H - 2, 18, fill=LT)
            c.text(850, 56, ['Only copied', 'After 1 correction', 'After 2 corrections'][r], 38, INK, True)
            c.text(850, 120, 'pictures in the memory', 28, GRY)
            c.text(850, 186, f'{n:,}', 64, THINK, True)
            c.text(850, 270, 'on the road', 28, GRY)
            c.text(850, 336, f'{sum(1 for _,o in tests if o<0 or k<o)} of 12', 64, GRN if ok == 12 else ACT, True)
            if r < 2 and k >= 160:
                c.text(850, 430, 'Next: two practice drives.', 30, INK)
                c.text(850, 468, 'The teacher notes the', 30, INK)
                c.text(850, 506, 'right steering for them.', 30, INK)
            if r == 2 and k >= 100:
                c.text(850, 430, 'Now the memory contains', 30, INK)
                c.text(850, 468, 'the way back to the road.', 30, INK)
            fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part2_topic3_dagger.gif', 9, 64, dither='none', hold_last=16)


def path(c, y, x0, y0, L, A, col, w, al=1, upto=1.0):
    xs = np.linspace(0, 1, 16)
    xx = np.linspace(0, upto, max(2, int(60 * upto)))
    yy = np.interp(xx, xs, y)
    P = [(x0 + L * a, y0 - A * b) for a, b in zip(xx, yy)]
    c.line(P, col, w, al)
    return P[-1]


def tree(c, x, y, r):
    c.circ(x, y, r, fill=(0.24, 0.50, 0.27))
    c.circ(x - r * 0.25, y - r * 0.25, r * 0.55, fill=(0.33, 0.60, 0.35))
    c.circ(x, y, r * 0.16, fill=(0.42, 0.30, 0.20))


# FIGURE D2_part2_topic4_tree.gif
#        D2, part 2 "Two good ways, and the average is bad" | topic D2.4 Copying movements of hands
#        only this one: python3 D2/D2_part2_animations_2d.py tree
if do('tree'):
    ss, RR = F2['reg']
    X = F2['X'][:, -1]
    idx = [int(np.argmin(np.abs(F2['ss'][:40] - q))) for q in np.linspace(-0.21, 0.21, 7)]  # seven starts, evenly over the whole range
    reg = [RR[int(np.argmin(np.abs(ss - F2['ss'][i])))] for i in idx]
    dif = [X[i] for i in idx]
    fr = []
    N = 46
    A = 190
    L = 530
    for k in range(N):
        u = k / (N - 1)
        c = Cv(W, H)
        for x, t, s, Y in (
            (0, 'The average for each start', 'a network that learns one answer', reg),
            (630, 'One of the good ways', 'a network that learns the choice', dif),
        ):
            panel(c, x, 610, H, t, s)
            y0 = 355
            tree(c, x + 40 + L / 2, y0, 0.33 * A - 4)
            hits = 0
            for y in Y:
                bad = abs(np.interp(0.5, np.linspace(0, 1, 16), y)) < F2['radius']  # the same rule as in the experiment
                st = 0.5 - 0.33 * 0.42 if bad else 1.0
                v = min(u, st)
                e = path(c, y, x + 40, y0, L, A, ACT if bad and u >= st else SENSE, 5, 0.9, max(0.02, v))
                c.circ(*e, 12, fill=ACT if bad and u >= st else SENSE, stroke=WHITE, w=3)
                hits += bad and u >= st
            c.text(x + 24, H - 26, f'{hits} of 7 hit the tree', 34, ACT if hits else GRN, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part2_topic4_tree.gif', 14, 64, dither='none', hold_last=16)
    print('middle of the average', [round(float(np.interp(0.5, np.linspace(0, 1, 16), y)), 2) for y in reg])

# FIGURE D2_part2_topic4_denoise.gif
#        D2, part 2 "Cleaning noise, step by step" | topic D2.4 Copying movements of hands
#        only this one: python3 D2/D2_part2_animations_2d.py denoise
if do('denoise'):
    O = F2['one']
    fr = []
    A = 175
    L = 1000
    for k in [0, 1, 2, 4, 6, 8, *range(10, 50)]:
        c = Cv(W, H)
        panel(c, 0, 1240, H, f'Step {k+1} of 50', 'twenty-four times: from noise to a movement around the tree')
        tree(c, 120 + L / 2, 360, 0.33 * A - 4)
        for y in O:
            path(c, np.clip(y[k], -1.45, 1.45), 120, 360, L, A, THINK if y[-1][8] > 0 else ACT, 4, 0.75)
        c.circ(120, 360, 14, fill=INK)
        c.text(120, 412, 'start', 28, INK, False, 'c')
        c.text(1216, H - 26, f'{int((O[:,-1,8]>0).sum())} pass on one side, {int((O[:,-1,8]<0).sum())} on the other', 30, INK, True, 'r') if k == 49 else None
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part2_topic4_denoise.gif', 9, 24, dither='none', hold_last=16)

# FIGURE D2_part2_topic4_chunk.gif
#        D2, part 2 "Not one command: a piece of movement" | topic D2.4 Copying movements of hands
#        only this one: python3 D2/D2_part2_animations_2d.py chunk
if do('chunk'):
    fr = []
    K = 8
    dx = 62
    x0 = 250
    y0 = 150
    n = 15
    rng = np.random.default_rng(2)
    tv = lambda t: 0.5 + 0.38 * np.sin(t * 0.42)
    PR = [[tv(t + i) + rng.normal(0, 0.10) for i in range(K)] for t in range(n)]
    for t in range(n):
        for rep in range(1):
            c = Cv(W, H)
            panel(c, 0, 1240, H, 'Every picture gives a whole piece of movement', 'here: the next 8 actions. Darker means: larger command')
            first = max(0, t - K + 1)  # the oldest answer that still says something about now: K rows, the same ones as in the average
            for r in range(first, t + 1):
                y = y0 + (r - first) * 46
                now = r == t
                c.text(24, y + 27, f'picture {r+1}', 27, ACT if now else GRY, now)
                for i in range(K):
                    x = x0 + (r + i - first) * dx
                    v = np.clip(PR[r][i], 0, 1)
                    if x + dx < 1236:
                        c.rrect(x, y, dx - 6, 38, 6, fill=lerp((0.88, 0.87, 0.96), THINK, v), stroke=ACT if now else None, lw=4)
            x = x0 + (t - first) * dx
            c.rrect(x - 5, y0 - 10, dx + 4, 46 * K + 18, 8, stroke=INK, lw=5)
            vals = [PR[r][t - r] for r in range(first, t + 1)]
            m = float(np.mean(vals))
            c.arrow(x + dx / 2 - 3, y0 + 46 * K + 12, x + dx / 2 - 3, y0 + 46 * K + 52, INK, 5, 20)
            c.rrect(x - 3, y0 + 46 * K + 60, dx, 44, 6, fill=lerp((0.88, 0.87, 0.96), THINK, np.clip(m, 0, 1)), stroke=INK, lw=4)
            s = 'the motor gets the average'
            c.text(x - 16 if x > 520 else x + dx + 16, y0 + 46 * K + 92, s, 29, INK, True, 'r' if x > 520 else 'l')
            fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part2_topic4_chunk.gif', 3, 48, dither='none', hold_last=5)

# FIGURE D2_part2_topic5_maps.png
#        D2, part 2 "Variety beats repetition" | topic D2.5 Collecting examples
#        only this one: python3 D2/D2_part2_animations_2d.py maps
if do('maps'):
    M = json.load(open(R2 + 'D2_part2_which_demonstrations.json'))
    c = Cv(W, 470)
    s = 16
    for j, (k, t) in enumerate((('one', '60 times the same place'), ('five', '12 times each of five places'), ('all', '60 different places'))):
        x = j * 420
        ok = np.array(M['M'][k]['ok'])
        r = M['M'][k]['share'] / 100
        panel(c, x, 400, 470, ['One place', 'Five places', 'Everywhere'][j], t, sz=35)
        for a in range(16):
            for b in range(24):
                c.rrect(x + 9 + b * s, 108 + (15 - a) * s, s - 1.5, s - 1.5, 2, fill=(0.55, 0.80, 0.63) if ok[a, b] else (0.96, 0.76, 0.70))
        for p in M['M'][k]['C']:
            c.circ(x + 9 + (p[0] + 0.28) / 0.56 * 23 * s + 8, 108 + (1 - (p[1] + 0.17) / 0.34) * 15 * s + 8, 5, fill=INK, a=0.8)
        c.text(x + 24, 430, f'{100*r:.0f}% of the table works', 34, GRN if r > 0.9 else ACT, True)
    cv2.imwrite(AS + 'D2_part2_topic5_maps.png', c.arr()[..., ::-1])

# FIGURE D2_part2_topic9_ten.gif
#        D2, part 2 "One robot, tested again and again" | topic D2.9 Does it really work?
#        only this one: python3 D2/D2_part2_animations_2d.py ten
if do('ten'):
    rng = np.random.default_rng(230)  # a series that is close to the exact chances (15% five or fewer, 15% nine or more)
    D = rng.binomial(10, 0.7, 400)
    fr = []
    cnt = np.zeros(11, int)
    shown = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 18, 22, 27, 33, 40, 50, 60, 75, 90, 110, 130, 155, 180, 210, 240, 280, 320, 360, 400]
    for q, n in enumerate(shown):
        cnt = np.bincount(D[:n], minlength=11)
        c = Cv(W, H)
        panel(c, 0, 1240, H, 'A robot that succeeds in exactly 70% of all tries', 'we test it ten times, write down the result, and do it again')
        mx = max(6, cnt.max())
        for i in range(11):
            x = 90 + i * 100
            h = 380 * cnt[i] / mx
            c.rrect(x, 540 - h, 76, h + 0.1, 6, fill=THINK if i == 7 else (0.70, 0.68, 0.87))
            c.text(x + 38, 584, f'{i}', 32, INK, i == D[n - 1], 'c')
            c.text(x + 38, 530 - h, str(cnt[i]) if cnt[i] else '', 27, GRY, False, 'c')
        c.line([(70, 542), (1200, 542)], GRY, 3)
        c.text(1200, 622, 'successes in ten tries', 28, GRY, False, 'r')
        c.text(90, 622, f'test series {n}: {D[n-1]} of 10', 32, ACT, True)
        fr += [c.arr()] * (3 if n < 8 else 2)
    print('distribution', np.bincount(D, minlength=11), '5 or fewer', np.mean(D <= 5), '9+', np.mean(D >= 9))
    write_gif(fr, GIF + 'D2_part2_topic9_ten.gif', 7, 48, dither='none', hold_last=14)


STEER = lambda c, x, y, u, L=70, col=ACT: c.arrow(x, y, x - L * math.sin(u * 0.35), y - L * math.cos(u * 0.35), col, 9, 24)  # arrow: where the steering leads

# FIGURE D2_part2_topic3_neighbours.png
#        D2, part 2 "What does the copy do with a new picture?" | topic D2.3 Copying a teacher
#        only this one: python3 D2/D2_part2_animations_2d.py neighbours
if do('neighbours'):
    O, A = F1['lap'][1], F1['lap'][2]
    q = F1['copy'][47]  # the drive of the film 'leave', first picture after the second push
    t = 100
    o = q[1][t]
    d = ((O - o) ** 2).sum(1)
    near = np.argsort(d)[:3]
    m = A[near].mean()
    print('neighbours', near, A[near].round(2), 'average', m.round(2), 'teacher', q[2][t].round(2))
    c = Cv(W, 660)
    c.rrect(1, 1, W - 2, 176, 18, fill=LT)
    c.text(28, 52, 'New picture', 34, INK, True)
    c.text(28, 92, 'what now?', 30, GRY)
    strip(c, 330, 34, 640, 100, o[::-1])
    c.rrect(1, 196, W - 2, 340, 18, fill=LT)
    c.text(28, 250, 'Memory', 34, INK, True)
    c.text(28, 290, 'the three', 30, GRY)
    c.text(28, 326, 'most similar', 30, GRY)
    c.text(28, 362, 'of 448', 30, GRY)
    for i, k in enumerate(near):
        y = 218 + i * 104
        strip(c, 330, y, 640, 78, O[k][::-1])
        STEER(c, 1050, y + 76, A[k], 70, SENSE)
        c.text(1216, y + 52, f'{A[k]:+.1f}'.replace('-', '−'), 34, SENSE, True, 'r')
    c.text(28, 610, 'Answer: the average of the three', 34, INK, True)
    STEER(c, 1050, 646, m, 74, ACT)
    c.text(1216, 616, f'{m:+.1f}'.replace('-', '−'), 38, ACT, True, 'r')
    cv2.imwrite(AS + 'D2_part2_topic3_neighbours.png', c.arr()[..., ::-1])

# FIGURE D2_part2_topic3_ways.png
#        D2, part 2 "Two ways to show the way back" | topic D2.3 Copying a teacher
#        only this one: python3 D2/D2_part2_animations_2d.py ways
if do('ways'):
    c = Cv(1860, 560)
    a0, a1 = 0, 100  # a part of the lap
    for i, (t, col) in enumerate((('A perfect lap', SENSE), ('A disturbed lap', SENSE), ('The copy drives, the teacher comments', ACT))):
        x = i * 630
        c.rrect(x + 1, 1, 598, 558, 18, fill=GRS)
        c.c.save()
        c.c.rectangle(x + 1, 1, 598, 558)
        c.c.clip()
        sc = 285
        ox, oy = x + 560 - 2.72 * sc, 470
        roadpic(c, ox, oy, sc)
        X = lambda p, ox=ox: (ox + p[0] * sc, oy - p[1] * sc)
        if i < 2:
            D = F1['lap'][0] if i == 0 else F1['wob'][0]
            c.line([X(p) for p in D[a0:a1, :2]], col, 8)
            p = D[a1 - 1]
            car(c, *X(p), p[2], 62, col)
        else:
            tr, o = F1['copy'][0][0], F1['copy'][0][3]
            n = min(len(tr), a1)
            c.line([X(p) for p in tr[:n, :2]], col, 8)
            for k in range(4, n - 5, 8):
                p = tr[k]
                u = RD.teacher(p[0], p[1], p[2], RD.NEAR, RD.CX, RD.CY)
                h = p[2] + u * 0.30
                e = X(p)
                c.arrow(*e, e[0] + 62 * math.cos(h), e[1] - 62 * math.sin(h), SENSE, 6, 18)
            car(c, *X(tr[n - 1]), tr[n - 1][2], 62, col)
        c.c.restore()
    cv2.imwrite(AS + 'D2_part2_topic3_ways.png', c.arr()[..., ::-1])


def lamp(c, x, y, on, r=46):
    if on:
        c.circ(x, y, r + 14, fill=(1.0, 0.80, 0.62))
    c.circ(x, y, r, fill=(0.89, 0.25, 0.16) if on else (0.78, 0.81, 0.84), stroke=INK, w=4)
    c.text(x, y + 14, 'BRAKE', 25, WHITE if on else GRY, True, 'c')


# FIGURE D2_part2_topic3_brake.gif
#        D2, part 2 "Right action, wrong reason" | topic D2.3 Copying a teacher
#        only this one: python3 D2/D2_part2_animations_2d.py brake
if do('brake'):
    fr = []
    N = 44
    for k in range(N):
        c = Cv(W, H)
        for x, t, s2, teacher in ((0, 'The teacher drives', 'looks at the traffic light', True), (630, 'The copy drives', 'looks at the lamp in the car', False)):
            c.rrect(x + 1, 1, 608, H - 2, 18, fill=GRS)
            c.rrect(x + 370, 1, 180, H - 2, 0, fill=RO)
            for q in range(6):
                c.rrect(x + 455, 20 + q * 112, 10, 56, 0, fill=WHITE)
            c.rrect(x + 370, 210, 180, 16, 0, fill=WHITE)  # stop line
            c.rrect(x + 560, 120, 40, 104, 10, fill=INK)  # traffic light
            for q, col in enumerate(((0.89, 0.25, 0.16), (0.35, 0.33, 0.20), (0.16, 0.32, 0.22))):
                c.circ(x + 580, 138 + q * 34, 14, fill=col)
            u = min(1, k / (N - 13))
            if teacher:
                y = 560 - 270 * (1 - (1 - u) ** 2)
                on = u > 0.12
            else:
                y = 560 - 440 * u
                on = False
            car(c, x + 460, y, math.pi / 2, 74, SENSE if teacher else ACT)
            c.text(x + 24, 50, t, 35, INK, True)
            c.text(x + 24, 88, s2, 29, INK)
            c.rrect(x + 24, 430, 190, 186, 14, fill=WHITE)
            lamp(c, x + 119, 508, on)
            c.text(x + 119, 598, 'lamp on' if on else 'lamp off', 29, INK, False, 'c')
            if teacher and u >= 1:
                c.text(x + 24, 270, 'stops', 40, GRN, True)
            if not teacher and u > 0.75:
                c.text(x + 24, 230, 'lamp off:', 36, ACT, True)
                c.text(x + 24, 274, 'no reason', 36, ACT, True)
                c.text(x + 24, 318, 'to brake', 36, ACT, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part2_topic3_brake.gif', 9, 64, dither='none', hold_last=14)

# FIGURE D2_part2_topic4_heads.png
#        D2, part 2 "Three kinds of answers" | topic D2.4 Copying movements of hands
#        only this one: python3 D2/D2_part2_animations_2d.py heads
if do('heads'):
    c = Cv(1860, 600)
    rng = np.random.default_rng(3)
    for i, t in enumerate(('One number', 'Points for each box', 'From noise to an answer')):
        x = i * 630
        c.rrect(x + 1, 1, 598, 598, 18, fill=LT)
        c.text(x + 299, 52, t, 38, INK, True, 'c')
        X = lambda v: x + 299 + v * 230
        base = 500
        c.line([(x + 40, base), (x + 558, base)], GRY, 4)
        for v, s in ((-0.62, 'left'), (0.62, 'right')):
            c.text(X(v), base + 46, s, 32, GRY, False, 'c')
        c.circ(X(0), base - 3, 58, fill=(0.24, 0.50, 0.27), a=0.9)
        c.text(X(0), base + 40, 'tree', 32, WHITE, True, 'c')
        if i == 0:
            c.arrow(X(0), 150, X(0), base - 74, ACT, 12, 32)
            c.text(X(0) + 26, 200, 'the average', 34, ACT, True)
        elif i == 1:
            p = np.array([1, 4, 26, 12, 3, 1, 1, 3, 14, 30, 4, 1])
            for j, v in enumerate(p):
                a = X(-1.05 + j * 2.1 / 11)
                c.rrect(a - 18, base - 66 - v * 8 if False else base - 8 - v * 9.5, 36, v * 9.5 + 4, 5, fill=THINK if v > 11 else (0.70, 0.68, 0.87))
            c.text(X(0), 118, 'draw one box', 34, THINK, True, 'c')
        else:
            z = rng.normal(0, 0.62, 26)
            for v in z:
                e = 0.62 * (1 if v > 0 else -1) + rng.normal(0, 0.05)
                c.line([(X(np.clip(v, -1.15, 1.15)), 160), (X(e), base - 26)], THINK if v > 0 else AMB, 3, 0.8)
                c.circ(X(np.clip(v, -1.15, 1.15)), 160, 7, fill=GRY)
                c.circ(X(e), base - 26, 10, fill=THINK if v > 0 else AMB)
            c.text(X(0), 118, 'noise', 34, GRY, True, 'c')
    cv2.imwrite(AS + 'D2_part2_topic4_heads.png', c.arr()[..., ::-1])


def two_link(c, o, a, b, L, col, w=26, al=1.0):
    p = (o[0] + L * math.cos(a), o[1] - L * math.sin(a))
    q = (p[0] + L * 0.9 * math.cos(b), p[1] - L * 0.9 * math.sin(b))
    c.line([o, p], col, w, al)
    c.line([p, q], col, w * 0.8, al)
    for z, r in ((o, 20), (p, 16)):
        c.circ(*z, r, fill=INK, a=al)
    c.circ(*q, 13, fill=INK, a=al)
    return q


def reach(o, t, L):  # angles of the two links so that the tip is at t
    dx, dy = t[0] - o[0], o[1] - t[1]
    r = math.hypot(dx, dy)
    l1, l2 = L, 0.9 * L
    assert abs(l1 - l2) <= r <= l1 + l2, 'the arm cannot reach this point'
    k = max(-1, min(1, (l1 * l1 + r * r - l2 * l2) / (2 * l1 * r)))
    a = math.atan2(dy, dx) + math.acos(k)
    p = (o[0] + l1 * math.cos(a), o[1] - l1 * math.sin(a))
    return a, math.atan2(p[1] - t[1], t[0] - p[0])


# FIGURE D2_part2_topic5_leader.gif
#        D2, part 2 "Store what the person wanted" | topic D2.5 Collecting examples
#        only this one: python3 D2/D2_part2_animations_2d.py leader
if do('leader'):
    fr = []
    N = 40
    L = 205  # links of 205 and 185: reach 390, the farthest point is 373 away
    for k in range(N):
        u = 0.5 - 0.5 * math.cos(math.pi * min(1, k / 26))
        c = Cv(W, H)
        panel(c, 0, 610, H, 'Leader arm', 'a hand moves it: what the person wants')
        panel(c, 630, 610, H, 'Follower arm', 'a wall stops it: what the arm does')
        want = 280 + 170 * u  # always within reach of the arm: the tips are really where the text says
        real = min(want, 280 + 170 * 0.62)
        for x, tx, col in ((0, want, SENSE), (630, real, ACT)):
            o = (x + 130, 520)
            c.line([(x + 40, 545), (x + 570, 545)], GRY, 6)
            two_link(c, o, *reach(o, (x + tx, 330), L), L, col)
        c.rrect(630 + 280 + 170 * 0.62 + 14, 190, 40, 352, 0, fill=(0.62, 0.66, 0.70))
        g = want - real
        if g > 2:
            c.line([(630 + want, 200), (630 + want, 470)], SENSE, 5, dash=[12, 9])
            c.arrow(630 + real, 250, 630 + want, 250, INK, 6, 18)
            c.text(630 + real - 12, 262, 'the difference', 30, INK, True, 'r')
            c.text(630 + real - 12, 296, 'makes the push', 30, INK, True, 'r')
        c.text(24, 606, f'wanted: {want / 10 - 28:.0f} cm', 34, SENSE, True)
        c.text(654, 606, f'reached: {real / 10 - 28:.0f} cm', 34, ACT, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part2_topic5_leader.gif', 9, 64, dither='none', hold_last=14)

# FIGURE D2_part2_topic5_idle.gif
#        D2, part 2 "The first second can stop the robot" | topic D2.5 Collecting examples
#        only this one: python3 D2/D2_part2_animations_2d.py idle
if do('idle'):
    fr = []

    def scene(c, x, y, w, h, t, col=INK):  # hand comes down to a ball: t 0..1
        c.rrect(x, y, w, h, 8, fill=WHITE, stroke=LINE, lw=3)
        c.line([(x + 6, y + h - 14), (x + w - 6, y + h - 14)], GRY, 4)
        c.circ(x + w * 0.70, y + h - 14 - w * 0.09, w * 0.09, fill=GRN)
        hx, hy = x + w * (0.22 + 0.48 * t), y + h * (0.22 + 0.36 * t)
        c.line([(hx, y + 6), (hx, hy)], col, w * 0.06)
        for d in (-1, 1):
            c.line([(hx + d * w * 0.10, hy + w * 0.13), (hx + d * w * 0.10, hy), (hx, hy)], col, w * 0.045)

    for k in range(36):
        c = Cv(W, H)
        panel(c, 0, W, 300, 'The recording', 'one picture for every third of a second')
        for i in range(8):
            t = 0 if i < 3 else (i - 3) / 4
            scene(c, 24 + i * 150, 104, 140, 130, t, ACT if i < 3 else SENSE)
        c.line([(24, 252), (464, 252)], ACT, 6)
        c.text(24, 286, 'nothing happens: “stand still”', 30, ACT, True)
        c.text(480, 286, 'the movement', 30, SENSE, True)
        panel(c, 0, W, 320, 'The robot', '', y=320)
        n = k // 4
        scene(c, 24, 392, 220, 204, 0, INK)
        c.arrow(270, 494, 400, 494, INK, 7, 24)
        c.text(425, 470, 'This picture? The answer', 34, INK)
        c.text(425, 512, 'was: stand still.', 34, INK, True)
        c.arrow(840, 494, 960, 494, INK, 7, 24)
        c.text(990, 470, 'the same', 34, INK)
        c.text(990, 512, 'picture again', 34, INK, True)
        c.text(990, 590, f'{k / 3 + 1:.0f} s', 54, ACT, True)
        c.text(425, 590, 'waiting for', 34, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part2_topic5_idle.gif', 6, 48, dither='none', hold_last=6)


def field(c, x, y, mud, goal, s=56):  # a world of 9 x 9 fields; row 0 is at the bottom
    P = lambda p: (x + (p[1] + 0.5) * s, y + (8.5 - p[0]) * s)
    for a in range(9):
        for b in range(9):
            c.rrect(x + b * s, y + (8 - a) * s, s - 3, s - 3, 5, fill=(0.62, 0.47, 0.34) if mud[a, b] else (0.80, 0.87, 0.74))
    gx, gy = P(goal)
    c.line([(gx - 8, gy + 22), (gx - 8, gy - 22)], INK, 5)
    poly(c, [(gx - 8, gy - 22), (gx + 20, gy - 12), (gx - 8, gy - 2)], INK)
    return P


# FIGURE D2_part2_G16_wish.png
#        D2, part 2 "D2.G16 From movements to a wish" | Go deeper
#        only this one: python3 D2/D2_part2_animations_2d.py wish
if do('wish'):
    E = pickle.load(open(R2 + 'intermediate/wish.pkl', 'rb'))
    c = Cv(1180, 640)
    for x, t in ((0, 'What the teacher shows'), (610, 'A new world')):
        c.rrect(x + 1, 1, 568, 638, 18, fill=LT)
        c.text(x + 28, 50, t, 34, INK, True)
    P = field(c, 32, 74, E['mud'], E['goal'])
    for q, w in enumerate(E['walks']):
        d = (q - 3.5) * 2.6
        c.line([(P(p)[0] + d, P(p)[1] + d) for p in w], SENSE, 5, 0.85)
        c.circ(P(w[0])[0] + d, P(w[0])[1] + d, 9, fill=SENSE)
    P = field(c, 642, 74, E['mud2'], E['goal2'])
    for (k, col, d) in (('copy of the view', ACT, 6), ('wish', THINK, -6)):
        w = E['res'][k][0]
        w = w[: 14] if w[-1] != E['goal2'] else w
        c.line([(P(p)[0] + d, P(p)[1] + d) for p in w], col, 8)
        c.circ(P(w[0])[0] + d, P(w[0])[1] + d, 12, fill=col)
    c.text(28, 618, 'eight of 20 walks', 30, SENSE, True)
    c.text(638, 618, 'the copy', 30, ACT, True)
    c.text(860, 618, 'the plan with the wish', 30, THINK, True)
    cv2.imwrite(AS + 'D2_part2_G16_wish.png', c.arr()[..., ::-1])

# FIGURE D2_part2_G18_noise.png
#        D2, part 2 "D2.G18 Diffusion policy in detail" | Go deeper
#        only this one: python3 D2/D2_part2_animations_2d.py noise
if do('noise'):
    s0, y0 = F2['demos']
    be = np.linspace(1e-3, 0.18, 50)
    al = np.cumprod(1 - be)
    rng = np.random.default_rng(4)
    e = rng.normal(0, 1, (12, 16))
    c = Cv(1860, 420)
    for i, k in enumerate((None, 5, 15, 49)):
        x = i * 468
        a = 1.0 if k is None else al[k]
        c.rrect(x + 1, 1, 454, 418, 18, fill=LT)
        c.text(x + 22, 44, ['the teacher', 'step 6', 'step 16', 'step 50'][i], 34, INK, True)
        c.text(x + 434, 44, f'{100 * math.sqrt(a):.0f}% movement', 30, GRY, False, 'r')
        tree(c, x + 227, 240, 40)
        for j in range(12):
            y = (math.sqrt(a) * y0[j] * 2 + math.sqrt(1 - a) * e[j]) / 2
            path(c, np.clip(y, -1.25, 1.25), x + 30, 240, 394, 130, THINK if y0[j][8] > 0 else ACT, 4, 0.8)
    print('part of the movement that is left', [round(math.sqrt(al[k]), 3) for k in (0, 5, 15, 25, 49)])
    cv2.imwrite(AS + 'D2_part2_G18_noise.png', c.arr()[..., ::-1])
