import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import C6_part1_latency_simulation as la, random

do = do_(sys.argv[1:])


def robot(c, x, y, r=17, th=0, col=INK, eye=ACT):
    c.circ(x, y, r, fill=col)
    c.circ(x + r * 0.42 * c_(th), y + r * 0.42 * s_(th), r * 0.36, fill=eye)


def pers(c, x, y, r=15, col=AMB):
    c.circ(x, y, r, fill=col)
    c.circ(x, y, r * 0.55, fill=INK)


# FIGURE C6_part1_slide26_topic3_react.gif
#        C6, part 1, slide 26 "A guest, five programs, 330 milliseconds" | topic C6.3 One reading on its way | book: Figure 24.8 (page 369)
#        only this one: python3 C6/C6_part1_animations_reaction_time_and_fault_ladder.py react
if do('react'):
    # choose a moment that is close to the mean + a bit of bad luck
    r = random.Random(1)
    best = None
    for q in range(4000):
        T_, w, k = la.one(random.Random(q))
        if best is None or abs(T_ - 330) < abs(best[0] - 330):
            best = (T_, w, k, q)
    T0, w, ks, q = best
    print('reading', q, T0, w, [(n, round(a), round(b), round(c)) for n, a, b, c in ks])
    v = 1.0
    dec = 2.0
    D0 = 1.0
    dist = lambda t: (
        v * t
        if t < T0 / 1000
        else v * T0 / 1000 + v * (t - T0 / 1000) - dec / 2 * (t - T0 / 1000) ** 2 if t < T0 / 1000 + v / dec else v * T0 / 1000 + v * v / 2 / dec
    )
    Tend = T0 / 1000 + v / dec
    stop = dist(9)
    print('stops after %.2f m, %.2f m before the guest' % (stop, D0 - stop))
    W, H = 1240, 660
    sc = 640.0
    fr = []
    names = ['laser', 'map', 'path follower', 'wheels', 'motor']
    sub = ['every 100 ms', 'every 200 ms', 'every 50 ms', 'every 10 ms', 'needs 50 ms']

    def draw(t):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        ms = t * 1000
        c.text(24, 46, 'A guest steps out of the door', 34, INK, True)
        c.text(1216, 46, f'{ms:.0f} ms', 38, GRY, True, 'r')
        c.text(24, 82, 'slow motion, robot at 1 m/s', 28, GRY)
        c.rrect(24, 120, 1192, 190, 6, fill=WHITE)
        c.line([(24, 120), (24 + 930, 120)], INK, 8)
        c.line([(1100, 120), (1216, 120)], INK, 8)
        c.line([(24, 310), (1216, 310)], INK, 8)
        x0 = 150
        X = lambda d: x0 + d * sc
        gx = X(D0) + 75
        u = min(1, 0.15 + t / 0.35)
        pers(c, gx + 70, 120 + 100 * u, 34)
        d = dist(t)
        on = t * 1000 >= T0
        c.line([(X(0), 215), (X(d), 215)], ACT if on else SENSE, 8, 0.5)
        robot(c, X(d), 215, 42, 0, INK, ACT if on else SENSE)
        c.text(X(0) - 20, 292, f'driven {d*100:.0f} cm', 30, ACT if on else INK, True)
        x = 24
        bw = 232
        for i, (n, a, b, e) in enumerate(ks):
            X1 = 24 + i * (bw + 8)
            st = 'wait' if a <= ms < b else ('work' if b <= ms < e or (i == 4 and a <= ms < e) else ('done' if ms >= e else 'no'))
            col = {'wait': AMB, 'work': SENSE, 'done': GRN, 'no': WHITE}[st]
            c.rrect(X1, 360, bw, 120, 12, fill=col if st != 'no' else WHITE, stroke=LINE, lw=3)
            fg = WHITE if st in ('work', 'done') else INK if st == 'wait' else GRY
            c.text(X1 + bw / 2, 408, names[i], 34, fg, True, 'c')
            c.text(X1 + bw / 2, 450, sub[i], 28, fg, False, 'c')
            if ms >= a:
                wt = min(ms, b) - a
                wk = max(0, min(ms, e) - b)
                c.text(X1 + bw / 2, 520, (f'waits {wt:.0f} ms' if i < 4 else ''), 30, (0.72, 0.45, 0.05), True, 'c')
                c.text(X1 + bw / 2, 556, f'works {wk:.0f} ms' if ms >= b else '', 30, SENSE, True, 'c')
        c.text(
            24,
            628,
            (
                ('the news waits in front of a door' if any(a <= ms < b for n, a, b, e in ks) else 'a program works on the news')
                if ms < T0
                else (
                    f'the brake pulls after {T0:.0f} ms and {T0/10:.0f} cm'
                    if t < Tend - 1e-6
                    else f'stops after {stop*100:.0f} cm, {T0/10:.0f} cm of them before the brake pulled'
                )
            ),
            34,
            ACT if ms >= T0 else INK,
            True,
        )
        return c.arr()

    n = 96
    fr = [draw(Tend * k / n) for k in range(n + 1)]
    write_gif(fr, GIF + 'C6_part1_slide26_topic3_react.gif', 13, 64, dither='none', hold_last=28)

# FIGURE C6_part1_slide36_topic7_ladder.gif
#        C6, part 1, slide 36 "The ladder: small remedies first" | topic C6.7 Faults and recovery | book: Figure 24.12 (page 373)
#        only this one: python3 C6/C6_part1_animations_reaction_time_and_fault_ladder.py ladder
if do('ladder'):
    W, H = 1240, 640
    RU = ['clear the map, look again', 'turn on the spot', 'wait 5 seconds', 'back up, try another way', 'call a person']
    fr = []

    # corridor map: ring of two ways between A (left) and B (right)
    def base(c, title):
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.text(24, 46, title, 34, INK, True)
        c.line([(80, 200), (680, 200), (680, 470), (80, 470)], WHITE, 86, close=True)
        c.circ(680, 200, 30, stroke=GRN, w=6)
        c.text(680, 130, 'goal', 30, GRN, True, 'c')

    def rungs(c, at, ok, failed):
        c.text(770, 150, 'The ladder', 34, INK, True)
        for i, t in enumerate(RU):
            y = 180 + i * 78
            on = i == at
            col = (GRN if ok else ACT) if on else WHITE
            c.rrect(770, y, 446, 62, 10, fill=col, stroke=LINE if not on else col, lw=3)
            c.text(792, y + 41, f'{i+1}  {t}', 31, WHITE if on else (GRY if i not in failed else (0.70, 0.75, 0.79)), True)
            if i in failed and not on:
                c.line([(830, y + 31), (1190, y + 31)], GRY, 3)

    def f(title, x, y, th, ghost, boxx, at, ok, failed, msg, plan=None, col=INK, q=None):
        c = Cv(W, H)
        base(c, title)
        if plan:
            c.line(plan, THINK, 5, 0.7, dash=[12, 12])
        if ghost:
            c.rrect(370, 164, 60, 72, 8, fill=ACT, a=0.35)
            c.text(400, 210, '?', 40, ACT, True, 'c')
        if boxx:
            c.rrect(370, 160, 62, 80, 6, fill=(0.62, 0.42, 0.22))
            c.line([(370, 200), (432, 200)], (0.45, 0.30, 0.15), 4)
        if q:
            pers(c, *q, 20)
        robot(c, x, y, 27, th, INK, SENSE)
        rungs(c, at, ok, failed)
        c.text(24, 610, msg, 33, col, True)
        return c.arr()

    P1 = [(120, 200), (680, 200)]
    P2 = [(290, 200), (80, 200), (80, 470), (680, 470), (680, 200)]
    t1 = 'Case 1: the map remembers a person who has left'
    t2 = 'Case 2: somebody left a box in the corridor'
    for k in range(12):
        u = k / 11
        fr.append(
            f(t1, 120 + 190 * u, 200, 0, k > 3, False, -1, 0, (), 'drives', P1, q=(400, 200 + (-u) * 0) if k < 4 else (400 + 0, 200 - 0) if k < 4 else None)
        )
    fr += [f(t1, 310, 200, 0, True, False, -1, 0, (), 'no way: something is in the map')] * 7
    fr += [f(t1, 310, 200, 0, False, False, 0, 1, (), 'map cleared, new scan: the way is free', P1, GRN)] * 9
    for k in range(9):
        fr.append(f(t1, 310 + 370 * (k + 1) / 9, 200, 0, False, False, 0, 1, (), 'solved on the first rung', P1, GRN))
    fr += [fr[-1]] * 6
    for k in range(10):
        fr.append(f(t2, 120 + 190 * k / 9, 200, 0, False, True, -1, 0, (), 'drives', P1))
    fr += [f(t2, 310, 200, 0, False, True, -1, 0, (), 'no way')] * 5
    fr += [f(t2, 310, 200, 0, False, True, 0, 0, (), 'map cleared: the box is still there', col=ACT)] * 8
    fr += [f(t2, 310, 200, 2 * pi * k / 11, False, True, 1, 0, (0,), 'looks around: the box is still there', col=ACT) for k in range(12)]
    fr += [f(t2, 310, 200, 0, False, True, 2, 0, (0, 1), f'waits {k//2+1} s, perhaps somebody takes it away', col=ACT) for k in range(10)]
    L = [math.dist(a, b) for a, b in zip(P2, P2[1:])]
    S = sum(L)
    for k in range(26):
        s = S * (k + 1) / 26
        for (a, b), l in zip(zip(P2, P2[1:]), L):
            if s <= l + 1e-6:
                break
            s -= l
        x, y = a[0] + (b[0] - a[0]) * s / l, a[1] + (b[1] - a[1]) * s / l
        th = 0 if k < 2 else math.atan2(b[1] - a[1], b[0] - a[0])
        fr.append(f(t2, x, y, th, False, True, 3, 1, (0, 1, 2), 'backs up and takes the other corridor', P2, GRN))
    e = f(t2, 680, 200, -pi / 2, False, True, 3, 1, (0, 1, 2), 'solved on the fourth rung, nobody had to come', P2, GRN)
    fr += [e] * 4
    write_gif(fr, GIF + 'C6_part1_slide36_topic7_ladder.gif', 9, 64, dither='none', hold_last=20)
