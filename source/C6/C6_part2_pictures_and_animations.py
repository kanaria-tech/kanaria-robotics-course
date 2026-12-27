"""Pictures and animations of the lecture C6_2, seen from above and as diagrams. All of them:

    .venv/bin/python C6/C6_part2_pictures_and_animations.py            (macOS: export DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib)
    .venv/bin/python C6/C6_part2_pictures_and_animations.py ware       only one of them

The planner, the actions and the plans are those of the exercise C6_2_tea_time. The three topic openers and the recording of the
exercise are in C6_part2_opener_animations.py and C6_shared_opener_animations_part1_and_recordings.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import heapq, itertools, random

from PIL import Image

from canvas2d import *
import C6_part2_car as car
import C6_part2_planners as pl

do = do_(sys.argv[1:])
BAD = (0.75, 0.22, 0.17)
WOOD, BROWN = (0.86, 0.76, 0.62), (0.45, 0.30, 0.15)
DAMB = (0.62, 0.38, 0.03)  # amber for text on a light ground
ROAD, KERB = (0.62, 0.67, 0.71), (0.88, 0.90, 0.92)
TEA = ['teabag in cup', 'hot water in cup']


def png(c, name):
    im = c.arr()
    cv2.imwrite(AS + name, im[..., ::-1], [cv2.IMWRITE_PNG_COMPRESSION, 9])
    print(name, im.shape[1], 'x', im.shape[0])


def person(c, x, y, r=18, col=AMB, a=1):
    c.circ(x, y, r, fill=col, a=a)
    c.circ(x, y, r * 0.55, fill=INK, a=a)


def base(W, H, title='', right='', sz=36):
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 48, title, sz, INK, True) if title else None
    c.text(W - 24, 48, right, 33, GRY, True, 'r') if right else None
    return c


mix = lambda a, b, u: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)

# ================================================================== the tea kitchen, used in several pictures
FURN = {'table': (2.2, 0.35, 1.0, 0.5), 'cupboard': (0.05, 0.6, 0.55, 0.95), 'sink': (0.05, 2.0, 0.55, 0.8), 'stove': (2.0, 3.25, 0.95, 0.5), 'fridge': (4.25, 2.4, 0.55, 0.8)}
THING = {('cup', 'cupboard'): (0.05, 0.82), ('cup', 'table'): (2.42, 0.42), ('cup', 'sink'): (0.05, 2.1), ('kettle', 'stove'): (2.2, 3.22), ('kettle', 'sink'): (0.1, 1.85),
         ('kettle', 'table'): (1.95, 0.42), ('milk', 'fridge'): (4.25, 2.55), ('milk', 'table'): (2.0, 0.42)}


class Kitchen:
    """Draws the kitchen of the exercise at (x, y) with sc pixels per metre."""

    def __init__(s, c, x, y, sc):
        s.c, s.x, s.y, s.sc = c, x, y, sc

    def __call__(s, p):
        return s.x + (p[0] + 0.35) * s.sc, s.y + (3.62 - p[1]) * s.sc

    size = staticmethod(lambda sc: (4.92 * sc, 3.62 * sc + 0.02 * sc))

    def room(s, names=True, sz=31):
        w, h = s.size(s.sc)
        s.c.rrect(s.x, s.y, w, h, 10, fill=WHITE, stroke=LINE, lw=4)
        for n, (a, b, u, v) in FURN.items():
            x, y = s((a, b))
            s.c.rrect(x - u * s.sc / 2, y - v * s.sc / 2, u * s.sc, v * s.sc, 6, fill=WOOD if n in ('table', 'cupboard') else (0.80, 0.86, 0.90), stroke=LINE, lw=3)
        if names:
            for n, d, al in (('table', (0.58, -0.02), 'l'), ('cupboard', (0.34, -0.42), 'l'), ('sink', (0.34, 0.30), 'l'), ('stove', (-0.55, 0.06), 'r'), ('fridge', (0.0, -0.58), 'c')):
                x, y = s((FURN[n][0] + d[0], FURN[n][1] + d[1]))
                s.c.text(x, y + 11, n, sz, INK, True, al)

    def thing(s, what, p, r=None):
        x, y = p if r else s(p)
        r = r or 0.11 * s.sc
        if what == 'cup':
            s.c.circ(x + r * 1.05, y, r * 0.45, stroke=INK, w=3)
            s.c.circ(x, y, r, fill=WHITE, stroke=INK, w=3)
        elif what == 'kettle':
            s.c.line([(x, y), (x - r * 1.7, y - r * 0.5)], THINK, r * 0.6)
            s.c.circ(x, y, r * 1.2, fill=THINK)
            s.c.circ(x, y, r * 0.45, fill=WHITE)
        elif what == 'milk':
            s.c.rrect(x - r, y - r, 2 * r, 2 * r, 4, fill=(0.36, 0.45, 0.80))
        elif what == 'teabag':
            s.c.rrect(x - r * 0.6, y - r * 0.7, r * 1.2, r * 1.4, 3, fill=GRN)

    def things(s, state):
        for f in state:
            for t in ('cup', 'kettle', 'milk'):
                if f.startswith(t + ' at '):
                    s.thing(t, THING[(t, f.split(' at ')[1])])
        if 'teabags at cupboard' in state:
            for i in range(3):
                s.thing('teabag', (-0.05 + 0.1 * i, 0.42))
        for d in ('cupboard', 'fridge'):
            a, b, u, v = FURN[d]
            sd = 1 if a < 2 else -1
            x0, x1 = a + sd * u / 2, a + sd * (u / 2 + 0.42)
            p = [s((x0, b - v / 2)), s((x0, b + v / 2))] if d + ' closed' in state else [s((x0, b + v / 2)), s((x1, b + v / 2 + 0.1))]
            s.c.line(p, BROWN if d == 'cupboard' else GRY, 9)

    def robot(s, p, hold=None, bad=False):
        x, y = s(p)
        r = 0.2 * s.sc
        s.c.circ(x, y, r, fill=INK)
        s.c.circ(x, y, r * 0.38, fill=BAD if bad else ACT)
        if hold:
            s.thing(hold, (x + r * 0.95, y - r * 0.7), r * 0.55)


hand = lambda state: next((f[11:] for f in state if f.startswith('hand holds')), None)
place = lambda state: next(f[9:] for f in state if f.startswith('robot at'))

if do('kitchen'):
    for name, walk in (('kitchen', 0), ('walk', 1)):
        W, H = 1240, 700
        c = base(W, H, 'The tea kitchen, from above', '5 m wide')
        k = Kitchen(c, 24, 72, 166)
        k.room()
        k.things(pl.start())
        if walk:
            P = pl.PLACES
            for a, b, n, off in (('table', 'cupboard', '4 ×', (0.0, 0.0)), ('table', 'stove', '2 ×', (0.0, 0.0)), ('stove', 'sink', '2 ×', (0.0, 0.0))):
                p, q = k(P[a]), k(P[b])
                c.line([p, q], ACT, 7, 0.75)
                m = mix(p, q, 0.5)
                c.rrect(m[0] - 74, m[1] - 24, 148, 46, 10, fill=WHITE, stroke=ACT, lw=3)
                c.text(m[0], m[1] + 11, f'{n} {math.dist(P[a], P[b]):.1f} m', 32, INK, True, 'c')
        k.robot(pl.PLACES['table'])
        x = 872
        if not walk:
            for i, (t, s_1, s_2) in enumerate((('cup', 'the cup', 'in the cupboard'), ('teabag', 'the teabags', 'in the cupboard'), ('kettle', 'the kettle', 'on the stove, empty'), ('milk', 'the milk', 'in the fridge'))):
                y = 130 + i * 92
                k.thing(t, (x + 34, y), 21)
                c.text(x + 76, y + 0, s_1, 34, INK, True)
                c.text(x + 76, y + 36, s_2, 32, GRY)
            c.circ(x + 34, 520, 24, fill=INK)
            c.circ(x + 34, 520, 9, fill=ACT)
            c.text(x + 76, 520, 'the robot', 34, INK, True)
            c.text(x + 76, 556, 'has one hand', 32, GRY)
        else:
            c.text(x, 130, 'The plan', 36, THINK, True)
            for i, (a, b) in enumerate((('19', 'steps'), ('8', 'of them are walks'), ('13.3 m', 'of walking'), ('28 s', 'until the tea is ready'))):
                c.text(x, 200 + i * 104, a, 52, INK, True)
                c.text(x, 238 + i * 104, b, 32, GRY)
            c.text(x, 646, 'measured in Webots', 30, GRY)
        png(c, f'C6_part2_topic5_{name}.png' if walk else 'C6_part2_opening_kitchen.png')

# ================================================================== C6.4: warehouse
# The rule of all three animations: while a robot moves, both squares belong to it, the old one and the new one.
# So nobody enters a square in the same second in which another robot leaves it, and the drawn robots cannot touch.
def squares_are_private(ways):
    for t in range(max(map(len, ways)) - 1):
        for a, b in itertools.combinations(ways, 2):
            pa, pb = ({w[min(t, len(w) - 1)], w[min(t + 1, len(w) - 1)]} for w in (a, b))
            assert not pa & pb, (t, pa, pb)
    return True


if do('ware'):
    GX, GY, q = 24, 9, 48
    pods = [(x, y) for x in range(23) for y in (1, 2, 4, 5) if x % 4 in (1, 2, 3)]
    ST = [(4, 8), (12, 8), (20, 8)]
    T = 70

    def route(s, g, t0, loaded, podset, hold=0):
        Q, D, P, n = [(0, 0, s, t0)], {(s, t0): 0}, {}, 0
        while Q:
            f, _, u, t = heapq.heappop(Q)
            if u == g and all((u, t + k) not in res for k in range(hold + 1)):
                break
            if t > t0 + 90:
                return None
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                v = (u[0] + dx, u[1] + dy)
                if not (0 <= v[0] < GX and 0 <= v[1] < GY) or (v, t + 1) in res or (v, t) in res and v != u or (u, t + 1) in res and v != u:
                    continue
                if loaded and v in podset and v != g and v != s:
                    continue
                k, d = (v, t + 1), D[(u, t)] + 1
                if d < D.get(k, 1e9):
                    D[k], P[k] = d, (u, t)
                    n += 1
                    heapq.heappush(Q, (d + abs(v[0] - g[0]) + abs(v[1] - g[1]), n, v, t + 1))
        else:
            return None
        k = (u, t)
        w = [k]
        while k in P:
            k = P[k]
            w.append(k)
        return [a for a, _ in w[::-1]]

    def book(w, t0):
        for i, p in enumerate(w):
            res.add((p, t0 + i))

    def evening(seed):
        rng = random.Random(seed)
        res.clear()
        jobs = pods[:]
        rng.shuffle(jobs)
        R, podset = [], set(pods)
        starts = [(0, 0), (4, 0), (8, 0), (12, 0), (16, 0), (20, 0), (0, 7), (8, 7), (16, 7), (23, 7)]
        res.update((s, 0) for s in starts)
        for i, s in enumerate(starts):
            t, at, tr, load, picks = 0, s, [s], [None], []
            while t < T + 25:
                pod = jobs.pop()
                st = ST[i % 3]
                w = route(at, pod, t, False, podset, 1)
                if not w:
                    return None                                  # no free way in time: try other orders
                book(w, t)
                tr += w[1:]
                load += [None] * (len(w) - 1)
                t += len(w) - 1
                w = route(pod, st, t, True, podset - {pod}, 3)
                if not w:
                    return None                                  # no free way in time: try other orders
                book(w, t)
                tr += w[1:]
                load += [pod] * (len(w) - 1)
                t += len(w) - 1
                for k in range(3):
                    t += 1
                    res.add((st, t))
                    tr.append(st)
                    load.append(pod)
                picks.append(t)
                w = route(st, pod, t, True, podset - {pod}, 1)
                if not w:
                    return None                                  # no free way in time: try other orders
                book(w, t)
                tr += w[1:]
                load += [pod] * (len(w) - 1)
                t += len(w) - 1
                at = pod
            while len(tr) < T + 2:
                tr.append(tr[-1])
                load.append(None)
            R.append((tr, load, picks))
        return R

    res, seed, R = set(), 0, None
    while R is None:
        seed += 1
        R = evening(seed)
    print('orders no.', seed, 'every square has one robot at a time:', squares_are_private([r[0][: T + 1] for r in R]), 'things picked', sum(p <= T for r in R for p in r[2]))
    X0, Y0 = 44, 84

    def draw(tt):
        t = int(tt)
        u = tt - t
        n = sum(p <= tt for r in R for p in r[2])
        c = base(1240, 660, 'Ten robots carry shelves to three people', f'{n} things picked')
        c.rrect(X0 - 6, Y0 - 6, GX * q + 12, GY * q + 12, 10, fill=WHITE)
        away = {r[1][min(t + 1, len(r[1]) - 1)] for r in R}
        for x, y in pods:
            if (x, y) not in away:
                c.rrect(X0 + x * q + 4, Y0 + y * q + 4, q - 8, q - 8, 5, fill=WOOD, stroke=(0.62, 0.42, 0.22), lw=2)
        for x, y in ST:
            c.rrect(X0 + x * q - 20, Y0 + y * q + 2, q + 40, q - 4, 8, stroke=GRN, lw=5)
            person(c, X0 + x * q + q / 2, Y0 + (y + 1) * q + 36, 17)
        for tr, load, _ in R:
            a, b = tr[min(t, len(tr) - 1)], tr[min(t + 1, len(tr) - 1)]
            x, y = X0 + (a[0] + (b[0] - a[0]) * u + 0.5) * q, Y0 + (a[1] + (b[1] - a[1]) * u + 0.5) * q
            if load[min(t + 1, len(load) - 1)]:
                c.rrect(x - 20, y - 20, 40, 40, 5, fill=ACT, stroke=(0.62, 0.42, 0.22), lw=2)
                c.circ(x, y, 9, fill=INK)
            else:
                c.circ(x, y, 14, fill=INK)
                c.circ(x, y, 5, fill=ACT)
        c.text(X0, 636, 'orange: a robot under a shelf      black: an empty robot      green: here a person picks', 31, INK)
        return c.arr()

    write_gif([draw(k * 0.6) for k in range(int(T / 0.6))], GIF + 'C6_part2_topic4_ware.gif', 14, 64, dither='none', hold_last=6)

# ---------------------------------------------------------------- two robots, one crossing, a timetable
if do('reserve'):
    A_ = ['A4', 'B4', 'C4', 'D4', 'E4', 'F4', 'G4', 'G4']
    B0 = ['D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D6', 'D6']
    B_ = ['D1', 'D2', 'D3', 'D3', 'D3', 'D4', 'D5', 'D6']
    assert squares_are_private([A_, B_]) and [i for i in range(7) if A_[i] == B0[i]] == [3]
    q, X0, Y0 = 84, 66, 116
    xy = lambda s: (X0 + (ord(s[0]) - 65 + 0.5) * q, Y0 + (int(s[1]) - 0.5) * q)

    def draw(t, B, msg, col, clash=False, moving=True):
        c = base(1240, 700, 'Two robots, one crossing')
        for i in range(7):
            c.text(X0 + (i + 0.5) * q, Y0 - 12, 'ABCDEFG'[i], 30, GRY, True, 'c')
            for j in range(6):
                c.rrect(X0 + i * q + 2, Y0 + j * q + 2, q - 4, q - 4, 4, fill=WHITE)
        for j in range(6):
            c.text(X0 - 14, Y0 + (j + 0.5) * q + 10, str(j + 1), 30, GRY, True, 'r')
        i0 = int(t)
        for S_, colr in ((A_, SENSE), (B, ACT)):
            for s in set(S_[i0 + 1 :]):
                x, y = xy(s)
                c.rrect(x - q / 2 + 2, y - q / 2 + 2, q - 4, q - 4, 4, fill=colr, a=0.16)
        if clash:
            x, y = xy('D4')
            c.rrect(x - q / 2 + 4, y - q / 2 + 4, q - 8, q - 8, 4, stroke=BAD, lw=8)
        for S_, colr, n in ((A_, SENSE, 'A'), (B, ACT, 'B')):
            x, y = mix(xy(S_[i0]), xy(S_[min(i0 + 1, 7)]), ease(t - i0))
            c.circ(x, y, 30, fill=colr)
            c.text(x, y + 12, n, 36, WHITE, True, 'c')
        x = 720
        c.text(x, 106, 'second', 32, GRY, True)
        c.text(x + 220, 106, 'robot A', 32, SENSE, True, 'c')
        c.text(x + 400, 106, 'robot B', 32, ACT, True, 'c')
        for i in range(7):
            y = 124 + i * 62
            now = moving and i == int(t + 0.5)
            c.rrect(x - 10, y, 496, 56, 8, fill=(0.86, 0.90, 0.93) if now else WHITE)
            hot = i == 3 and clash
            c.text(x + 44, y + 39, str(i), 34, INK, True, 'c')
            c.text(x + 220, y + 39, A_[i], 34, BAD if hot else INK, hot or now, 'c')
            wait = B is B_ and i in (3, 4)
            c.text(x + 400, y + 39, B[i] + (' (waits)' if wait else ''), 34, BAD if hot else ACT if wait else INK, hot or now or wait, 'c')
        c.text(24, 672, msg, 34, col, True)
        return c.arr()

    move = [draw(k / 5, B_, 'Each square belongs to one robot at a time.', INK) for k in range(31)]
    move += [move[-1]] * 6
    a = [draw(0, B0, 'Both robots want square D4 in second 3.', BAD, True, False)] * 16
    b = [draw(0, B_, 'The server gives it to A first. B waits until D4 is empty.', GRN, False, False)] * 8
    write_gif(move + a + b, GIF + 'C6_part2_topic4_reserved_squares.gif', 8, 64, dither='none', hold_last=16)

# ---------------------------------------------------------------- the Wi-Fi fails for ten seconds
if do('wifi'):
    GX, GY, q, X0, Y0 = 9, 7, 72, 30, 84
    ways = {
        'A': [(0, 1)] + [(x, 1) for x in range(1, 9)] + [(8, y) for y in range(2, 6)],
        'B': [(2, 6), (2, 5), (2, 4), (2, 3), (2, 2), (2, 1), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0)],
        'C': [(8, 3)] + [(x, 3) for x in range(7, 3, -1)] + [(3, 3), (3, 4), (3, 5), (3, 6), (4, 6), (5, 6), (6, 6), (7, 6)],
        'D': [(5, 6), (5, 5), (5, 4), (5, 3), (5, 2), (6, 2), (7, 2), (7, 3), (7, 4), (6, 4), (5, 4), (4, 4)],
    }
    L_ = 14
    done = []
    for n, way in ways.items():          # the server: each robot starts as early as possible and waits where a square belongs to an earlier one
        found = {0: [way[0]]}
        for t in range(L_ - 1):
            new = {}
            for i, w in found.items():
                for j in (i + 1, i):
                    if j < len(way) and j not in new and not any({way[i], way[j]} & {o[t], o[t + 1]} for o in done):
                        new[j] = w + [way[j]]
            found = new
        ways[n] = found[len(way) - 1]
        done.append(ways[n])
    assert squares_are_private(list(ways.values()))
    COL = {'A': SENSE, 'B': ACT, 'C': THINK, 'D': GRN}
    OFF, AHEAD, GAP = 4, 3, 10

    def draw(clock):
        """clock: seconds. The Wi-Fi is off from OFF to OFF + GAP."""
        off = OFF <= clock < OFF + GAP
        t = min(clock, OFF + AHEAD) if clock < OFF + GAP else clock - GAP + AHEAD
        t = min(t, L_ - 1)
        end = min(L_ - 1, OFF + AHEAD) if off else min(L_ - 1, int(t) + AHEAD)
        c = base(1240, 700, 'Four robots, and the Wi-Fi fails')
        for i in range(GX):
            for j in range(GY):
                c.rrect(X0 + i * q + 2, Y0 + j * q + 2, q - 4, q - 4, 4, fill=WHITE)
        for n, w in ways.items():
            for k in range(int(t) + 1, end + 1):
                x, y = X0 + w[k][0] * q, Y0 + w[k][1] * q
                c.rrect(x + 2, y + 2, q - 4, q - 4, 4, fill=COL[n], a=0.28)
        for n, w in ways.items():
            i = int(t)
            p = mix(w[i], w[min(i + 1, L_ - 1)], ease(t - i))
            x, y = X0 + (p[0] + 0.5) * q, Y0 + (p[1] + 0.5) * q
            c.circ(x, y, 27, fill=COL[n])
            c.text(x, y + 11, n, 33, WHITE, True, 'c')
        x = 720
        c.rrect(x, 100, 490, 84, 12, fill=BAD if off else GRN)
        c.text(x + 245, 154, 'Wi-Fi is off' if off else 'Wi-Fi is on', 40, WHITE, True, 'c')
        c.text(x, 246, 'without Wi-Fi for', 34, GRY)
        c.text(x + 490, 246, f'{max(0, min(GAP, clock - OFF)):.0f} s', 40, INK, True, 'r')
        stand = off and clock >= OFF + AHEAD
        c.text(x, 330, 'The robots', 34, GRY)
        c.text(x, 376, 'stand still and wait' if stand else 'finish their reserved squares' if off else 'drive', 37, BAD if stand else INK, True)
        c.rrect(x, 440, 40, 40, 4, fill=GRY, a=0.4)
        c.text(x + 56, 472, 'square reserved for one', 32, INK)
        c.text(x + 56, 508, 'robot, next 3 seconds', 32, INK)
        c.text(24, 668, 'No robot enters a square that is not reserved for it.', 33, INK, True)
        return c.arr()

    ck = [k / 4 for k in range(OFF * 4)] + [OFF + k / 4 for k in range(AHEAD * 4)] + [OFF + AHEAD + k / 2 for k in range((GAP - AHEAD) * 2)] + [OFF + GAP + k / 4 for k in range(21)]
    fr = [draw(t) for t in ck]
    i = ck.index(OFF + 0.25)                                                       # for print: just after the failure
    write_gif(fr[i + 1 :] + [fr[-1]] * 6 + fr[: i + 1], GIF + 'C6_part2_topic4_wifi_off.gif', 8, 64, dither='none', hold_last=6)

# ================================================================== C6.4: car
if do('futures'):
    L = car.futures()
    COLS = [GRN, AMB, ACT]
    W, H, sc, XC, T = 1240, 660, 17.0, 52.0, L[-1][0]

    def draw(k):
        t, x, v, py, b = L[k]
        c = base(W, H, 'What will the person do?', f'{t:.1f} s')
        X = lambda a: 40 + a * sc
        c.rrect(24, 84, 1192, 40, 4, fill=KERB)
        c.rrect(24, 124, 1192, 170, 0.1, fill=ROAD)
        c.rrect(24, 294, 1192, 50, 4, fill=KERB)
        c.line([(24, 209), (1216, 209)], WHITE, 4, dash=[30, 24])
        for i, ((n, vh), col) in enumerate(zip(car.FUTURES, COLS)):
            m = int(round(14 * b[i]))
            r = np.random.default_rng(i)
            for j in range(m):
                vv = vh * (1 + 0.18 * r.normal())
                dx = (r.normal() * 0.55) * (1 if vh else 0.4)
                y0, x0 = 329, X(XC)
                c.line([(x0, y0), (x0 + dx * sc * 2, max(102, y0 - vv * 2.2 * sc * 1.9))], col, 4, 0.55)
            if vh == 0 and m:
                c.circ(X(XC), 329, 26, stroke=col, w=3 + b[0] * 6, a=0.8)
        person(c, X(XC), 329 + max(0, (-2.8 - py)) * 12, 15)
        cx = X(x)
        c.rrect(cx - 76, 231, 80, 38, 10, fill=INK)
        c.rrect(cx - 24, 236, 14, 28, 4, fill=(0.55, 0.75, 0.82))
        c.rrect(cx + 6, 246, max(1, v * v / 6 * sc), 8, 3, fill=ACT, a=0.8)
        c.text(24, 420, 'Three possible futures', 34, INK, True)
        for i, ((n, vh), col) in enumerate(zip(car.FUTURES, COLS)):
            y = 440 + i * 66
            c.text(24, y + 37, n, 33, INK)
            c.rrect(290, y + 6, 320, 44, 6, fill=WHITE)
            c.rrect(290, y + 6, max(6, 320 * b[i]), 44, 6, fill=col)
            c.text(626, y + 39, f'{100*b[i]:.0f}%', 34, INK, True)
        c.text(760, 420, 'Speed of the car in km/h', 34, INK, True)
        fx = lambda tt: 760 + tt / T * 400
        fy = lambda s: 616 - s * 3.6 * 4.1
        for s in (0, 18, 36):
            c.line([(760, fy(s / 3.6)), (1160, fy(s / 3.6))], LINE, 3)
            c.text(1216, fy(s / 3.6) + 11, str(s), 32, GRY, al='r')
        c.line([(fx(l[0]), fy(l[2])) for l in L[: k + 1]] if k else [(fx(0), fy(10)), (fx(0), fy(10))], ACT, 7)
        return c.arr()

    fr = [draw(k) for k in range(len(L))]
    i = 22                                                                        # for print: the moment with the slow car
    write_gif(fr[i + 1 :] + [fr[-1]] * 12 + fr[: i + 1], GIF + 'C6_part2_topic4_futures.gif', 11, 64, dither='none', hold_last=3)

if do('average'):
    W, H = 1240, 620
    c = base(W, H, 'Where is the person after 2.5 seconds?')
    c.rrect(24, 84, 1192, 60, 4, fill=KERB)
    c.rrect(24, 144, 1192, 250, 0.1, fill=ROAD)
    c.rrect(24, 394, 1192, 60, 4, fill=KERB)
    for i, (x, y, p, t1, t2, col) in enumerate(((230, 424, '50%', 'waits', 'still at the kerb', GRN), (620, 269, '0%', 'the average', 'in the middle of the road', BAD), (1010, 114, '50%', 'walks across', '3.5 m at 1.4 m/s', DAMB))):
        c.line([(x, 424), (x, y)], col, 7, 0.7, dash=[14, 14]) if y < 424 else None
        person(c, x, 424, 20, a=0.35 if y < 424 else 1)
        person(c, x, y, 24, AMB, 1 if i != 1 else 0.55)
        if i == 1:
            [c.line([(x - 40, y - 40 * s), (x + 40, y + 40 * s)], BAD, 9) for s in (1, -1)]
        c.text(x, 508, p, 46, col, True, 'c')
        c.text(x, 550, t1, 36, INK, True, 'c')
        c.text(x, 590, t2, 33, GRY, False, 'c')
    png(c, 'C6_part2_topic4_average.png')

if do('sample'):
    L = car.samples()
    s = car.summary(L)
    print({k: v for k, v in s.items() if k != 'blocked'}, 'blocked', min(s['blocked']), 'to', max(s['blocked']))
    W, H, sc = 1240, 570, 1190 / 70

    def draw(k):
        t, x, y, v, ox, C_, J, i = L[k]
        c = base(W, H, 'Thirty ideas, five times a second', f'{t:.1f} s, {v*3.6:.0f} km/h')
        XX = lambda a: 24 + (a + 4) * sc
        YY = lambda b: 320 - b * sc * 1.35
        kk = c.c
        kk.save()
        kk.rectangle(24, 84, 1192, 336)
        kk.clip()
        c.rrect(24, 84, 1192, 336, 0.1, fill=KERB)
        c.rrect(24, YY(5.4), 1192, YY(-1.9) - YY(5.4), 0.1, fill=ROAD)
        c.line([(24, YY(1.75)), (1216, YY(1.75))], WHITE, 4, dash=[30, 24])
        box = lambda px, py, col, l=4.5, w=1.8: c.rrect(XX(px) - l * sc / 2, YY(py) - w * sc * 0.67, l * sc, w * sc * 1.35, 8, fill=col)
        for q in sorted(range(len(C_)), key=lambda q: -J[q]):
            a, y1, xs, ys, vv = C_[q]
            bad = J[q] > 900
            c.line([(XX(p), YY(r)) for p, r in zip(xs, ys)], ACT if bad else GRN, 3 if q != i else 9, 0.5 if q != i else 1)
        box(car.VAN, 0, (0.62, 0.42, 0.22), 8, 2.3)
        c.text(XX(car.VAN), YY(0) + 11, 'van', 32, WHITE, True, 'c')
        box(ox, 3.5, THINK)
        box(x, y, INK)
        kk.restore()
        nb = sum(j > 900 for j in J)
        c.text(24, 474, f'{nb} of {len(J)} ideas come too close to something (orange)', 35, ACT, True)
        c.text(24, 532, 'Thick line: the cheapest idea. The car uses its first 0.2 seconds, then it calculates again.', 32, INK)
        return c.arr()

    fr = [draw(k) for k in range(3, len(L))]
    i = next(j for j, l in enumerate(L[3:]) if l[0] > 1.7)                          # for print: both the van and the other car are ahead
    write_gif(fr[i + 1 :] + fr[: i + 1], GIF + 'C6_part2_topic4_sample.gif', 7, 64, dither='none', hold_last=8)

# ================================================================== C6.5: sentences, one action after the other
if do('sentences'):
    acts = {a.name: a for a in pl.actions()}
    names = ['go table cupboard', 'open cupboard', 'take cup cupboard', 'go cupboard table', 'put cup table']
    SLOT = ['robot at', 'hand', 'cupboard', 'cup at', 'teabags', 'kettle', 'fridge', 'milk']
    slot = lambda f: next(i for i, s in enumerate(SLOT) if f.startswith(s))
    W, H = 1240, 690
    fr = []

    def draw(n, state, act=None, phase=0, u=0.0):
        """phase 1: the needs are marked, 2: the change is marked"""
        c = base(W, H, f'Step {n}:  {act.name}' if act else 'At the start: eight true sentences', '')
        k = Kitchen(c, 24, 76, 138)
        k.room(sz=30)
        after = act.result(state) if act else state
        show = after if phase == 2 else state
        k.things(show)
        p = pl.PLACES[place(state)]
        if act and phase == 2:
            p = mix(p, pl.PLACES[place(after)], u)
        k.robot(p, hand(show))
        x = 744
        c.text(x, 108, 'True now', 34, INK, True)
        for i in range(8):
            old = next((f for f in state if slot(f) == i), None)
            new = next((f for f in after if slot(f) == i), None)
            y = 128 + i * 60
            c.rrect(x, y, 472, 52, 8, fill=WHITE)
            if phase == 2 and old != new:
                if old and new:
                    c.rrect(x, y, 472, 52, 8, fill=GRN)
                    c.text(x + 16, y + 37, new, 33, WHITE, True)
                elif new:
                    c.rrect(x, y, 472, 52, 8, fill=GRN)
                    c.text(x + 16, y + 37, new, 33, WHITE, True)
                else:
                    w = c.text(x + 16, y + 37, old, 33, ACT)
                    c.line([(x + 14, y + 27), (x + 20 + w, y + 27)], ACT, 4)
            elif old:
                need = phase == 1 and old in act.needs
                c.rrect(x, y, 472, 52, 8, fill=SENSE) if need else None
                c.text(x + 16, y + 37, old, 33, WHITE if need else INK, need)
        y = 654
        if phase == 1:
            c.text(24, y, 'Needs these sentences. All of them are true, so the step is possible.', 33, SENSE, True)
        elif phase == 2:
            c.text(24, y, 'Changes these sentences. All others stay as they are.', 33, GRN, True)
        else:
            c.text(24, y, 'What is not in the list is false.' if not act else '', 33, GRY)
        return c.arr()

    st = frozenset(pl.start())
    fr += [draw(0, st)] * 14
    for n, nm in enumerate(names, 1):
        a = acts[nm]
        fr += [draw(n, st, a, 1)] * 7
        fr += [draw(n, st, a, 2, ease((k + 1) / 4)) for k in range(4)] + [draw(n, st, a, 2, 1)] * 5
        st = a.result(st)
    write_gif(fr, GIF + 'C6_part2_topic5_sentences.gif', 9, 64, dither='none', hold_last=6)

# ================================================================== C6.5: search, every state one dot
if do('search'):
    A = [a for a in pl.actions() if not any(w in a.name for w in ('fridge', 'stove', 'milk', 'kettle', 'water'))]
    s0 = frozenset(x for x in pl.start() if not any(w in x for w in ('fridge', 'kettle', 'milk')))
    G = frozenset(['cup at table', 'teabag in cup', 'cupboard closed'])      # the same goal as "small kitchen" in C6_part2_numbers.py
    layer, order, par, E, i = {s0: 0}, [s0], {}, [], 0
    while i < len(order):
        u = order[i]
        i += 1
        for a in A:
            if a.possible(u):
                v = a.result(u)
                if v not in layer:
                    layer[v] = layer[u] + 1
                    par[v] = (u, a.name)
                    order.append(v)
                E.append((u, v))
    goal = next(s for s in order if G <= s)
    path, on, u = [], [goal], goal
    while u in par:
        path.append(par[u][1])
        u = par[u][0]
        on.append(u)
    path, on = path[::-1], on[::-1]
    print('states', len(order), 'layers', max(layer.values()), 'goal layer', layer[goal], 'looked before goal', order.index(goal) + 1, path)
    W, H = 1240, 660
    Lm = max(layer.values())
    by, pos = {}, {}
    [by.setdefault(layer[s], []).append(s) for s in order]
    for l in range(Lm + 1):
        q = by[l]
        q.sort(key=lambda s: pos[par[s][0]][1] if s in par else 0)
        for j, s in enumerate(q):
            pos[s] = (70 + 1100 * l / Lm, 300 + (j - (len(q) - 1) / 2) * min(62, 400 / max(1, len(q) - 1)))
    seen = order[: order.index(goal) + 1]
    short = lambda s: s.replace('go table cupboard', 'go to cupboard').replace('go cupboard table', 'go to table').replace('take cup cupboard', 'take cup').replace('put cup table', 'put cup').replace('take teabag cupboard', 'take teabag').replace('drop teabag cup', 'drop teabag').replace(' cupboard', ' cupboard')

    def draw(n, p):
        S = set(seen[:n])
        c = base(W, H, 'One dot is one state of the kitchen', f'{n} looked at')
        for a, b in E:
            if a in S and b in S and layer[b] == layer[a] + 1:
                c.line([pos[a], pos[b]], LINE, 3)
        for i in range(min(p, len(on) - 1)):
            c.line([pos[on[i]], pos[on[i + 1]]], THINK, 7)
        for s in seen[:n]:
            hot = s in on[: p + 1] and p
            c.circ(*pos[s], 13 if not hot else 17, fill=THINK if hot else (GRY if s != s0 else INK))
        if n >= len(seen):
            c.circ(*pos[goal], 25, stroke=GRN, w=6)
            c.text(pos[goal][0], pos[goal][1] + 60, 'goal', 34, GRN, True, 'c')
        c.text(pos[s0][0] - 34, pos[s0][1] + 56, 'start', 34, INK, True)
        if p:
            t = [f'{i+1} {short(q)}' for i, q in enumerate(path[:p])]
            for r in range(3):
                c.text(24, H - 104 + 42 * r, ',  '.join(t[4 * r : 4 * r + 4]), 33, THINK, True)
        return c.arr()

    fr = []
    for n in range(1, len(seen) + 1):
        fr += [draw(n, 0)] * (2 if n < 8 else 1)
    fr += [fr[-1]] * 4
    for p in range(1, len(path) + 1):
        fr += [draw(len(seen), p)] * 3
    write_gif(fr, GIF + 'C6_part2_topic5_search.gif', 10, 64, dither='none', hold_last=28)

# ================================================================== C6.5: look, compare, plan again
if do('replan'):
    G, AC = TEA, pl.actions()
    bel = frozenset(pl.start())
    tru = bel - {'cup at cupboard'} | {'cup at sink'}
    plan_, _ = pl.plan(bel, G, AC)
    L, lst, done = [('plan', list(plan_), 0, bel, tru, None)], list(plan_), 0
    while done < len(lst):
        a = lst[done]
        ok = a.possible(tru)
        bel = a.result(bel)
        tru = a.result(tru) if ok else tru
        L.append(('ok' if ok else 'bad', list(lst), done, bel, tru, a))
        done += 1
        if not ok:
            bel = tru
            new, _ = pl.plan(bel, G, AC)
            L.append(('look', list(lst), done, bel, tru, None))
            lst, done = new, 0
            L.append(('plan', list(lst), 0, bel, tru, None))
    print('events', len(L), 'second plan', len(lst))
    W, H = 1240, 680

    def draw(ev, u, num):
        k, lst, d, bel, tru, a = ev
        c = base(W, H, f'Plan {num}: {len(lst)} steps')
        K = Kitchen(c, 524, 84, 142)
        K.room(sz=31)
        K.things(tru)
        at = place(tru)
        p = pl.PLACES[at]
        if a and a.name.startswith('go'):
            q = a.name.split()
            p = mix(pl.PLACES[q[1]], pl.PLACES[q[2]], u)
        K.robot(p, hand(tru), k == 'bad')
        i0 = max(0, min(d - 5, len(lst) - 13))
        for i, s in enumerate(lst[i0 : i0 + 13]):
            j = i + i0
            yy = 84 + i * 41
            now = j == d and a is not None
            cl = (ACT if k != 'bad' else BAD) if now else (BAD if k == 'look' and j == d - 1 else GRN if j < d else GRY)
            if now:
                c.rrect(18, yy - 2, 490, 40, 8, fill=cl)
            c.text(30, yy + 29, f'{j+1}  {s.name}', 32, WHITE if now else cl, now)
        msg = {'ok': '', 'bad': 'the cup is not in the cupboard', 'look': 'looks around: the cup is in the sink', 'plan': 'makes a new plan from here' if num > 1 else ''}[k]
        if msg:
            c.rrect(560, 616, 620, 54, 12, fill=BAD if k == 'bad' else THINK)
            c.text(870, 654, msg, 34, WHITE, True, 'c')
        return c.arr()

    fr, n = [], 1
    for i, ev in enumerate(L):
        if ev[0] == 'plan' and i:
            n += 1
        if ev[0] == 'ok' and ev[5].name.startswith('go'):
            fr += [draw(ev, (j + 1) / 3, n) for j in range(3)]
        elif ev[0] == 'ok':
            fr += [draw(ev, 1, n)] * 2
        else:
            fr += [draw(ev, 1, n)] * (10 if ev[0] in ('bad', 'look') else 6)
        if ev[0] == 'plan' and i:
            cut = len(fr)
    fr += [draw(('ok', L[-1][1], len(L[-1][1]), L[-1][3], L[-1][4], None), 1, n)] * 14
    write_gif(fr[cut:] + fr[:cut], GIF + 'C6_part2_topic5_replan.gif', 9, 64, dither='none', hold_last=2)

# ================================================================== C6.5: task planner and geometry
if do('geom'):
    W, H = 1240, 650
    fr = []
    CUP, MILK, SIDE, HOME = (820, 250), (790, 350), (1080, 330), (800, 570)
    R_ = lambda a, b, p: abs((b[0] - a[0]) * (a[1] - p[1]) - (a[0] - p[0]) * (b[1] - a[1])) / math.dist(a, b)
    print('distance of the milk from the straight way of the hand:', round(R_(HOME, CUP, MILK)), 'needs', 48 + 34)

    def draw(plan, cur, msg, mc, hnd, milk, cup, hold, line=None, fact=None, done=()):
        c = base(W, H, 'Two planners, one job: “take the cup”')
        c.text(24, 124, 'Task planner: which step?', 34, THINK, True)
        c.text(620, 124, 'Geometry: does the arm fit?', 34, SENSE, True)
        for i, t in enumerate(plan):
            y = 150 + i * 68
            cur_ = i == cur
            c.rrect(24, y, 500, 58, 10, fill=(GRN if i in done else THINK if cur_ else WHITE), stroke=LINE, lw=3)
            c.text(46, y + 40, f'{i+1}  {t}', 34, WHITE if cur_ or i in done else INK, True)
        if fact:
            c.rrect(24, 456, 500, 64, 10, fill=ACT)
            c.text(274, 499, fact, 33, WHITE, True, 'c')
        c.rrect(620, 146, 596, 268, 10, fill=WOOD)
        c.text(1200, 182, 'shelf, from above', 31, BROWN, al='r')
        c.rrect(620, 414, 596, 170, 0.1, fill=WHITE)
        if line:
            c.line([HOME, line[0]], line[1], 96, 0.25)
            c.line([HOME, line[0]], line[1], 4, 1, dash=[12, 12])
        c.circ(*cup, 34, fill=WHITE, stroke=INK, w=4)
        c.text(cup[0], cup[1] + 10, 'cup', 30, INK, True, 'c')
        c.rrect(milk[0] - 36, milk[1] - 34, 72, 68, 6, fill=(0.36, 0.45, 0.80))
        c.text(milk[0], milk[1] + 10, 'milk', 31, WHITE, True, 'c')
        x, y = hnd
        a = math.atan2(y - (H + 160), x - 800)
        c.c.save()
        c.c.rectangle(620, 100, 596, 484)
        c.c.clip()
        c.line([(800, H + 120), (x - 30 * c_(a), y - 30 * s_(a))], INK, 30)
        c.c.restore()
        n = (-s_(a), c_(a))
        g = 42 if not hold else 38
        q = lambda u, s: (x + u * c_(a) + n[0] * s * g, y + u * s_(a) + n[1] * s * g)
        for sd in (1, -1):
            c.line([q(-26, sd), q(22, sd)], ACT, 11)
        c.line([q(-26, 1), q(-26, -1)], ACT, 11)
        c.text(24, 628, msg, 36, mc, True)
        return c.arr()

    P1 = ['take cup', 'put cup on the table']
    P2 = ['take milk', 'put milk aside', 'take cup', 'put cup on the table']
    fr += [draw(P1, 0, 'By the sentences, step 1 is possible.', THINK, HOME, MILK, CUP, 0)] * 10
    fr += [draw(P1, 0, 'The hand would touch the milk.', ACT, HOME, MILK, CUP, 0, (CUP, ACT))] * 14
    fr += [draw(P1, 0, 'The task planner gets a new sentence.', ACT, HOME, MILK, CUP, 0, (CUP, ACT), 'milk in the way of cup')] * 6
    a0 = len(fr)
    fr += [draw(P1, 0, 'The task planner gets a new sentence.', ACT, HOME, MILK, CUP, 0, (CUP, ACT), 'milk in the way of cup')] * 6
    fr += [draw(P2, -1, 'It plans again with this sentence.', THINK, HOME, MILK, CUP, 0, None, 'milk in the way of cup')] * 12
    fr += [draw(P2, 0, 'The way to the milk is free.', SENSE, mix(HOME, MILK, ease((k + 1) / 9)), MILK, CUP, 0, (MILK, GRN)) for k in range(9)]
    for k in range(12):
        q = mix(MILK, SIDE, ease((k + 1) / 12))
        fr.append(draw(P2, 1, 'The milk goes to a free place.', SENSE, q, q, CUP, 1, done=(0,)))
    fr += [draw(P2, 2, 'Back to the front.', SENSE, mix(SIDE, HOME, ease((k + 1) / 6)), SIDE, CUP, 0, done=(0, 1)) for k in range(6)]
    fr += [draw(P2, 2, 'Now the way to the cup is free.', SENSE, mix(HOME, CUP, ease((k + 1) / 9)), SIDE, CUP, 0, (CUP, GRN), done=(0, 1)) for k in range(9)]
    for k in range(9):
        q = mix(CUP, HOME, ease((k + 1) / 9))
        fr.append(draw(P2, 3, 'Both planners agree.', GRN, q, SIDE, q, 1, done=(0, 1, 2)))
    fr += [fr[-1]] * 10
    write_gif(fr[a0:] + fr[:a0], GIF + 'C6_part2_topic5_geometry.gif', 9, 64, dither='none', hold_last=2)

# ================================================================== C6.6: the model calls tools
if do('tools'):
    MSG = [
        ('u', 'Please bring a cup of tea to room 202.'),
        ('m', 'look_for("cup of tea")'),
        ('r', 'found: 1 cup on the kitchen table'),
        ('m', 'pick("cup on the kitchen table")'),
        ('e', 'failed: the handle points to the wall'),
        ('m', 'go_to("other side of the table")'),
        ('r', 'arrived after 6 s'),
        ('m', 'pick("cup on the kitchen table")'),
        ('r', 'done, holding 0.3 kg'),
        ('m', 'go_to("room 202")'),
        ('r', 'arrived after 48 s, the door is closed'),
        ('m', 'knock_and_wait(), hand_over()'),
        ('r', 'done, the hand is empty'),
    ]
    W, H = 1240, 700
    ST = {'u': ('person', AMB, INK), 'm': ('model asks', THINK, WHITE), 'r': ('robot answers', SENSE, WHITE), 'e': ('robot answers', ACT, WHITE)}

    def draw(n, part):
        c = base(W, H, 'A language model that can call programs')
        show = MSG[: n + 1]
        k0 = max(0, len(show) - 8)
        for i, (w, t) in enumerate(show[k0:]):
            y = 76 + i * 77
            nm, col, fg = ST[w]
            tx = t if i < len(show) - k0 - 1 else t[: int(len(t) * part)]
            x = 24 if w == 'u' else 256 if w == 'm' else 330
            c.rrect(x, y, 1216 - x if w != 'u' else 960, 64, 12, fill=col)
            c.text(x + 22, y + 43, tx, 34, fg, True)
            c.text(24 if w != 'u' else 1216, y + 43, nm, 33, col if w != 'u' else DAMB, True, 'l' if w != 'u' else 'r')
        return c.arr()

    fr = []
    for n, (w, t) in enumerate(MSG):
        fr += [draw(n, p) for p in ((0.35, 0.7) if w in 'um' else ())]
        fr += [draw(n, 1)] * (6 if w in 'mr' else 9)
    i = sum((2 if w in 'um' else 0) + (6 if w in 'mr' else 9) for w, _ in MSG[:8])        # for print: the failed grip is in view
    write_gif(fr[i:] + [fr[-1]] * 12 + fr[:i], GIF + 'C6_part2_topic6_tools.gif', 10, 48, dither='none', hold_last=4)

# ================================================================== C6.6: propose, check, repair
if do('check'):
    st = frozenset(pl.start())
    from domain import read_plan

    PF = ROOT + '/webots_exercises/C6_2_tea_time/plans/'
    V = [read_plan(PF + f + '.txt') for f in ('closed_door', 'two_hands', 'good')]
    ans = [pl.check(v, st, TEA) for v in V]
    print([a if not a[0] else True for a in ans])
    W, H = 1240, 690

    def draw(v, plan, m, bad, msg, mc, ph):
        c = base(W, H, 'Propose, check, repair', f'attempt {v}')
        c.text(24, 106, 'The model proposes a plan', 34, THINK, True)
        c.text(704, 106, 'The checker keeps the list', 34, SENSE, True)
        c.rrect(24, 122, 656, 484, 12, fill=WHITE)
        for i, a in enumerate(plan[:20]):
            if ph == 0 and i >= m:
                break
            x, y = 40 + (i // 10) * 340, 162 + (i % 10) * 47
            col = INK if ph == 0 or i > m or (i == m and bad is None) else (BAD if i == bad else GRN)
            c.text(x, y, f'{i+1} {a.name}', 32, col, ph == 1 and i == bad)
        s = st
        for a in plan[: m if ph else 0]:
            s = a.result(s) if a.possible(s) else s
        c.rrect(704, 122, 512, 484, 12, fill=WHITE)
        for i, x in enumerate(sorted(x for x in s if 'milk' not in x and 'fridge' not in x)[:10]):
            c.text(724, 162 + i * 47, x, 32, GRY)
        c.text(24, 656, msg, 35, mc, True)
        return c.arr()

    fr, mark = [], 0
    for v, (plan_, (ok, why)) in enumerate(zip(V, ans), 1):
        for k in range(1, 5):
            fr += [draw(v, plan_, int(len(plan_) * k / 4 + 0.5), None, 'The model writes a plan.', THINK, 0)] * 2
        b = None if ok else int(why.split(',')[0].split()[1]) - 1
        last = len(plan_) if ok else b
        for m in range(0, last + 1):
            fr += [draw(v, plan_, m, None, 'Is everything true that this step needs?', SENSE, 1)] * (2 if last < 6 else 1)
        if not ok:
            fr += [draw(v, plan_, b, b, f'Back to the model: step {b+1} is not possible, because “{why.split("not true: ")[1]}” is not true.', BAD, 1)] * 14
            mark = len(fr)
        else:
            fr += [draw(v, plan_, last, None, 'Every step is possible, and the goal is reached. Now the robot may start.', GRN, 1)] * 20
    write_gif(fr[mark:] + fr[:mark], GIF + 'C6_part2_topic6_check.gif', 9, 64, dither='none', hold_last=2)

if do('exercise'):
    # the recording of experiment 2 in Webots (made by C6_shared_opener_animations_part1_and_recordings.py, sim2), shorter and without the
    # number of steps, because the slide says "predict first". So the first picture here is the beginning, not the result.
    im = Image.open(GIF + 'C6_part2_slide36_simulation_sim2.gif')
    out = []
    for k in range(14, im.n_frames):
        im.seek(k)
        a = np.array(im.convert('RGB'))
        c = Cv(a.shape[1], 96)
        c.text(20, 42, 'Goal: tea in the cup, cupboard closed, kettle at the stove', 34, INK, True)
        c.text(20, 80, 'The robot carries out its own plan. How many steps?', 31, ACT, True)
        a[:96] = c.arr()
        out.append(a)
    write_gif(out + out[-1:] * 6, GIF + 'C6_part2_exercise_tea_time.gif', 12, 128, dither='none')


# ================================================================== Go deeper
if do('shelf'):
    sh = pl.shelf_random(random.Random(154))
    b = pl.TaskAndMotion(sh, random.Random(154))
    print(b.facts, [x[:2] for x in b.plan], b.samples)
    W, H, sc = 1240, 900, 8.6
    c = base(W, H)
    look, now = [], pl.Shelf(sh.things)
    trial = random.Random(1)
    angles = [math.radians(a) for a in range(-48, 49, 8)]
    texts = [
        ('1  Take the cup?', ['Every sampled way touches', 'something, the best one only C:', '“C is in the way of the cup”']),
        ('2  Then take C first?', ['Here, too, something is in', 'the way. New sentence:', '“A is in the way of C”']),
        ('3  A away, C away, cup', ['Samples find free places for', 'A and C. Now the way to the', 'cup is free.']),
    ]
    final = pl.Shelf(sh.things)
    for what, n, a, *p in b.plan[:-1]:
        final.things[n] = (*p[0], final.things[n][2])
    for i, (name, S_) in enumerate((('cup', now), ('C', now), ('cup', final))):
        x0, y0 = 24, 24 + i * 292
        XY = lambda p: (x0 + p[0] * sc, y0 + 262 - p[1] * sc)
        c.rrect(x0, y0, 60 * sc, 264, 8, fill=WOOD)
        tries = [(a, h) for n, hits, _ in b.log if n == name and i < 2 for a, h in hits][:20] if i < 2 else [(b.plan[-1][2], [])]
        t = S_.things[name]
        for a, h in tries:
            L_ = t[1] / math.cos(a)
            c.c.save()
            c.c.rectangle(x0, y0, 60 * sc, 264)
            c.c.clip()
            c.line([XY((t[0] + math.sin(a) * L_, 0)), XY(t)], GRN if not h else BAD, 5 if h else 78, 0.75 if h else 0.4)
            c.c.restore()
        for n, (x, y, r) in S_.things.items():
            c.circ(*XY((x, y)), r * sc, fill=WHITE if n == 'cup' else THINK if n in 'AC' else GRY, stroke=INK, w=3)
            c.text(XY((x, y))[0], XY((x, y))[1] + 11, n, 32, INK if n == 'cup' else WHITE, True, 'c')
        c.text(570, y0 + 62, texts[i][0], 40, [BAD, BAD, GRN][i], True)
        for j, l in enumerate(texts[i][1]):
            c.text(570, y0 + 112 + j * 44, l, 36, INK)
    png(c, 'C6_part2_G15_shelf.png')

if do('matters'):
    P, _ = pl.plan(pl.start(), TEA, pl.actions())
    need = pl.matters(P, TEA)
    first = {}
    for i, n in enumerate(need[:-1]):
        for f in n:
            first.setdefault(f, i)
    rows = sorted(first, key=lambda f: (first[f], f))
    rows = ['robot at'] + [f for f in rows if not f.startswith('robot at')]
    AT = {'table': 'T', 'cupboard': 'C', 'stove': 'S', 'sink': 'W'}
    W, H = 1240, 850
    c = base(W, H, 'Which sentences does the rest of the plan need?')
    X0, Y0, w, h = 330, 126, 46.5, (H - 254) / len(rows)
    for i in range(19):
        c.text(X0 + (i + 0.5) * w, Y0 - 14, str(i + 1), 30, GRY, True, 'c')
    for j, f in enumerate(rows):
        y = Y0 + j * h
        c.text(X0 - 14, y + h / 2 + 11, f, 31, INK, al='r')
        for i in range(19):
            must, uses = f in need[i], f in P[i].needs or f == 'robot at'
            c.rrect(X0 + i * w + 2, y + 3, w - 4, h - 6, 4, fill=SENSE if uses else (0.62, 0.82, 0.83) if must else WHITE)
            if f == 'robot at':
                place = [n.split()[-1] for n in need[i] if n.startswith('robot at')]
                assert len(place) == 1 and f'robot at {place[0]}' in P[i].needs
                c.text(X0 + (i + 0.5) * w, y + h / 2 + 11, AT[place[0]], 31, WHITE, True, 'c')
    y = H - 44
    for x, col, t in ((60, SENSE, 'this step needs it'), (380, (0.62, 0.82, 0.83), 'a later step or the goal needs it'), (870, WHITE, 'does not matter now')):
        c.rrect(x, y - 4, 34, 34, 4, fill=col, stroke=LINE, lw=2)
        c.text(x + 48, y + 24, t, 33, INK)
    c.text(60, H - 66, 'robot at:  T table,  C cupboard,  S stove,  W sink (water)', 33, INK)
    print('rows', len(rows), rows)
    png(c, 'C6_part2_G16_what_matters.png')
