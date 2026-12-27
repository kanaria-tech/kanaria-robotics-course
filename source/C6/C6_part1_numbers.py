"""All numbers of the lecture C6_1 that can be computed, in the order of the slides. Results: printed, and in C6_part1_numbers.json.

    .venv/bin/python C6/C6_part1_numbers.py

The delays are simulated with C6_part1_latency_simulation.py (random phases), the trees of the exercise with C6_part1_webots_variants.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import heapq, json, math, random
from statistics import NormalDist

import numpy as np

J = {}


def up(x, step=0.01):
    """a needed distance or time is rounded up"""
    return math.ceil(x / step - 1e-9) * step


def head(t):
    print('\n== ' + t)


def stats(q):
    q = sorted(q)
    n = len(q)
    return dict(min=q[0], mean=sum(q) / n, p95=q[int(0.95 * n)], max=q[-1])


def show(name, q, more=''):
    s = q if isinstance(q, dict) else stats(q)
    print(f'{name:46s} min {s["min"]:6.1f}  mean {s["mean"]:6.1f}  95% {s["p95"]:6.1f}  max {s["max"]:6.1f}  {more}')
    return s


# ------------------------------------------------------------------ C6.1
head('C6.1 thinking while a person walks')
print('2 s at 1.4 m/s = %.1f m;  0.1 s = %.2f m;  0.01 s = %.3f m' % (2 * 1.4, 0.1 * 1.4, 0.01 * 1.4))

# ------------------------------------------------------------------ C6.2
head('C6.2 flags and arrows')
print('5 flags', 2**5, '10 flags', 2**10, '| 6 states x 3 events', 6 * 3, '| 8 x 5', 8 * 5)

# ------------------------------------------------------------------ C6.3
head('C6.3 the chain: laser 100/5, map 200/15, path follower 50/10, wheels 10/1, motor 50 ms')
BASE = [(100, 5), (200, 15), (50, 10), (10, 1)]
MOTOR = 50
N = 10000


def chain(stages, r, motor=MOTOR):
    """every program has its own clock with a random phase. stages: (period, work) in ms. Returns total, waited"""
    t = w = 0.0
    for p, c in stages:
        x = r.random() * p
        w += x
        t += x + c
    return t + motor, w


def run(stages, seed=6, motor=MOTOR):
    r = random.Random(seed)
    return [chain(stages, r, motor)[0] for _ in range(N)]


def exact(stages, motor=MOTOR):
    c = sum(q[1] for q in stages) + motor
    return c, c + sum(q[0] for q in stages) / 2, c + sum(q[0] for q in stages)


J['chain'] = show('own clocks', run(BASE), 'exact %g / %g / %g' % exact(BASE))
FAST = [(100, 2.5), (200, 7.5), (50, 5), (10, 0.5)]
J['fast'] = show('programs work twice as fast', run(FAST), 'exact %g / %g / %g' % exact(FAST))
MAP2 = [(100, 5), (100, 15), (50, 10), (10, 1)]
J['map2'] = show('map twice as often', run(MAP2), 'exact %g / %g / %g' % exact(MAP2))
EV = [(100, 5), (0, 15), (0, 10), (10, 1)]  # map and path follower are woken by the message; laser and wheels keep their clocks
J['event'] = show('map and path follower woken by messages', run(EV), 'exact %g / %g / %g' % exact(EV))
SHORT = [(100, 5), (0, 5), (10, 1)]  # laser -> reflex program (woken, 5 ms) -> wheels -> motor
J['reflex'] = show('short road: laser, reflex, wheels', run(SHORT), 'exact %g / %g / %g' % exact(SHORT))
h = lambda q: [sum(1 for x in q if b <= x < b + 20) / N * 100 for b in range(60, 460, 20)]
J['hist'] = dict(bins=list(range(60, 460, 20)), own=h(run(BASE)), event=h(run(EV)))
print('load of one processor core: own clocks laser %.1f map %.1f follower %.1f wheels %.1f sum %.1f %%' % (*[100 * c / p for p, c in BASE], sum(100 * c / p for p, c in BASE)))
b = [5 / 100, 15 / 100, 10 / 100, 1 / 10]
print('woken by messages: map 10/s %.0f %%, follower 10/s %.0f %%, sum %.1f %%' % (100 * b[1], 100 * b[2], 100 * sum(b)))

head('C6.3 from milliseconds to centimetres: d = v t + v^2 / (2 a), t = 0.45 s (441 ms rounded up), a = 2 m/s^2')
J['stop'] = []
for v in (0.5, 1.0, 1.5, 2.0):
    d1, d2 = v * 0.45, v * v / 4
    J['stop'].append([v, d1, d2, d1 + d2])
    print(f'{v} m/s: {d1:.3f} + {d2:.3f} = {d1+d2:.3f}, rounded up {up(d1+d2):.2f} m   with a person who walks towards the robot at 1.4 m/s: + {1.4*(0.45+v/2):.3f} = {d1+d2+1.4*(0.45+v/2):.3f} m')
print('average delay 0.26 s, 1 m/s: %.2f m; short road, worst 0.18 s (171 ms rounded up): %.2f m' % (0.261 + 0.25, 0.18 + 0.25))

head('C6.3 task: drone at 8 m/s, camera 20/s (40 ms, woken: 80% busy), path program 10/s (10 ms), 100 ms to tilt, brakes at 6 m/s^2')
t = (1000 / 20 + 40 + 100 + 10 + 100) / 1000
for v, tt, n in ((8, t, 'worst case'), (8, t - 0.1, 'path program woken'), (6, t, 'slower')):
    print(f'{n}: t = {tt*1000:.0f} ms, {v*tt:.2f} + {v*v/12:.2f} = {v*tt+v*v/12:.2f} m, left of 12 m: {12-v*tt-v*v/12:.2f}')
print('speed for 12 m: %.1f m/s' % ((-t + math.sqrt(t * t + 4 * 12 / 12)) * 6))

# ------------------------------------------------------------------ C6.3: the example with 330 ms, and the reading that is used in the end
head('C6.3 the example of the guest (seed as in the animation): the news, and the readings of the laser')
import C6_part1_latency_simulation as la

seed = min((abs(la.one(random.Random(q))[0] - 330), q) for q in range(4000))[1]
T0, waited, ks = la.one(random.Random(seed))
print('   ', [(n, round(a), round(b), round(c)) for n, a, b, c in ks], 'total %.0f, waited %.0f' % (T0, waited))
look = ks[0][2]
while look + 100 + 5 <= ks[1][2]:  # the newest reading that is ready when the map program starts
    look += 100
    print('    next look of the laser at %.0f, ready at %.0f, the map program starts at %.0f' % (look, look + 5, ks[1][2]))
print('    age of the reading that is used, when the brakes begin to work: %.0f ms' % (T0 - look))

head('C6.1 the last check: is a stop at 0.5 m early enough? 0.2 m/s, short road 0.18 s (171 ms rounded up), 2 m/s^2, person 1.4 m/s')
for v in (0.2, 0.8):
    t_ = 0.18
    print(f'    {v} m/s: robot {v*t_+v*v/4:.3f} + person {1.4*(t_+v/2):.3f}, rounded up {up(v*t_+v*v/4+1.4*(t_+v/2)):.2f} m')

# ------------------------------------------------------------------ G7: one start, one delay; age of the data
head('G7 one computer, one clock: the phases are fixed at the start')


def fixed(ph, stages, r, n=2000, motor=MOTOR):
    """phases fixed, events at random moments of the 200 ms pattern"""
    o = []
    for _ in range(n):
        t0 = r.random() * 200
        t = t0
        for (p, c), f in zip(stages, ph):
            t += (f - t) % p
            t += c
        o.append(t - t0 + motor)
    return o


r = random.Random(11)
S = []
for k in range(400):
    ph = [r.random() * p for p, _ in BASE]
    q = fixed(ph, BASE, r, 1500)
    S.append((sum(q) / len(q), min(q), max(q)))
S.sort()
J['starts'] = dict(best=S[0], median=S[len(S) // 2], worst=S[-1])
print('400 starts: mean delay of the best start %.0f (%.0f to %.0f), median start %.0f, worst start %.0f (%.0f to %.0f)' % (*S[0], S[len(S) // 2][0], *S[-1]))

head('G7 chosen phases: map right after a laser result, follower right after the map, wheels right after the follower')
q = fixed([0, 5, 20, 0], BASE, random.Random(4), 100000)
print('mean %.1f ms (work 81 + laser 50 + every second scan is not used 50 = 181), %.0f to %.0f;  woken by messages: 81 + 50 + 5 = 136' % (sum(q) / len(q), min(q), max(q)))
ready, starts = [101 + 100 * k for k in range(6)], [242 + 200 * k for k in range(4)]
print('waits of the laser results in front of the map, example of C6.3:', [min(m for m in starts if m >= x) - x for x in ready])

head('G7 reaction time and age of the data, simulated for a long run with drifting clocks')


def age(stages, seed=5, T=400000):
    """each program copies the newest input that is ready at its start. Returns the age of the reading behind the current wheel command"""
    r = random.Random(seed)
    # clocks with slightly different speed, so that all phases occur
    drift = [1 + e for e in (0.0, 0.00131, -0.00173, 0.00097)]
    prev = None
    for i, (p, c) in enumerate(stages):
        out = []  # (time when ready, time stamp of the reading)
        t = r.random() * p
        k = 0
        while t < T:
            if prev is None:
                out.append((t + c, t))
            else:
                while k + 1 < len(prev) and prev[k + 1][0] <= t:
                    k += 1
                if prev[k][0] <= t:
                    out.append((t + c, prev[k][1]))
            t += p * drift[i]
        prev = out
    a = []
    for (t0, s0), (t1, _) in zip(prev, prev[1:]):
        a += [(t0 - s0, t1 - s0)]
    a = a[200:]
    c = stages[-1][1]
    return (min(x for x, _ in a), sum((x + y) / 2 for x, y in a) / len(a), max(y for _, y in a)), (min(x for x, _ in a) - c, sum(x for x, _ in a) / len(a) - c, max(x for x, _ in a) - c)


A, A_wheel = age(BASE)
J['age_wheel'] = [round(x) for x in A_wheel]
print('age that the wheel program reads when it starts: min %.0f mean %.0f max %.0f ms; possible 30 / 205 / 380' % A_wheel)
J['age'] = [round(x + MOTOR) for x in A]
print('age of the reading behind the current movement: min %.0f mean %.0f max %.0f ms (with 50 ms motor)' % tuple(x + MOTOR for x in A))
print('bound sum(T + C) + motor = %d ms' % (sum(p + c for p, c in BASE) + MOTOR))

head('G7 a program that is too slow for its messages: 10 messages per second, 120 ms of work each')
for depth in (1, 10, 10**9):
    q, busy, done, ages = [], 0.0, [], []
    for k in range(600):  # one minute
        t = k * 100.0
        while q and busy <= t:  # start the next one as soon as the program is free
            m = q.pop(0)
            busy = max(busy, m) + 120
            ages.append(busy - m)
        q.append(t)
        q = q[-depth:]
    print(f'   queue for {depth if depth < 1e6 else "all"} messages: age of the result at the end of the minute {ages[-1]/1000:.2f} s, waiting messages {len(q)}')

head('G8 a person walks towards the robot at 1.4 m/s: robot + person, in metres')
for tt, n in ((0.45, 'long road, 441 ms rounded up'), (0.18, 'short road, 171 ms rounded up')):
    for v in (0.3, 0.5, 1.0):
        rob, per = v * tt + v * v / 4, 1.4 * (tt + v / 2)
        print(f'   {n}, {v} m/s, each rounded up: {up(rob):.2f} + {up(per):.2f} = {up(rob)+up(per):.2f}   (exact sum {rob+per:.4f})')

# ------------------------------------------------------------------ C6.7
head('C6.7 wheels against gyroscope')
sys.argv = sys.argv[:1]
import C6_part1_chart_data  # prints the moment of the alarm

sd = math.sqrt(0.025**2 + 0.03**2)
z = 0.15 / sd
p1 = 2 * (1 - NormalDist().cdf(z))
print('noise of the difference %.4f rad/s, limit 0.15 = %.2f standard deviations, one reading above it: p = %.2e' % (sd, z, p1))
print('20 readings per second: one false alarm every %.0f s = %.1f min with a single reading; six in a row: p = %.1e' % (1 / (20 * p1), 1 / (20 * p1) / 60, p1**6))
J['single'] = 1 / (20 * p1) / 60
for lim in (0.08, 0.10, 0.12, 0.15, 0.20):
    p = 2 * (1 - NormalDist().cdf(lim / sd))
    print(f'   limit {lim}: {lim/sd:.2f} sd, p = {p:.2e}, one false alarm per {1/(20*p):.3g} s = {1/(20*p)/60:.3g} min')

head('G9 a small slip of 0.08 rad/s: limit with patience against CUSUM')
rng = np.random.default_rng(1)


def six(d, lim=0.15, n=6):
    """time to the first run of n readings above the limit, in seconds"""
    c = 0
    for i, x in enumerate(np.abs(d)):
        c = c + 1 if x > lim else 0
        if c == n:
            return i * 0.05  # seconds after the first bad reading
    return None


def cusum(d, k=0.04, H=0.35):
    a = b = 0.0
    for i, x in enumerate(d):
        a, b = max(0, a + x - k), max(0, b - x - k)
        if max(a, b) > H:
            return i * 0.05
    return None


R = {}
for name, f in (('six in a row above 0.15', six), ('CUSUM k 0.04, H 0.35', cusum)):
    R[name] = {}
    for slip in (0.08, 0.15, 0.55):
        q = [f(rng.normal(slip, sd, 1200)) for _ in range(1000)]
        ok = [x for x in q if x is not None]
        R[name][slip] = (len(ok) / 10, float(np.mean(ok)) if ok else None)
    quiet = sum(f(rng.normal(0, sd, 72000)) is not None for _ in range(300))
    R[name]['false alarms in 300 hours'] = quiet
    print(name, R[name])
J['cusum'] = {k: {str(a): b for a, b in v.items()} for k, v in R.items()}
d = np.random.default_rng(8).normal(0, sd, 200)
d[100:] += 0.08
g = [0.0]
for x in d:
    g.append(max(0, g[-1] + x - 0.04))
J['cusum_run'] = dict(r=[round(float(x), 3) for x in d], g=[round(float(x), 3) for x in g[1:]], alarm=next(i * 0.05 for i, x in enumerate(g[1:]) if x > 0.35))
print('one run: slip starts at 5.0 s, sum passes 0.35 at %.2f s, largest single reading %.2f' % (J['cusum_run']['alarm'], max(abs(d))))

head('C6.7 silence: how long to wait before a sensor counts as dead')
for f_, loss in ((10, 0.01), (10, 0.05)):
    for k in (1, 2, 3, 5):
        rate = f_ * (1 - loss) * loss**k  # a run of k lost messages starts with a message that arrived
        print(f'{f_} messages/s, {loss:.0%} lost, limit {k} missing: reaction {k/f_*1000:.0f} ms, one false alarm per {1/rate:.3g} s = {1/rate/3600:.3g} h = {1/rate/3600/24/365:.3g} years')

head('C6.7 chain of steps')
for n in (5, 20):
    print(n, 'steps with 99%%: %.3f;  each step may be tried twice: %.4f' % (0.99**n, (1 - 0.01**2) ** n))
print('needed for 95%% with 20 steps: %.4f per step' % 0.95 ** (1 / 20))

head('C6.7 two robots, 1,000 orders of five steps')


def robot(p, notice, tries, q, sec):
    """p: a step works at the first try. notice: a failure is noticed (every one, also that of a later try).
    tries: further tries, each works with q and takes sec seconds.
    Returns probabilities per order: first try, right after recovery, person called, unnoticed; and robot seconds for recovery per order"""
    bad = 1 - p
    ok = p
    f = bad  # a failure has happened
    rec = un = 0.0
    tried = 0.0
    for _ in range(tries):
        un += f * (1 - notice)
        f *= notice
        tried += f
        rec += f * q
        f *= 1 - q
    un += f * (1 - notice)
    call = f * notice
    # an order: five steps. A call or an unnoticed failure ends the order (the person finishes it, or it is wrong)
    n = 5
    a = ok + rec
    P1 = ok**n
    Prec = a**n - ok**n
    reach = sum(a**i for i in range(n))
    return dict(first=P1, recovered=Prec, person=call * reach, wrong=un * reach, robot_s=tried * sec * reach, step=a, step_wrong=un, step_call=call)


ROB = {'A': (0.99, 0.95, 0, 0.0, 0), 'B': (0.97, 0.95, 2, 0.8, 40)}
J['two'] = {}
for k, a in ROB.items():
    m = robot(*a)
    rr = random.Random(41)
    cnt = dict(first=0, recovered=0, person=0, wrong=0)
    sec = 0
    M = 200000
    for _ in range(M):
        clean = True
        end = None
        for _s in range(5):
            if rr.random() < a[0]:
                continue
            clean = False
            if rr.random() > a[1]:
                end = 'wrong'
                break
            for _t in range(a[2]):
                sec += a[4]
                if rr.random() < a[3]:
                    break
                if rr.random() > a[1]:
                    end = 'wrong'
                    break
            else:
                end = 'person'
            if end:
                break
        cnt[end or ('first' if clean else 'recovered')] += 1
    print(k, {q: round(1000 * v, 1) for q, v in m.items() if q in cnt}, 'robot time for recovery %.2f h per 1,000' % (m['robot_s'] * 1000 / 3600), '| simulated', {q: round(1000 * v / M, 1) for q, v in cnt.items()}, round(sec / M * 1000 / 3600, 2))
    print('   first try %.1f%%, right without a person %.1f%%, person %.0f min per 1,000 at 3 min each, wrong and unnoticed %.1f' % (100 * m['first'], 100 * (m['first'] + m['recovered']), 3000 * m['person'], 1000 * m['wrong']))
    J['two'][k] = m
for notice in (0.99,):
    m = robot(0.97, notice, 2, 0.8, 40)
    print('B with 99%% of the failures noticed: wrong %.1f, person %.1f' % (1000 * m['wrong'], 1000 * m['person']))
m = J['two']['B']
print('B, one step: 0.97 + 0.03 x 0.95 x (0.8 + 0.2 x 0.95 x 0.8) = %.5f, wrong %.5f, person %.5f; five steps %.4f' % (m['step'], m['step_wrong'], m['step_call'], m['step'] ** 5))

head('C6.7 and G10: one person for many robots')
# Closed model: every robot works for a random time (exponential, mean 120 min), calls, waits for its turn, is helped for 3 min, works again.
def fleet(n, think=120.0, serve=3.0, calls=400000, seed=1, warm=20000):
    """the first calls (warm) are not counted, because all robots start at the same moment"""
    r = random.Random(seed)
    ev = [r.expovariate(1 / think) for _ in range(n)]
    heapq.heapify(ev)
    free = 0.0
    wait = []
    begin = 0.0
    for k in range(warm + calls):
        if k == warm:
            begin = free
        t = heapq.heappop(ev)
        s0 = max(t, free)
        free = s0 + serve
        if k >= warm:
            wait.append(s0 - t)
        heapq.heappush(ev, free + r.expovariate(1 / think))
    wait.sort()
    return sum(wait) / calls, calls * serve / (free - begin), calls / (free - begin) * 60, wait[int(0.95 * calls)]


for n in (20, 40, 45, 50, 60):
    w, busy, per_h, w95 = fleet(n)
    print(f'{n} robots: {per_h:.1f} calls per hour, busy {busy:.1%}, mean wait {w:.1f} min, 95% below {w95:.0f} min; lower limit N S - Z - S = {max(0, 3*n-123)} min')
J['fleet'] = {'n': list(range(1, 61)), 'w': [round(fleet(n)[0], 2) for n in range(1, 61)]}
print('largest fleet with a mean wait of at most 3 minutes:', max(n for n, w in zip(J['fleet']['n'], J['fleet']['w']) if w <= 3))
rho = 0.95
print(f'open queue M/D/1 at 95%: {rho*3/(2*(1-rho)):.1f} min')

head('G10 dependent failures: the second try fails more often than the first')
for q in (0.99, 0.8, 0.5, 0.0):
    s = 1 - 0.01 * (1 - q)
    print(f'second try works with {q:.0%}: step {s:.4f}, 20 steps {s**20:.3f}')
print('test of a step: 100 of 100 worked, 95%% lower bound %.3f; for 0.9975 without a failure: %.0f tries' % (0.05 ** (1 / 100), math.log(0.05) / math.log(0.9975)))

json.dump(J, open(ROOT + '/C6/C6_part1_numbers.json', 'w'), indent=1)
