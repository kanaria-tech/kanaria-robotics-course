import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

do = do_(sys.argv[1:])
DW = (0.80, 0.86, 0.90)
MUT = (0.36, 0.45, 0.53)
S = 760


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def glow(c, x, y, r, col, k=3):
    [c.circ(x, y, r * (1 + 0.55 * i), fill=col, a=0.13) for i in range(k, 0, -1)]
    c.circ(x, y, r, fill=col)


# FIGURE C6_part1_slide05_topic1_opener.gif
#        C6, part 1, slide 5 "Who thinks slowly, and who thinks fast?" | topic C6.1 Architectures
#        only this one: python3 C6/C6_shared_opener_animations_part1_and_recordings.py o1
if do('o1'):
    N = 72
    fr = []
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        o = (S / 2, S / 2)
        for R, n, col, w in ((318, 1, THINK, 16), (222, 3, SENSE, 13), (130, 9, ACT, 10)):
            c.circ(*o, R, stroke=MUT, w=3, a=0.6)
            a = -pi / 2 + 2 * pi * n * u
            L = 0.9 if n < 9 else 1.5
            for j in range(22):
                q = a - L * j / 22
                q2 = a - L * (j + 1.2) / 22
                k_ = c.c
                k_.new_sub_path()
                k_.arc(o[0], o[1], R, q2, q)
                c.col(mix(col, (1, 1, 1), 0.15), (1 - j / 22) ** 1.4)
                k_.set_line_width(w)
                k_.stroke()
            glow(c, o[0] + R * c_(a), o[1] + R * s_(a), w * 1.05, mix(col, (1, 1, 1), 0.35))
        c.bot(*o, -pi / 2, 58, body=DW)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C6_part1_slide05_topic1_opener.gif', 18, 96, dither='none')

# FIGURE C6_part1_slide14_topic2_opener.gif
#        C6, part 1, slide 14 "How do you write down behaviour?" | topic C6.2 State machines and behaviour trees
#        only this one: python3 C6/C6_shared_opener_animations_part1_and_recordings.py o2
if do('o2'):
    P = {
        'r': (380, 110),
        'a': (170, 280),
        'b': (380, 280),
        'c': (590, 280),
        'a1': (90, 460),
        'a2': (250, 460),
        'c1': (510, 460),
        'c2': (670, 460),
        'd1': (430, 630),
        'd2': (590, 630),
    }
    E = [('r', 'a'), ('r', 'b'), ('r', 'c'), ('a', 'a1'), ('a', 'a2'), ('c', 'c1'), ('c', 'c2'), ('c1', 'd1'), ('c1', 'd2')]
    paths = [
        ['r', 'a', 'a1', 'a', 'a2', 'a', 'r', 'b', 'r'],
        ['r', 'a', 'a1', 'a', 'r', 'b', 'r'],
        ['r', 'a', 'a1', 'a', 'r', 'b', 'r', 'c', 'c1', 'd1', 'c1', 'c', 'r'],
        ['r', 'a', 'a1', 'a', 'r', 'b', 'r', 'c', 'c1', 'd1', 'c1', 'd2', 'c1', 'c', 'c2', 'c', 'r'],
    ]
    sts = [{'a1': 0, 'a2': 2, 'b': 2}, {'a1': 1, 'b': 2}, {'a1': 1, 'b': 1, 'd1': 2}, {'a1': 1, 'b': 1, 'd1': 0, 'c2': 2}]
    COL = [(0.86, 0.32, 0.27), (0.25, 0.72, 0.45), ACT]
    fr = []
    for p, st in zip(paths, sts):
        lit = {}
        for i in range(len(p) - 1):
            for v in range(3):
                c = Cv(S, S, DK)
                [c.line([P[a], P[b]], MUT, 5) for a, b in E]
                if p[i] in st:
                    lit[p[i]] = st[p[i]]
                for n, q in P.items():
                    if n in lit:
                        glow(c, *q, 24, COL[lit[n]])
                    else:
                        c.circ(*q, 24, fill=DK, stroke=DW if n in ('r', 'a', 'c', 'c1') else MUT, w=5)
                a, b = P[p[i]], P[p[i + 1]]
                u = ease(v / 3) if 'ease' in globals() else v / 3
                glow(c, a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, 13, (1, 0.93, 0.75))
                fr.append(c.arr())
    print(len(fr))
    fr = fr[-3:] + fr[:-3]
    write_gif(fr, GIF + 'C6_part1_slide14_topic2_opener.gif', 20, 96, dither='none')

# FIGURE C6_part1_slide25_topic3_opener.gif
#        C6, part 1, slide 25 "How old is a decision?" | topic C6.3 One reading on its way
#        only this one: python3 C6/C6_shared_opener_animations_part1_and_recordings.py o3
if do('o3'):
    N = 96
    fr = []
    gx = [130, 290, 450, 610]
    per = [4, 3, 6, 8]
    ph = [0.1, 0.45, 0.3, 0.7]
    # each gate opens for a short moment; the packet waits until its gate opens
    op = lambda i, t: ((t * per[i] / N * 1.0 + ph[i]) % 1) < 0.28
    pk = []
    y0 = [200, 380, 560]
    for j, t0 in enumerate((0, 31, 63)):
        x = 30.0
        tr = {}
        t = t0
        while x < 740 and t < t0 + 200:
            nx = x + 15
            g = [i for i in range(4) if x < gx[i] - 26 <= nx]
            if g and not op(g[0], t % N):
                nx = x
            x = nx
            tr.setdefault(t % N, []).append(x)
            t += 1
        pk.append(tr)
    for k in range(N):
        c = Cv(S, S, DK)
        for y in y0:
            c.line([(30, y), (730, y)], (0.22, 0.30, 0.36), 4)
        for i, x in enumerate(gx):
            o = op(i, k)
            col = (0.25, 0.72, 0.45) if o else MUT
            for y in y0:
                d = 46 if o else 6
                c.line([(x, y - 66), (x, y - d)], col, 10)
                c.line([(x, y + 66), (x, y + d)], col, 10)
            u = (k * per[i] / N + ph[i]) % 1
            c.circ(x, 90, 24, stroke=MUT, w=4)
            c.line([(x, 90), (x + 19 * c_(-pi / 2 + 2 * pi * u), 90 + 19 * s_(-pi / 2 + 2 * pi * u))], DW, 4)
        for j, y in enumerate(y0):
            [glow(c, x, y, 13, (1, 0.86, 0.55)) for x in pk[j].get(k, [])]
        fr.append(c.arr())
    write_gif(fr, GIF + 'C6_part1_slide25_topic3_opener.gif', 18, 96, dither='none')

# FIGURE C6_part1_slide33_topic7_opener.gif
#        C6, part 1, slide 33 "What if something breaks?" | topic C6.7 Faults and recovery
#        only this one: python3 C6/C6_shared_opener_animations_part1_and_recordings.py o7
if do('o7'):
    N = 100
    fr = []

    def beat(p):
        return 95 * math.exp(-(((p - 0.5) / 0.035) ** 2)) - 38 * math.exp(-(((p - 0.58) / 0.04) ** 2)) + 16 * math.exp(-(((p - 0.32) / 0.06) ** 2))

    def sig(t):
        p = (t / 20) % 1
        alive = not (42 < t < 76)
        return beat(p) if alive else 0

    for k in range(N):
        c = Cv(S, S, DK)
        dead = 46 < k < 78
        col = ACT if dead else (0.16, 0.74, 0.74)
        c.bot(380, 250, -pi / 2, 112, body=DW, eye=ACT if dead else SENSE)
        if dead:
            a = 0.35 + 0.45 * (k % 8 < 4)
            c.circ(380, 250, 150, stroke=ACT, w=8, a=a)
        pts = [(60 + 640 * i / 160, 560 - sig((k - (160 - i) * 0.42) % N)) for i in range(161)]
        c.line(pts, col, 7)
        glow(c, *pts[-1], 11, mix(col, (1, 1, 1), 0.3))
        fr.append(c.arr())
    write_gif(fr, GIF + 'C6_part1_slide33_topic7_opener.gif', 16, 96, dither='none')


def text2(im, t1, t2, col):
    h, w = im.shape[:2]
    c = Cv(w, h + 96)
    c.text(20, 42, t1, 34, INK, True)
    c.text(20, 80, t2, 31, col, True)
    a = c.arr().copy()
    a[96:] = im
    return a


# FIGURE C6_part1_slide41_simulation_sim1.gif
#        C6, part 1, slide 41 "This week: room service with obstacles" | This week in simulation | book: Figure 24.13 (page 375)
#        only this one: python3 C6/C6_shared_opener_animations_part1_and_recordings.py sim1
if do('sim1'):
    fs = [f'C6/rec1/{i:03d}.jpg' for i in range(85)] + [f'C6/rec1b/{i:03d}.jpg' for i in range(3, 37)]
    fr = []
    ev = [
        (0, 'drives to 201', 'INK'),
        (1.8, 'the laser is silent: drives slowly', 'THINK'),
        (4.7, 'touches the cleaning cart: plan B, the long way', 'ACT'),
        (23.5, 'the battery is low: the guard sends the robot home', 'AMB'),
        (35.6, 'charges', 'GRN'),
        (44.7, 'back to work, on the long way', 'INK'),
        (86.4, '201: knocks, hands over', 'GRN'),
        (89.6, 'drives to 202', 'INK'),
        (95.2, '202: knocks, nobody opens', 'ACT'),
        (105.4, '202: leaves a note. Drives to 203', 'THINK'),
        (110.2, '203: knocks, hands over', 'GRN'),
        (113.4, 'drives home, on the long way', 'INK'),
        (149.5, 'home again, and nobody had to help', 'GRN'),
    ]
    for i, f in enumerate(fs):
        t = 1.28 * (i + 1)
        im = cv2.imread(f)[..., ::-1]
        im = cv2.resize(im[256:781, 140:1460], (1240, 493), interpolation=cv2.INTER_AREA)
        e = [q for q in ev if q[0] <= t][-1]
        fr.append(text2(im, 'All four faults on one evening', e[1], globals()[e[2]] if e[2] != 'AMB' else (0.72, 0.45, 0.05)))
    fr = fr[:22:2] + fr[22:28:2] + fr[28:35:3] + fr[35:66:3] + fr[66:88] + fr[88::2]
    print(len(fr))
    write_gif(fr, GIF + 'C6_part1_slide41_simulation_sim1.gif', 9, 96, dither='none', hold_last=16)

# FIGURE C6_part2_slide36_simulation_sim2.gif
#        C6, part 2, slide 36 "This week: tea time" | This week in simulation | book: Figure 25.12 (page 389)
#        only this one: python3 C6/C6_shared_opener_animations_part1_and_recordings.py sim2
if do('sim2'):
    fr = []
    import re

    sys.path.insert(0, (ROOT + '/webots_exercises/C6_2_tea_time/controllers/kitchen'))
    import domain, planner

    G = ['teabag in cup', 'hot water in cup', 'cupboard closed', 'kettle at stove']
    st, _ = planner.plan(domain.start(), G, domain.actions())
    names = [a.name for a in st]
    print(len(names))
    for fn in [f'C6/rec2/{i:03d}.jpg' for i in range(113)] + [f'C6/rec2b/{i:03d}.jpg' for i in range(7, 22)]:
        im = cv2.imread(fn)[..., ::-1]
        b = im[30:240, 8:380]
        # which row is orange (the action of now)
        o = abs(b.astype(int) - np.array([228, 87, 46])).sum(-1) < 90
        ys, xs = np.where(o)
        n = None
        if len(ys):
            n = int(round((np.median(ys) - 9) / 14)) + (13 if np.median(xs) > 185 else 0)
        im = cv2.resize(im[252:781, 170:1430], (1240, 520), interpolation=cv2.INTER_AREA)
        fr.append((n, im))
    last = 0
    out = []
    for n, im in fr:
        if n is not None:
            last = max(last, min(n, 22))
        out.append(text2(im, 'Goal: tea in the cup, cupboard closed, kettle at the stove', f'step {last+1} of 23: {names[last]}', ACT))
    out[-1] = text2(fr[-1][1], 'Goal: tea in the cup, cupboard closed, kettle at the stove', 'goal reached after 23 steps', GRN)
    write_gif(out, GIF + 'C6_part2_slide36_simulation_sim2.gif', 9, 128, dither='none', hold_last=14)
