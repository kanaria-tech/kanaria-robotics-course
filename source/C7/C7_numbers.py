"""All calculated numbers of lecture C7 that do not come from Webots.   .venv/bin/python C7/C7_numbers.py [part ...]
Writes C7/C7_numbers.json. The café, the prices and the planner are the files of the exercise C7_full_bowl."""
import json
import random
import sys
from math import atan, cos, degrees, exp, hypot, pi, sin, sqrt
from pathlib import Path
from statistics import mean, median
from time import perf_counter

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import C7_exercise_without_webots as cafe  # noqa: E402
from C7_exercise_without_webots import DAMP, FAST, WAY, bowl, many, planner  # noqa: E402
from cafe_map import FIXED, GUEST, START, TROLLEY, round_thing  # noqa: E402
from planner import DT, SIZE, Plan, PriceList, backwards, down_the_map, drive, improve, limited, move  # noqa: E402

OUT = HERE / 'C7_numbers.json'
G = 9.81
ROBOT = (*START, 0.0, 0.0)
DELIVERED = (1.0, 3.5, 10.0)
parts = {}


def part(f):
    parts[f.__name__] = f
    return f


def prices(waiting=1.0, spilling=3.5, closeness=10.0, grip=0.6, things=FIXED):
    return PriceList(waiting, spilling, closeness, grip, WAY, things)


def summary(rows):
    ok = [r for r in rows if r['end'] == 'served' and r['tilt'] <= cafe.SPILL]
    t = sorted(r['time'] for r in rows if r['end'] == 'served')
    return dict(n=len(rows), full=len(ok), touched=sum(r['end'].startswith('touched') for r in rows), late=sum(r['end'] == 'too late' for r in rows),
                spilled=sum(r['tilt'] > cafe.SPILL for r in rows), time=mean(t) if t else None, first=t[0] if t else None, last=t[-1] if t else None,
                tilt=median(r['tilt'] for r in rows), gap=min(r['gap'] for r in rows))


@part
def straight():
    """4 m straight on, only two prices: 1 point per second, c points for push squared per second. Best push falls in a straight line."""
    d, out = 4.0, {}
    for c in (0.1, 1.0, 5.0):
        T = (36 * c * d * d) ** 0.25
        out[f'c {c:g}'] = dict(T=T, first_push=6 * d / T**2, top=1.5 * d / T, points_time=T, points_push=12 * c * d * d / T**3)
        t = np.arange(0.5, 20, 0.001)
        assert abs(t[np.argmin(t + 12 * c * d * d / t**3)] - T) < 0.002
    out['table'] = {str(T): (T, 12 * d * d / T**3, T + 12 * d * d / T**3) for T in (3.0, 4.0, 4.9, 6.0, 8.0)}
    out['quickest with 1 m/s2'] = dict(T=2 * sqrt(d), top=sqrt(d))
    out['quickest with 1 m/s2 and 1.5 m/s'] = 1.5 / 1 * 2 + (d - 1.5**2) / 1.5
    return out


@part
def limits():
    stop = lambda v, a: v * v / (2 * a)
    return dict(push_dry=0.6 * G, push_slippery=0.05 * G, stop_dry_motor=stop(1.0, 2.0), stop_slippery=stop(1.0, 0.05 * G), stop_time_slippery=1 / (0.05 * G),
                bend_dry=0.6 * G / 1.0, slowest_radius_slippery_at_1=1 / (0.05 * G), tilt_1=degrees(atan(1 / G)), push_15=G * np.tan(np.radians(15)))


@part
def soup():
    """The pendulum of the soup in a bowl of radius 0.10 m, 0.06 m deep. Sudden push of 1 m/s2 for a time T, then none."""
    x = 1.8412
    w = sqrt(G * x / 0.10 * np.tanh(x * 0.06 / 0.10))
    out = dict(w=w, per_second=w / 2 / pi, period=2 * pi / w, length=G / w / w, overshoot=1 + exp(-pi * DAMP / sqrt(1 - DAMP**2)), code=(FAST, cafe.LENGTH))

    def swing(push, seconds=3.0, h=0.001):
        p = q = 0.0
        path = []
        for i in range(round(seconds / h)):
            q += h * (-FAST**2 * p - 2 * DAMP * FAST * q - push(i * h))
            p += h * q
            path.append(degrees(atan(-p / cafe.LENGTH)))
        return np.array(path)
    T = 2 * pi / FAST
    sudden = swing(lambda t: 1.0 if t < 1.0 else 0.0)
    one = swing(lambda t: 1.0 if t < T else 0.0)
    ramp = swing(lambda t: min(1.0, t / T))
    long = swing(lambda t: 1.0)
    out |= dict(static=degrees(atan(1 / G)), peak=float(long.max()), after_one_period=float(abs(one[round(T / 0.001) + 1:]).max()),
                after_half=float(abs(swing(lambda t: 1.0 if t < T / 2 else 0.0)[round(T / 2 / 0.001) + 1:]).max()), ramp_peak=float(ramp.max()),
                sudden_after_1s=float(abs(sudden[1001:]).max()), push_for_15_sudden=G * np.tan(np.radians(15)) / out['overshoot'])
    return out


@part
def count():
    return dict(numbers=2 * 25, all_with_ten_values=f'10^{2 * 25}', seconds_at_a_billion_per_second=f'10^{50 - 9}', age_of_universe_s='4.4e17')


@part
def points():
    """The points of three complete movements in the empty café, counted with three price lists (without the trolley)."""
    out = {}
    logs = {}
    for name, s in (('quick', 1.0), ('delivered', 3.5), ('gentle', 12.0)):
        log = []
        r = bowl(random.Random(1), log=log, trolley='none', spilling=s)
        logs[name] = (r, log)
    for name, (r, log) in logs.items():
        wait = sum(WAY(q[1], q[2])[0] for q in log) * DT
        push = sum(q[6][0] ** 2 + (q[4] * q[5]) ** 2 for q in log) * DT
        out[name] = dict(time=r['time'], tilt=r['tilt'], gap=r['gap'], waiting=wait, push=push, **{f'total with {c:g}': wait + c * push for c in (1.0, 3.5, 12.0)})
    return out


@part
def curve():
    """Time and tilt of the best movement for many prices of strong pushes, empty café (without Webots)."""
    return {f'{s:g}': summary(many(1, trolley='none', spilling=s)) for s in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 6.0, 8.0, 12.0, 20.0)}


@part
def stays():
    """No price for waiting: the best plan is to stand still."""
    p = Plan(ROBOT, prices(waiting=0.0), 0.6, 2.5)
    q = Plan(ROBOT, prices(closeness=0.0), 0.6, 2.5)
    rows = {str(c): summary(many(1, trolley='none', closeness=c)) for c in (0.0, 3.0, 10.0, 30.0, 100.0)}
    return dict(points=p.points, moved=hypot(p.places[-1][0] - START[0], p.places[-1][1] - START[1]), closeness=rows, q=q.points)


def rounds_of(robot, guess, pl, n):
    """Points and places after 0, 1, 2 ... rounds of improving"""
    out, pushes = [], guess
    for k in range(n + 1):
        points_, pushes_, places = improve(robot, guess, pl, rounds=k)
        out.append((points_, pushes_, places))
    return out


@part
def improving():
    """One plan from the start in the empty café, first guess: stand still."""
    pl, out = prices(), {}
    for name, guess in (('stand still', [(0.0, 0.0)] * 25), ('down the map', down_the_map(ROBOT, 25, WAY))):
        out[name] = [r[0] for r in rounds_of(ROBOT, guess, pl, 8)]
    whole = down_the_map(ROBOT, 90, WAY)
    rounds = rounds_of(ROBOT, whole, pl, 8)
    out['whole way'] = dict(points=[r[0] for r in rounds], places=[[p[:2] for p in r[2][::2]] for r in rounds], pushes=[[q[0] for q in r[1][::2]] for r in rounds],
                            tilt=[max(degrees(atan(hypot(q[0], a[3] * a[4]) / G)) for q, a in zip(r[1], r[2][1:])) for r in rounds],
                            gap=[Plan.smallest_gap(r[2], pl) for r in rounds])
    # nudge one number after the other by 0.01 m/s2 (a larger nudge also counts the price of the push itself: with 0.1 the last slopes get the wrong sign)
    base = [(0.0, 0.0)] * 25
    p0 = pl.total(drive(ROBOT, base), base)
    slopes = []
    for k in range(25):
        b = list(base)
        b[k] = (0.01, 0.0)
        slopes.append((pl.total(drive(ROBOT, b), b) - p0) / 0.01)
    one = [(1.0, 0.0)] + base[1:]
    out['nudge'] = dict(points=p0, waiting=2.5 * WAY(*START[:2])[0], end=1.5 * WAY(*START[:2])[0], slopes=slopes, first=p0 + 0.01 * slopes[0], last=p0 + 0.01 * slopes[-1],
                        whole_push=pl.total(drive(ROBOT, one), one) - p0)
    return out


@part
def valleys():
    """A table in the way: 3 m straight on, table of radius 0.45 m a little to the left of the line. First guesses: a little left, a little right."""
    class Straight:
        goal = (4.0, 0.0)

        def __call__(self, x, y):
            m = max(1e-6, hypot(4.0 - x, y))
            return m, (x - 4.0) / m, y / m
    out = {}
    pl = PriceList(1.0, 3.5, 10.0, 0.6, Straight(), [round_thing(2.0, 0.10, 0.45)])
    robot = (0.0, 0.0, 0.0, 0.8, 0.0)
    for name, turn in (('left', 1.0), ('right', -1.0)):
        guess = [(0.4 if k < 8 else 0.0, turn * (4 if k < 3 else -4 if 7 < k < 11 else -4 if 18 < k < 21 else 0)) for k in range(35)]
        points_, pushes, places = improve(robot, guess, pl, rounds=40)
        out[name] = dict(guess=pl.total(drive(robot, guess), guess), points=points_, places=[p[:2] for p in places], first=[p[:2] for p in drive(robot, guess)],
                         gap=min(pl.things[0](p[0], p[1])[0] - SIZE for p in places))
    return out


@part
def guesses():
    """Which first guess wins, how many rounds and how long, on the way of the delivered robot with the trolley. 20 bowls."""
    wins, cold, warm, better, late = {'old plan': 0, 'down the map': 0, 'brake': 0}, [], [], [], []
    original = Plan.__init__

    def init(self, robot, pl, grip, seconds, old=None):
        original(self, robot, pl, grip, seconds, old)
        if old is None:
            return
        steps = round(seconds / DT)
        g = [('old plan', (old.pushes[old.age:] + [(0.0, 0.0)] * steps)[:steps]), ('down the map', down_the_map(robot, steps, pl.way)), ('brake', planner.brake(robot, steps, 0.6))]
        res = {}
        for name, guess in g:
            begin = perf_counter()
            p, _, places = improve(robot, guess, pl)
            ms = 1000 * (perf_counter() - begin)
            n = next(k for k in range(9) if improve(robot, guess, pl, rounds=k)[0] <= 1.01 * p)
            ok = Plan.smallest_gap(places, pl) >= 0
            res[name] = (p if ok else 1e9, n, ms)
        best = min(res, key=lambda k: res[k][0])
        wins[best] += 1
        warm.append(res['old plan'][1:])
        cold.append(res['down the map'][1:])
        better.append(res['old plan'][0] - res[best][0] if res['old plan'][0] < 1e8 else None)
    Plan.__init__ = init
    try:
        rows = many(20, trolley='hesitates')
    finally:
        Plan.__init__ = original
    return dict(wins=wins, plans=len(warm), rounds_old=mean(w[0] for w in warm), rounds_map=mean(c[0] for c in cold), rounds_old_most=max(w[0] for w in warm),
                rounds_map_most=max(c[0] for c in cold), ms_old=mean(w[1] for w in warm), ms_map=mean(c[1] for c in cold), bowls=summary(rows))


@part
def look():
    """Look ahead without the trolley: with the delivered price at the end of the plan, and with other prices there."""
    out = {}
    for end in (0.0, 1.5, 4.0, 8.0):
        planner.END = end
        for s in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0):
            out[f'end {end:g} look {s:g}'] = summary(many(1, trolley='none', look_ahead=s))
    planner.END = 1.5
    return out


@part
def seconds():
    """Time for one plan against the look ahead, for every second state on the way of the delivered robot (empty café). Three first guesses: the plan of
    the state before, the map, braking. Each plan is made five times and the shortest time counts, so that other programs disturb less."""
    log = []
    bowl(random.Random(1), log=log, trolley='none')
    out = {}
    for s in (0.5, 1.0, 2.5, 5.0, 10.0):
        ms = []
        for p, q in list(zip(log, log[1:]))[::2]:
            old = Plan(p[1:6], prices(), 0.6, s)
            old.age = 1
            each = []
            for _ in range(5):
                begin = perf_counter()
                Plan(q[1:6], prices(), 0.6, s, old)
                each.append(1000 * (perf_counter() - begin))
            ms.append(min(each))
        out[f'{s:g}'] = dict(plans=len(ms), mean=mean(ms), longest=max(ms))
    return out


@part
def lateness():
    """The plan is ready some tenths of a second after the measurement. 100 bowls each, hesitating colleague."""
    return {f'{late:g} {"forecast" if f else "no"}': summary(many(100, trolley='hesitates', late=late, forecast=f))
            for late in (0.0, 0.1, 0.2, 0.3, 0.4) for f in ((False, True) if late else (False,))}


@part
def never_looks():
    """The best movement for the empty room, driven without looking: how often does the trolley stand in the way? 1,000 trips each.
    And: where does the robot arrive if it stood wrongly by 2 degrees, or if it is 1% too quick?"""
    from simple import finished_path
    from cafe_map import TROLLEY_TO, Colleague  # noqa: F401
    path = finished_path(ROBOT, 1.0, 3.5, 10.0, 0.6, WAY, FIXED)
    out = dict(time=(len(path) - 1) * DT, end=hypot(path[-1][0] - GUEST[0], path[-1][1] - GUEST[1]))
    for does in ('crosses', 'hesitates'):
        r, hits = random.Random(1), 0
        for _ in range(1000):
            now = Colleague(does, r).now
            hits += any(hypot(p[0] - now(k * DT)[0], p[1] - now(k * DT)[1]) < SIZE + TROLLEY for k, p in enumerate(path))
        out[does] = hits
    a = np.radians(2)
    dx, dy = path[-1][0] - START[0], path[-1][1] - START[1]
    turned = (START[0] + dx * cos(a) - dy * sin(a), START[1] + dx * sin(a) + dy * cos(a))
    out['miss with 2 degrees'] = hypot(turned[0] - path[-1][0], turned[1] - path[-1][1])
    x, y, h = ROBOT[:3]
    for p, q in zip(path, path[1:]):                       # 1% more on the left wheel: it turns to the right a little all the time
        step, turn = hypot(q[0] - p[0], q[1] - p[1]), q[2] - p[2]
        left, right = step - turn * 0.18, step + turn * 0.18
        left *= 1.01
        step, turn = (left + right) / 2, (right - left) / 0.36
        x, y, h = x + step * cos(h + turn / 2), y + step * sin(h + turn / 2), h + turn
    out['miss with 1% on one wheel'] = hypot(x - path[-1][0], y - path[-1][1])
    return out


if __name__ == '__main__':
    found = json.loads(OUT.read_text()) if OUT.exists() else {}
    for name in sys.argv[1:] or parts:
        begin = perf_counter()
        r = parts[name]()
        found = json.loads(OUT.read_text()) if OUT.exists() else {}
        found[name] = r
        OUT.write_text(json.dumps(found, indent=1, default=float))
        print(f'{name} ({perf_counter() - begin:.0f} s)', json.dumps({k: v for k, v in r.items()}, default=float)[:1800], flush=True)
