"""Animations and pictures of topics C9.4 to C9.6. The traffic is the one of the exercise (traffic.py), the learners are from C9_learner.json.
    .venv/bin/python C9/C9_animations_2.py [names]      without names: all"""

import json
import math
import random
import sys

from C9_draw import *
from C9_rides import CONST, GO, Ride, path

V = 50 / 3.6
HERE = ROOT + '/C9/'


# ------------------------------------------------------------------ C9.4
def play(number, change):
    """one ride of the exercise as a list of pictures: (t, our pose, other cars, strongest braking behind us so far)"""
    k = dict(CONST, **change)
    exec(GO, k)
    r = Ride(number, others=k['OTHERS'], reaction=k['REACTION'], view=k['VIEW'], following=k['FOLLOWING'], surprise=k['SURPRISE'])
    log = []
    while True:
        on = r.step(k['go'](r.seen(), r.t))
        log.append((r.t, r.pose(), [(c.x, c.a, c.behind_us) for c in r.cars], r.hard_them, r.left))
        if not on:
            return log, r


def side_road(v):
    """the station road with its round corner, as in the world of the exercise: kerb 6.25 m around (0, -8)"""
    v.box(-13.25, -30, -6.25, -1.75, ROAD)
    v.box(-6.25, -30, -5.05, -8, KERB)
    v.box(-6.25, -8, 0, -1.75, ROAD)
    for radius, col in ((6.25, KERB), (5.05, GRASS)):
        arc = [v.p(radius * math.cos(math.radians(q)), -8 + radius * math.sin(math.radians(q))) for q in range(90, 181, 5)]
        v.c.line([v.p(0.02, -8)] + arc, col, 1, 1, None, True, col)


def three_gaps():
    """the same ride with three rules"""
    rows = [(3.0, 'Gap of 3 s', ACT), (4.0, 'Gap of 4 s', AMB), (6.0, 'Gap of 6 s', GRN)]
    best = None
    for n in range(1, 401):
        L = [play(n, dict(GAP=g)) for g, *_ in rows]
        a, b, d = [q[1] for q in L]
        if a.end == 'contact behind' and b.end == 'arrived' and 4.5 < b.hard_them < 6.5 and d.hard_them < 1.5 and 1.5 < a.left < 3.5 and a.left < b.left - 1 < d.left - 2 < 9:
            best = (n, L)
            break
    n, L = best
    print('ride', n, [(round(r.left, 1), r.end, round(r.hard_them, 1)) for _, r in L])
    frames, H = [], 860
    for i in range(0, 300, 2):
        c = Cv(W, H)
        for k, ((g, name, col), (log, r)) in enumerate(zip(rows, L)):
            y = k * 290
            panel(c, 0, y, W, 278, name, '', col if col != AMB else (0.72, 0.47, 0.05), LT, 42)
            t, us, cars, hard, left = log[min(i, len(log) - 1)]
            clip(c, 0, y + 66, W, 212, 18)
            c.rrect(0, y + 66, W, 212, 0.1, fill=GRASS)
            v = View(c, 830, y + 145, 11.5)
            v.road(-80, 45, 2, 3.5, 0, 1.2)
            side_road(v)
            for x, a, behind in cars:
                if -76 < x < 40:
                    v.car(x, 0, col=CARS[1], brake=a < -1)
            v.car(*us, taxi=True)
            unclip(c)
            end = i >= len(log) - 1
            if end and r.end.startswith('contact'):
                word, wc = 'contact', RED
            elif left is None:
                word, wc = f'waits {t:.1f} s', INK
            else:
                word, wc = f'waited {left:.1f} s; the driver behind brakes with {hard:.0f} m/s²' if hard > 0.5 else f'waited {left:.1f} s', RED if hard > 4 else INK
            c.text(W - 24, y + 48, word, 38, wc, True, 'r')
        frames.append(c.arr())
    gif(frames, 'C9_topic4_three_gaps.gif', 14, colors=90)


def unseen():
    H = 640
    frames = []
    for i in range(130):
        t = i / 20
        c = Cv(W, H)
        clip(c, 0, 0, W, 430, 18)
        c.rrect(0, 0, W, 430, 0.1, fill=GRASS)
        v = View(c, 1010, 200, 12.6)
        v.road(-90, 30, 2, 3.5, 0, 1.4)
        side_road(v)
        v.box(-50, -1.75, 0, 1.75, SENSE, 0.35)
        x = -78 + V * t
        c1 = x + 2.25 > -50
        v.car(x, 0, col=CARS[1], a=1 if c1 else 0.45)
        v.car(*path(0.0), taxi=True)
        px, py = v.p(-25, -4.2)
        c.text(px, py + 10, 'I see 50 m', 40, SENSE, True, 'c')
        unclip(c)
        gap = (-x - 2.25) / V
        if not c1:
            a, b, col = '“No car. Free.”', f'The car comes in {gap:.1f} s.', RED
        else:
            a, b, col = '“A car!”', f'It is here in {max(0, gap):.1f} s. Too late to change the plan.', INK
        c.text(24, 510, a, 50, SENSE, True)
        c.text(24, 590, b, 44, col, True)
        frames.append(c.arr())
        if gap < 0.3:
            break
    gif(frames, 'C9_topic4_unseen.gif', 20, colors=80, hold_last=0)


def parked():
    """a child runs out between parked cars 10 m ahead; three speeds; reaction 0.5 s, 7 m/s2"""
    rows = [(50, ACT), (30, GRN)]
    H, d = 760, 10.0
    frames = []
    for i in range(110):
        t = i / 20 - 0.9
        c = Cv(W, H)
        for k, (kmh, col) in enumerate(rows):
            y = k * 385
            v0 = kmh / 3.6
            panel(c, 0, y, W, 372, f'{kmh} km/h', '', col, LT, 44)
            clip(c, 0, y + 72, W, 222, 1)
            c.rrect(0, y + 72, W, 222, 0.1, fill=GRASS)
            v = View(c, 700, y + 175, 25)
            v.road(-40, 30, 2, 3.5, 0, 1.6)
            tb = max(0, t - 0.5)
            stop = v0 * 0.5 + v0 * v0 / 14
            s = v0 * min(t, 0.5) + v0 * min(tb, v0 / 7) - 3.5 * min(tb, v0 / 7) ** 2
            hit = stop > d
            vh = math.sqrt(max(0, v0 * v0 - 14 * (d - v0 * 0.5))) * 3.6 if hit else 0
            if hit and s > d:
                s = d
            child = -2.4 + min(1.9, max(0, t) * 1.7)
            v.car(-14, -1.0 - 1.75, 0, col=CARS[2])
            v.car(-7.8, -1.0 - 1.75, 0, col=CARS[0])
            v.car(-1.6 - 0.8, -2.75, 0, col=CARS[3])
            v.car(5.0, -2.75, 0, col=CARS[1])
            v.person(1.4, child - 0.6, math.pi / 2, size=1.8, col=THINK, a=0.0 if t < 0 else 1)
            v.car(-d + s - 2.25 + 0.6, 0.6, 0, taxi=True, brake=t > 0.5)
            unclip(c)
            done = tb >= v0 / 7 or (hit and s >= d)
            if t < 0:
                word, wc = 'Nothing to see between the parked cars.', INK
            elif not done:
                word, wc = 'A child runs out, 10 m ahead.', INK
            elif hit:
                word, wc = f'Stopping takes {math.ceil(10 * stop) / 10} m. After 10 m it still drives {vh:.0f} km/h.', RED
            else:
                word, wc = f'Stopping takes {math.ceil(10 * stop) / 10} m. It stands before the child.', (0.1, 0.45, 0.25)
            c.text(24, y + 344, word, 40, wc, wc != INK)
        frames.append(c.arr())
    print('hit speed', vh, 'stop 50:', V * 0.5 + V * V / 14)
    gif(frames, 'C9_topic4_parked_cars.gif', 20, colors=90)


def lane_change():
    H = 700
    c = Cv(W, H)
    clip(c, 0, 0, W, 470, 18)
    c.rrect(0, 0, W, 470, 0.1, fill=GRASS)
    v = View(c, 520, 270, 15.5)
    v.road(-36, 50, 2, 3.5, 0, 1.6)
    v.car(16, 0, 0, col=(0.88, 0.88, 0.86), length=5.8, width=2.1, lamp='left')
    v.car(0, 0, 0, taxi=True, lamp='left')
    v.car(-24, 3.5, 0, col=CARS[1])
    v.car(33, 3.5, 0, col=CARS[2])
    v.car(-15, 0, 0, col=CARS[3])
    v.line([(2.5, 0)] + [(2.5 + 11 * u / 20, 3.5 * (u / 20) ** 2 * (3 - 2 * u / 20)) for u in range(21)] + [(26, 3.5)], ACT, 9, 0.9, [4, 15])
    for (a, b, n, col) in ((3, 12.7, 1, ACT), (4, 30, 2, SENSE), (-21.4, -2, 3, THINK)):
        yy = {1: -2.6, 2: 6.1, 3: 6.1}[n]
        v.line([(a, yy), (b, yy)], col, 7)
        for q in (a, b):
            v.line([(q, yy - 0.5), (q, yy + 0.5)], col, 7)
        px, py = v.p((a + b) / 2, yy)
        c.circ(px, py, 27, fill=col, stroke=WHITE, w=4)
        c.text(px, py + 13, str(n), 38, WHITE, True, 'c')
    unclip(c)
    for k, (word, col) in enumerate((('Do I still have room in front of me?', ACT), ('Is there room ahead in the new lane?', SENSE), ('Does the car behind keep enough room?', THINK))):
        c.circ(48, 520 + k * 66, 26, fill=col)
        c.text(48, 533 + k * 66, str(k + 1), 37, WHITE, True, 'c')
        c.text(92, 533 + k * 66, word, 42, INK, True)
    save(c, 'C9_topic4_lane_change.png')


def quintic(T, d0, d1):
    return lambda t: d0 + (d1 - d0) * (10 * (min(t, T) / T) ** 3 - 15 * (min(t, T) / T) ** 4 + 6 * (min(t, T) / T) ** 5)


def bundle():
    """many small plans along the lane: change to an offset d within T seconds, at a constant 8 m/s; a van stands 29 m ahead"""
    v0, H = 8.0, 660
    plans = []
    for T in (1.5, 2.2, 3.0, 4.0):
        for d in (-0.8, 0.0, 0.8, 1.7, 2.6, 3.5):
            f = quintic(T, 0.0, d)
            pts = [(v0 * t / 20, f(t / 20)) for t in range(0, 101)]
            side = 10 / math.sqrt(3) * abs(d) / T ** 2
            hit = any(abs(x - 29) < 5.2 and y < 2.2 for x, y in pts)
            out = d < -0.5
            cost = 0.1 * 720 * d ** 2 / T ** 5 + 0.5 * T + 0.1 * d ** 2  # jerk (exact integral of its square), time, distance from our own lane
            plans.append(dict(pts=pts, hit=hit, out=out, side=side, cost=cost, d=d, T=T))
    good = [p for p in plans if not p['hit'] and not p['out'] and p['side'] < 3]
    best = min(good, key=lambda p: p['cost'])
    print('plans', len(plans), 'hit', sum(p['hit'] for p in plans), 'left', len(good), 'best', best['d'], best['T'], round(best['side'], 2))
    frames = []
    for i in range(120):
        t = i / 20
        c = Cv(W, H)
        clip(c, 0, 0, W, 470, 18)
        c.rrect(0, 0, W, 470, 0.1, fill=GRASS)
        v = View(c, 110, 290, 27.5)
        v.road(-6, 45, 2, 3.5, 0, 1.6)
        v.car(29, -0.2, 0, col=(0.88, 0.88, 0.86), length=5.8, width=2.1)
        if t < 1.5:
            word, show = 'Many small plans, each a few seconds long', plans[:1 + int(t / 1.5 * len(plans) * 1.02)]
        else:
            word, show = 'Cross out: contact, wrong place, too sharp' if t < 3.2 else 'From the rest, take the best. Then plan again.', plans
        for p in show:
            bad = p['hit'] or p['out'] or p['side'] >= 3
            if t < 1.5:
                v.line(p['pts'], WHITE, 4, 0.8)
            else:
                v.line(p['pts'], RED if bad else WHITE, 3 if bad else 5, 0.35 if bad else 0.95)
        if t >= 3.2:
            v.line(best['pts'], ACT, 11)
            u = min(5.0, (t - 3.2) * 1.8)
            k = min(99, int(u * 20))
            a, b = best['pts'][k], best['pts'][k + 1]
            v.car(a[0], a[1], math.atan2(b[1] - a[1], b[0] - a[0]), taxi=True)
        else:
            v.car(0, 0, taxi=True)
        unclip(c)
        c.text(24, 545, word, 46, INK, True)
        n = len(show) if t < 1.5 else len(plans) if t < 1.6 else len(good) if t < 3.2 else 1
        c.text(24, 615, f'{n} plan' + ('s' if n > 1 else ''), 46, ACT if n == 1 and t > 3 else GRY, True)
        frames.append(c.arr())
    frames = frames[95:] + frames[:95]                          # the loop begins with the finished plan, so the first picture shows the result
    gif(frames, 'C9_topic4_many_plans.gif', 20, colors=90)


# ------------------------------------------------------------------ C9.5
def wheel(c, x, y, r, turn, col=INK):
    k = c.c
    c.circ(x, y, r, stroke=col, w=r * 0.17)
    for a in (turn, turn + math.pi, turn + math.pi / 2):
        c.line([(x, y), (x + r * 0.93 * math.cos(a), y + r * 0.93 * math.sin(a))], col, r * 0.13)
    c.circ(x, y, r * 0.24, fill=col)


def opener5():
    """a camera picture of a bending road and the steering wheel that belongs to it"""
    H = 1180
    frames = []
    n = 120
    for i in range(n):
        s = i / n
        bend = lambda q: math.sin(2 * math.pi * q)
        c = Cv(1140, H)
        clip(c, 40, 40, 1060, 640, 24)
        c.rrect(40, 40, 1060, 640, 0.1, fill=(0.82, 0.89, 0.94))
        c.rrect(40, 300, 1060, 400, 0.1, fill=(0.68, 0.79, 0.63))
        L, R, M = [], [], []
        X = lambda z, off: 570 + 620 * (off + 0.0045 * bend(s) * z * z) / z
        Y = lambda z: 300 + 620 * 1.35 / z
        zs = [2.2 * 1.09 ** k for k in range(44)]
        for z in zs:
            L.append((X(z, -3.6), Y(z)))
            R.append((X(z, 3.6), Y(z)))
        c.line(L + R[::-1], ROAD, 1, 1, None, True, ROAD)
        z = 2.5 - (i * 0.45) % 6
        while z < 90:
            a, b = max(2.3, z), z + 2.5
            if b > 2.3:
                c.line([(X(a, -0.07), Y(a)), (X(b, -0.07), Y(b)), (X(b, 0.07), Y(b)), (X(a, 0.07), Y(a))], MARK, 1, 1, None, True, MARK)
            z += 6
        unclip(c)
        c.arrow(570, 706, 570, 790, THINK, 12, 40)
        wheel(c, 570, 980, 160, bend(s) * 0.9)
        c.text(110, 995, 'picture in', 52, SENSE, True)
        c.text(790, 995, 'steering out', 52, ACT, True)
        frames.append(c.arr())
    gif(frames, 'C9_topic5_opener.gif', 15, colors=80)


def three_ways():
    H = 860
    c = Cv(W, H)
    rows = [('1  Boxes made by people', [('see', 'S'), ('predict', 'S'), ('plan', 'S'), ('steer', 'S')], 'Each box can be tested alone.'),
            ('2  One network', [('from the camera to the steering', 'N')], 'Learns all together. Hard to look inside.'),
            ('3  Learned parts, tested outside', [('see', 'N'), ('predict', 'N'), ('plan', 'N'), ('check', 'S')], 'Trained together. Rules have the last word.')]
    for k, (t, boxes, note) in enumerate(rows):
        y = k * 290
        panel(c, 0, y, W, 276, t, '', INK, LT, 42)
        n = len(boxes)
        gap, w = 46, (W - 48 - (n - 1) * 46) / n
        for q, (word, kind) in enumerate(boxes):
            x = 24 + q * (w + gap)
            c.rrect(x, y + 76, w, 110, 16, fill=THINK if kind == 'N' else SENSE)
            c.text(x + w / 2, y + 144, word, 42, WHITE, True, 'c')
            if q:
                c.arrow(x - gap + 4, y + 131, x - 4, y + 131, INK, 7, 22)
        c.text(24, y + 244, note, 38, GRY)
    c.circ(W - 250, 248 - 16, 13, fill=THINK)
    c.text(W - 228, 244, 'learned', 36, INK)
    c.circ(W - 520, 248 - 16, 13, fill=SENSE)
    c.text(W - 498, 244, 'programmed', 36, INK)
    save(c, 'C9_topic5_three_ways.png')


def learner():
    """the same ride for both students of seed 0"""
    J = json.load(open(HERE + 'C9_learner.json'))
    A, B = J['example road'], J['example road and own last acceleration']
    pick = None
    for k in range(len(A)):
        if len(A[k]) >= 599 and 150 < len(B[k]) < 420:           # a log that ends early ends with a contact; its last row is the state after the last step
            pick = k
            break
    print('lengths', [(len(a), len(b), round(b[-1][0], 1)) for a, b in zip(A, B)], 'picked', pick)
    A, B = A[pick], B[pick]
    n = min(len(B) + 25, len(A))
    s0 = max(0, len(B) - 150)
    H = 800
    frames = []
    for i in range(s0, n):
        c = Cv(W, H)
        for k, (log, title, sub, col) in enumerate(((A, 'Sees only the road', 'error on the recording: 0.18 m/s²', SENSE), (B, 'Also gets its own last acceleration', 'error on the recording: 0.02 m/s²', ACT))):
            y = k * 405
            panel(c, 0, y, W, 392, title, sub, col, LT, 42)
            j = min(i, len(log) - 1)
            gap, v, a, u = log[j]
            dist = sum(q[3] for q in log[:j]) * 0.1
            clip(c, 0, y + 110, W, 190, 1)
            c.rrect(0, y + 110, W, 190, 0.1, fill=GRASS)
            q = View(c, 1000, y + 235, 17, dist, 0)
            q.road(dist - 65, dist + 30, 2, 3.5, 0, 1.0)
            q.car(dist + 2.25, 0, col=CARS[1], brake=j > 2 and log[j][3] < log[j - 3][3] - 0.2)
            q.car(dist - gap - 2.25, 0, taxi=True, brake=a < -1)
            unclip(c)
            hit = j == len(log) - 1 and len(log) < 599
            c.text(24, y + 356, f'distance {max(0, gap):.0f} m, we {v * 3.6:.0f} km/h, car ahead {u * 3.6:.0f} km/h' if not hit else f'Contact, {max(0, (v - u) * 3.6):.0f} km/h faster than the car ahead', 38, RED if hit else INK, hit)
        frames.append(c.arr())
    gif(frames, 'C9_topic5_recording_and_road.gif', 15, colors=90, hold_last=0)


# ------------------------------------------------------------------ C9.6
def rides_grid():
    """4,000 rides of the exercise as small squares: the distance rule of 62.55 m, 1 driver in 100 far too fast"""
    J = json.load(open(HERE + 'C9_grid.json'))
    ends = J['ends'][:4000]
    H, cols, s = 700, 100, 12
    frames = []
    shown = [20] * 14 + [int(20 + 3980 * (k / 60) ** 2) for k in range(1, 61)] + [4000] * 40
    for n in shown:
        c = Cv(W, H)
        bad = sum(ends[:n])
        c.text(24, 58, f'{n:,} rides: {bad} with contact', 50, RED if bad else INK, True)
        for k in range(n):
            x, y = 20 + (k % cols) * s, 90 + (k // cols) * 13.3
            c.c.rectangle(x, y, s - 3, s - 3)
            c.col(GRN if not ends[k] else RED, 0.55 if not ends[k] else 1)
            c.c.fill()
        for k in range(n):
            if ends[k]:
                x, y = 20 + (k % cols) * s, 90 + (k // cols) * 13.3
                c.circ(x + 4.5, y + 4.5, 12, fill=RED)
        c.text(24, 672, 'Rule: next car at least 62.55 m away. 1 driver in 100 is far too fast.', 38, GRY)
        frames.append(c.arr())
    print('contacts in 4000:', sum(ends), 'first 20:', sum(ends[:20]), 'first contact at ride', ends.index(1) + 1)
    gif(frames, 'C9_topic6_rides.gif', 12, colors=60)


def opener6():
    """339 squares, each one million miles"""
    H = 1180
    frames = []
    for i in range(115):
        n = min(339, int(339 * min(1, i / 75)))
        c = Cv(1140, H)
        panel(c, 0, 0, 1140, H, '', '', INK, LT)
        c.text(50, 100, f'{n} million miles', 84, SENSE, True)
        c.text(50, 170, 'driven without a person at the wheel', 48, INK)
        for k in range(360):
            x, y = 50 + (k % 20) * 52, 220 + (k // 20) * 48
            c.rrect(x, y, 44, 40, 6, fill=SENSE if k < n else (0.86, 0.89, 0.91))
        c.text(50, 1136, 'One square: one million miles, forty times around the earth', 41, GRY)
        frames.append(c.arr())
    frames = frames[-1:] * 12 + frames[:-12]                 # the full picture first: it is what a print shows
    gif(frames, 'C9_topic6_opener.gif', 15, colors=40)


def width():
    """less than people, with the range of chance: Kusano et al. 2025, table 4 (all places together)"""
    H = 640
    rows = [('any injury', 79, 71, 85, SENSE), ('airbag opens', 81, 69, 90, SENSE), ('serious injury', 85, 39, 99, ACT)]
    c = Cv(W, H)
    X = lambda p: 380 + p * 8.0
    for p in (0, 25, 50, 75, 100):
        c.line([(X(p), 110), (X(p), 520)], LINE, 3)
        c.text(X(p), 570, f'{p}%', 38, GRY, False, 'c')
    c.text(X(50), 625, 'fewer accidents per mile than people', 38, INK, False, 'c')
    c.text(24, 60, '56.7 million miles, compared with people', 44, INK, True)
    for k, (word, m, lo, hi, col) in enumerate(rows):
        y = 170 + k * 140
        c.text(24, y + 13, word, 42, col, True)
        c.rrect(X(lo), y - 26, X(hi) - X(lo), 52, 26, fill=col, a=0.30)
        c.circ(X(m), y, 24, fill=col)
        c.text(X(m), y - 40, f'{m}%', 40, col, True, 'c')
    save(c, 'C9_topic6_width.png')


ALL = dict(three_gaps=three_gaps, unseen=unseen, parked=parked, lane_change=lane_change, bundle=bundle, opener5=opener5, three_ways=three_ways, learner=learner,
           rides_grid=rides_grid, opener6=opener6, width=width)
if __name__ == '__main__':
    for n in sys.argv[1:] or ALL:
        ALL[n]()
