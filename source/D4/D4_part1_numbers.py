"""Every number of D4, part 1 that can be calculated, once more.      .venv/bin/python D4/D4_part1_numbers.py [measure]

Prints the values and writes D4/D4_part1_numbers.json (the pictures and the deck read some of them).
'measure' also repeats two short time measurements on this computer (matrix with zeros, sleep against appointments)."""

import json, math, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np

OUT = ROOT + '/D4/D4_part1_numbers.json'
J = json.load(open(OUT)) if os.path.exists(OUT) else {}
rd = lambda f: json.load(open(f'{ROOT}/D4/{f}'))
say = lambda *a: print(*a)


# ---- opening
say('two seconds: motor', 2 * 20000, 'balance 100/s', 2 * 100, 'pictures', 2 * 30, 'computers', 29 + 1 + 1 + 4 + 1 + 1)
say('wires for 29 joints: three motor wires and four for the angle each', 29 * 7)

# ---- D4.1 a grid of 8 x 8 units
n = 8
say('systolic grid', n**3, 'products;', n**3 // 8, 'steps with 8 per step;', 3 * n - 2, 'steps on the grid; ratio', n**3 / 8 / (3 * n - 2), 'share of the grid that works', n**3 / (3 * n - 2) / n**2)

# ---- energy in picojoules: Horowitz (2014) for 45 nm, Jouppi et al. (2021, table 2) for both columns. Memory: per 64 bits
E = {'45 nm': dict(add8=0.03, mul8=0.2, add32f=0.9, mul32f=3.7, dram=1300), '7 nm': dict(add8=0.007, mul8=0.07, add32f=0.38, mul32f=1.31, dram=1300)}
for k, e in E.items():
    m8, m32 = e['add8'] + e['mul8'], e['add32f'] + e['mul32f']
    say(k, f"multiply and add: 8 bits {m8:.3f} pJ, 32 bits {m32:.2f} pJ, ratio {m32/m8:.0f}; fetch 8 bits {e['dram']/8:.1f} pJ = {e['dram']/8/m8:.0f} x; fetch 32 bits {e['dram']/2:.0f} pJ = {e['dram']/2/m32:.0f} x")
J['energy'] = {k: dict(calc8=e['add8'] + e['mul8'], calc32=e['add32f'] + e['mul32f'], fetch8=e['dram'] / 8, fetch32=e['dram'] / 2) for k, e in E.items()}
for w, hz in ((5e6, 30), (7e9, 20)):
    say(f'reading {w:.0e} weights {hz} times per second: 32 bits {w*4/8*1.3e-9*hz:.3g} W, 8 bits {w*1/8*1.3e-9*hz:.3g} W, 4 bits {w*.5/8*1.3e-9*hz:.3g} W')

# ---- TOPS of the STM32N6: 288 multiply-and-add units, 1 GHz (data sheet)
say('STM32N6', 288e9 / 1e9, 'G multiply-and-add =', 2 * 288, 'G operations per second')
L = rd('D4_part1_detector_on_laptop.json')
mac = L['memory nano']['multiplications']
say('YOLOX-nano: multiplications', mac, 'operations', 2 * mac, 'at 600 G/s', 2 * mac / 600e9 * 1e3, 'ms; maker measured 21.3 ms for a similar network: share', 2 * mac / 600e9 * 1e3 / 21.3)
say('each weight used', mac / L['memory nano']['weights'], 'times')
say('memory nano', L['memory nano']['weights'] / 1e6, '+', L['memory nano']['peak_values'] / 1e6, '=', (L['memory nano']['weights'] + L['memory nano']['peak_values']) / 1e6, 'MB; RP2040', (L['memory nano']['weights'] + L['memory nano']['peak_values']) / 264e3, 'times too large')

# ---- tokens
for nm, bw in (('Orin Nano', 102), ('AGX Orin', 204.8), ('Thor T5000', 273)):
    say(nm, 'tokens per second at most', {f'{w/1e9:.0f} G weights, {b} bits': round(bw / (w * b / 8 / 1e9), 1) for w in (7e9, 3e9) for b in (4, 8, 16)})
say('40 tokens at 20 per second:', 40 / 20, 's')

# ---- D4.2 sizes
for nm, w in (('nano', 904467), ('s', 8956707), ('language model', 7e9)):
    say('size', nm, {b: f'{w*b/8/1e6:.4g} MB' for b in (32, 16, 8, 4, 1)})

# ---- five weights by hand
w = np.array([0.62, -1.27, 0.05, 0.31, -0.88])
for b in (8, 4, 3):
    Lm = 2 ** (b - 1) - 1
    s = abs(w).max() / Lm
    q = np.round(w / s)
    say(b, 'bits: scale', round(s, 4), 'marks', q.astype(int).tolist(), 'back', (q * s).round(3).tolist(), 'before rounding', (w / s).round(2).tolist())
x = np.array([1, 0.5, -0.2, 0.8, 0.1])
qw, qx = np.round(w / 0.01).astype(int), np.round(x * 127).astype(int)
say('sum', qw.tolist(), qx.tolist(), (qw * qx).tolist(), int((qw * qx).sum()), 'x', 0.01 / 127, '=', (qw * qx).sum() * 0.01 / 127, 'exact', (w * x).sum(), 'error %', 100 * abs((qw * qx).sum() * 0.01 / 127 - (w * x).sum()) / (w * x).sum())
w2 = w.copy()
w2[1] = -12.7
say('one large weight 12.7: back', (np.round(w2 / 0.1) * 0.1).round(2).tolist())
say('largest product', 127**2, 'terms that fit into 32 bits', 2**31 // 127**2, 'into 16 bits', 2**15 // 127**2)

# ---- rounding error in a real layer, against the theory (uniform error of one step: step / sqrt(12))
a = np.load(ROOT + '/D4/intermediate/tiny_w.npy')
r = np.sqrt((a**2).mean())
J['bits'] = {}
for b in (8, 7, 6, 5, 4, 3, 2):
    Lm = 2 ** (b - 1) - 1

    def err(big):
        s = big / Lm
        return np.sqrt(((np.clip(np.round(a / s), -Lm, Lm) * s - a) ** 2).mean()) / r

    C = np.linspace(0.02, 1, 197) * abs(a).max()
    e = np.array([err(c) for c in C])
    J['bits'][b] = dict(max=float(err(abs(a).max())), theory=float(abs(a).max() / Lm / 12**0.5 / r), best=float(e.min()), at=float(C[e.argmin()] / abs(a).max()))
    say(f"{b} bits: error {100*J['bits'][b]['max']:.1f}%, theory step/sqrt(12) {100*J['bits'][b]['theory']:.1f}%, SNR {-20*math.log10(J['bits'][b]['max']):.1f} dB, best ruler {100*J['bits'][b]['best']:.1f}% at {100*J['bits'][b]['at']:.0f}% of the largest")
say('layer: weights', a.size, 'largest', abs(a).max(), 'rms', r, 'peak/rms', abs(a).max() / r)

# ---- error in a sum: do independent errors cancel?
rg = np.random.default_rng(0)
o = []
for N in (1, 10, 100, 1000):
    W = rg.choice(a, (4000, N))
    X = rg.random((4000, N))
    s = abs(a).max() / 7
    d = ((np.round(W / s) * s - W) * X).sum(1)
    same = np.abs((np.round(W / s) * s - W) * X).sum(1)  # all errors in one direction: the sum of their sizes
    o.append((N, float(np.sqrt((d**2).mean())), float(np.sqrt((same**2).mean()))))
say('4 bits, typical error of a sum of N products, and what it would be if all errors had one direction', [(n_, round(p, 3), round(q, 2), round(q / p, 1)) for n_, p, q in o])

# ---- calibration, 4 bits, values of one layer
v = np.load(ROOT + '/D4/intermediate/tiny_a.npy').astype(np.float64)
lo, hi = v.min(), v.max()
J['range'] = {}
for b in (8, 4):
    Lm = 2**b - 1

    def err(cl):
        st = (cl - lo) / Lm
        z = round(-lo / st)  # whole number, so that 0 is exactly a mark
        q = (np.clip(np.round(v / st) + z, 0, Lm) - z) * st
        return ((v - q) ** 2).mean() / (v**2).mean()

    C = np.linspace(0.03, 1, 60) * hi
    e = np.array([err(c) for c in C])
    k = int(e.argmin())
    st = (C[k] - lo) / Lm
    last = (Lm - round(-lo / st)) * st  # the step and z are rounded, so the last mark is not exactly at C[k]
    J['range'][b] = dict(full=float(e[-1]), best=float(e[k]), at=float(C[k] / hi), last_mark=float(last), above_last_mark=int((v > last).sum()), values=int(v.size))
    say('   step', st, 'zero point', round(-lo / st), 'last mark', last, '=', last / hi, 'values above it', int((v > last).sum()), ': one in', v.size / (v > last).sum(), '; zero point of the full length', round(-lo / ((hi - lo) / Lm)))
    say(f'calibration {b} bits: full length {100*e[-1]:.3g}%, best {100*e[k]:.3g}% at {C[k]:.1f} = {100*C[k]/hi:.0f}% of {hi:.1f}; values', v.size, 'median', np.median(v), 'below 0', (v < 0).mean())

# ---- one ruler for all filters
f = L['nano']['filters']
say('filters of YOLOX-nano', f, 'lost', L['nano']['lost_filters'], 'of', L['nano']['all_filters'], 'step', 11.3708 / 127, 'half a step', 11.3708 / 254)

# ---- distillation: difference pair by pair is in D4_shared_small_network_experiments.py (10 repetitions); teacher against pupil
say('teacher / pupil', 85002 / 910, 'three teachers', 3 * 85002)

# ---- D4.4 timer: the raw data of the server
for nm in ('normal', 'fifo'):
    t = np.load(f'{ROOT}/D4/intermediate/jit_{nm}.npy')
    say(nm, 'median', np.median(t), '99%', np.percentile(t, 99), '99.9%', np.percentile(t, 99.9), 'max', t.max(), 'later than 1 ms', int((t > 1000).sum()), 'of', t.size, 'mean', t.mean())
    late = np.r_[0, np.cumsum(t > 1000)]
    say(nm, 'first late rounds', np.flatnonzero(t > 1000)[:8], 'share of all windows of 2 s without a late round', float((late[2000:] == late[:-2000]).mean()))
say('7 of 60,000: one in', 60000 / 7, 'rounds, every', 60 / 7, 's; chance to see none in 2 s', (1 - 7 / 60000) ** 2000, 'in 10 s', (1 - 7 / 60000) ** 10000)

# ---- three jobs on one processor
TASK = [('motor', 1, 5), ('balance', 2, 10), ('camera', 14, 40)]


def response(T):
    R = []
    for i, (nm, c, p) in enumerate(T):
        r, way = c, [c]
        while True:
            q = c + sum(math.ceil(r / T[k][2] - 1e-9) * T[k][1] for k in range(i))
            if q == r or q > 10 * p:
                break
            r = q
            way.append(r)
        R.append((nm, r, way, r <= p))
    return R


bound = lambda n: n * (2 ** (1 / n) - 1)
say('bounds', {n_: round(bound(n_), 4) for n_ in (1, 2, 3, 4, 5, 10)}, 'ln 2', math.log(2))
for cam in (14, 18, 24, 25):
    T = TASK[:2] + [('camera', cam, 40)]
    say('camera', cam, 'load', sum(c / p for _, c, p in T), response(T))
T = [('a', 1, 4), ('b', 3, 10), ('c', 10, 50)]
say('question: load', 1 / 4 + 3 / 10 + 10 / 50, response(T))
# two tasks with load 1.0 that fail with fixed priorities, but not with the earliest deadline first
T = [('a', 2, 5), ('b', 4, 7)]
say('2/5 + 4/7 =', 2 / 5 + 4 / 7, 'fixed priorities', response(T))


def edf(T, H):
    jobs, late, t = [], 0, 0
    while t < H:
        for i, (nm, c, p) in enumerate(T):
            if t % p == 0:
                jobs.append([t + p, i, c])
        jobs.sort()
        if jobs:
            jobs[0][2] -= 1
            if jobs[0][2] == 0:
                late += t + 1 > jobs[0][0]
                jobs.pop(0)
        t += 1
    return late


say('earliest deadline first: late jobs in 35 ms', edf(T, 35))
# blocking: the lowest task holds a lock for B ms that the motor needs
for B in (1, 3, 4, 5):
    say('lock held for', B, 'ms: motor answers after', 1 + B, 'ms, deadline 5:', 1 + B <= 5)
# motor needs a lock that the camera holds for 2 ms; balance pushes in between: 2 (rest of camera) + 2 (balance)
say('without inheritance the motor waits 2 ms for the lock and 2 ms for each round of the balance job in between')

# ---- sleep after the work
say('sleep(0.002) after 0.5 ms of work:', 1 / 0.0025, 'rounds per second; integral', 2 / 2.5 - 1, 'derivative', 2.5 / 2 - 1)

# ---- rule of three: n runs without a fall, true rate below 3/n (95%)
say('rule of three: 60,000 rounds without a late one ->', 3 / 60000, 'per round; for one in a million you need', 3e6, 'rounds =', 3e6 / 1000 / 60, 'min at 1000 per second')

# ---- exercise
V = rd('D4_part1_webots_variants.json')
J['luck'] = {}
for s in ('120 every 1.0', '150 every 2.0', '120 every 2.0', '80 every 1.0'):
    q = [V[k] for k in V if k.startswith(f'luck {s} ')]
    fell = sorted(z['fell'] for z in q if z['fell'])
    J['luck'][s] = dict(runs=len(q), fell=len(fell), times=fell, average=float(np.mean([z['average'] for z in q])))
    say('random pauses', s, J['luck'][s])
say('336 weights with 4 bits', 336 * 4 / 8, 'bytes; one pause of 120 ms per second: average', '3.9 ms in the run that fell')

# ---- checks that came from the audit of 27 December 2026
# 78% is rounded up: these three jobs use 77.98%, more than 3 (2^(1/3) - 1) = 77.976%, and the third one is late
T = [('a', 2600, 10000), ('b', 3275, 12600), ('c', 4126, 15875)]
say('just above the bound: load', sum(c / p for _, c, p in T), 'bound', bound(3), response(T))


# the same three jobs step by step (0.01 ms): the camera holds a lock for 3 ms, and the wheels need it just after the camera took it
def lock_wait(inherit):
    middle, camera, t = 2.0, 3.0, 0.0  # work of the balance job, locked part of the camera
    while camera > 1e-9:
        if middle > 1e-9 and not inherit:
            middle -= 0.01
        else:
            camera -= 0.01
        t += 0.01
    return t


say('lock of 3 ms: the wheels wait', round(lock_wait(False), 2), 'ms without inheritance and', round(lock_wait(True), 2), 'with; plus 1 ms of work, deadline 5 ms')
# weights of the exercise, one scale for each of the three layers
sys.path.insert(0, ROOT + '/webots_exercises/D4_1_small_brain/controllers/small_brain')
from brain import WEIGHTS

J['exercise_bits'] = {}
for b in (8, 6, 5, 4, 3, 2):
    Lm = 2 ** (b - 1) - 1
    A_ = [np.array([w for row in layer for w in row]) for layer in WEIGHTS]
    Q_ = [np.clip(np.round(a_ / (abs(a_).max() / Lm)), -Lm, Lm) * abs(a_).max() / Lm for a_ in A_]
    A_, Q_ = np.concatenate(A_), np.concatenate(Q_)
    J['exercise_bits'][b] = dict(error=float(np.sqrt(((Q_ - A_) ** 2).mean() / (A_**2).mean())), zero=int((Q_ == 0).sum()), of=int(A_.size))
say('exercise: typical error of the weights and weights that become zero', J['exercise_bits'])
# how fast the robot of the exercise tips: mass 3 kg, centre of mass 0.24 m above the axle, inertia 0.0432 kg m2 (world file)
le = (0.0432 + 3 * 0.24**2) / (3 * 0.24)
tau = math.sqrt(le / 9.81)
say('pendulum: effective length', le, 'time constant', tau, 'growth in this time: lean that already moves', math.e, 'lean from rest', math.cosh(1))
# Webots moves in steps of 2 ms: an answer is used at the next step
say('calculation -> used after, decisions per second', {c: (2 * math.ceil(c / 2), round(1000 / max(10, 2 * math.ceil(c / 2)), 1)) for c in (2, 8, 10, 15, 20, 22, 25, 30)})

# ---- checks that came from the second audit of 27 December 2026
q = rd('D4_part1_detector_on_laptop.json')['memory nano']
say('YOLOX-nano: products per weight of a convolution', q['multiplications'] / q['weights_of_convolutions'], '; memory in MB as in the file', (q['weights'] + q['peak_values']) / 1e6, 'with joined steps', (q['weights'] + q['peak_values_fused']) / 1e6, '; RP2040', (q['weights'] + q['peak_values']) / 0.264e6, (q['weights'] + q['peak_values_fused']) / 0.264e6)
say('Raspberry Pi 5, worst delay: from 8.626 to 0.224 ms', 8.626 / 0.224, 'times; only the priority on the new kernel', 9.015 / 0.224, '; only the priority on the old kernel', 8.626 / 1.848)
say('a lean that starts from rest grows in each time constant', [round(math.cosh(k + 1) / math.cosh(k), 2) for k in range(5)])
# T^2 of the distillation: gradient of T^2 KL for two outputs, teacher 6 and 0, pupil 0 and 0, with and without the factor
say('gradient with and without T^2', {T_: (round(T_ * (1 / (1 + math.exp(-6 / T_)) - 0.5), 3), round((1 / (1 + math.exp(-6 / T_)) - 0.5) / T_, 4)) for T_ in (1, 3, 10, 1000)})
# half of the weights removed: a matrix in which whole rows keep more than two of four
A_ = np.array([[10.0] * 4, [10.0] * 4, [1.0] * 4, [1.0] * 4])
say('rows can win: rows keep', 2 * 400 / (A_**2).sum(), 'two of four', (np.sort(A_**2, 1)[:, 2:]).sum() / (A_**2).sum())


# the loop of the lecture (period in ms): it wakes later than planned; k rounds are lost, the next one comes on the grid
def lost_rounds(period, late):
    k = int((late + period / 2) // period)
    return k, (k + 1) * period - late


say('loop with appointments: (lost rounds, ms until the next round)', {(p_, l_): lost_rounds(p_, l_) for p_, l_ in ((2, 3.5), (10, 50), (10, 74), (10, 80), (10, 120))})
# the computer of the exercise: how long does the old command stay after a pause, and when do pauses begin
import types

sys.modules['controller'] = types.SimpleNamespace(Supervisor=object)  # tools.py asks for Webots; its class Computer does not need it
from tools import Computer


def commands(loop, calc, pause, every, seed=1, T_=20.0):
    c, new, start, old = Computer(loop, calc, pause, every, seed), [], [], None
    for k in range(1, int(T_ / 0.002)):
        t = k * 0.002
        if c.is_free(t):
            n_ = c.next_pause
            c.start(t, k)
            start += [round(t, 3)] if c.next_pause != n_ else []
        if c.last_answer(t) != old:
            old = c.last_answer(t)
            new.append(t)
    return round(1000 * max(np.diff(new))), start[:3]


say('exercise: longest life of one command in ms, first pauses in s', {q: commands(*q) for q in ((10, 2, 50, 1.0), (10, 2, 80, 1.0), (10, 2, 120, 1.0), (20, 2, 120, 1.0), (10, 2, 120, 2.0))})
# the falling robot of the slide "The faster computer falls": the same run without single pauses
import D4_part1_balancing_robot as bal

B_ = rd('D4_part1_balancing_robot.json')
net = bal.Net([np.array(w) for w in B_['W']], [np.array(b) for b in B_['b']])
bal.ref = lambda t: 0.0
ALL = [0.6, 1.95, 2.7, 3.4, 4.19, 5.3, 6.1, 6.63, 7.6, 8.4, 9.9]


def falls(pauses):
    bal.pauses = lambda *a, **k: list(pauses) + [99]
    r = bal.sim(net, T=9.2, period=0.01, comp=0.002, spike=0.12, push=[(1.6, 1.7), (4.2, -1.7), (6.6, 1.7)])
    return dict(fell=r['fell'], largest=round(float(r['max']), 1))


J['one_pause'] = dict(all=falls(ALL), without_the_fifth=falls(ALL[:4] + ALL[5:]), only_the_fifth=falls(ALL[4:5]))
say('the fifth pause', J['one_pause'])

if 'measure' in sys.argv:
    import scipy.sparse as sp

    A = rg.normal(size=(1024, 1024)).astype(np.float32)
    y = rg.normal(size=1024).astype(np.float32)
    Z = A * (rg.random(A.shape) > 0.9)
    S = sp.csr_matrix(Z)
    H = A[:102]
    t = {k: [] for k in ('full', '90% zeros', 'only the numbers that are left', '90% of the rows removed')}
    for rep in range(400):
        for k, g in zip(t, (lambda: A @ y, lambda: Z @ y, lambda: S @ y, lambda: H @ y)):
            t0 = time.perf_counter()
            g()
            t[k].append((time.perf_counter() - t0) * 1e6)
    J['zeros'] = {k: dict(median=float(np.median(q)), p90=float(np.percentile(q, 90))) for k, q in t.items()}
    say('matrix 1024 x 1024 times vector, microseconds', J['zeros'])

    def work(ms):
        e = time.perf_counter() + ms / 1000
        while time.perf_counter() < e:
            pass

    o = {'sleep': [], 'appointments': []}
    for rep in range(5):
        t0 = time.monotonic()
        k = 0
        while time.monotonic() - t0 < 4:
            work(0.5)
            time.sleep(0.002)
            k += 1
        o['sleep'].append(k / (time.monotonic() - t0))
        t0 = nx = time.monotonic()
        k = 0
        while time.monotonic() - t0 < 4:
            nx += 0.002
            work(0.5)
            time.sleep(max(0, nx - time.monotonic()))
            k += 1
        o['appointments'].append(k / (time.monotonic() - t0))
    J['sleep'] = {k: [float(min(q)), float(np.median(q)), float(max(q))] for k, q in o.items()}
    say('rounds per second (lowest, median, highest of 5 runs)', J['sleep'])
json.dump(J, open(OUT, 'w'), indent=1)
