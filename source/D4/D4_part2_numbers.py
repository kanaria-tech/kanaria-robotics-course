"""Every number of D4, part 2 that is a calculation or a simulation. Result: D4/D4_part2_numbers.json

    .venv/bin/python D4/D4_part2_numbers.py

The measurements have their own programs: D4_part2_pipeline_on_laptop.py, D4_part2_way_to_the_cloud.py, D4_part2_watching.py,
D4_part2_sign_network.py, D4_part2_webots_variants.py."""

import json, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start
import numpy as np

J = {}


def show(k, v):
    J[k] = v
    print(k, v)


# ---- D4.3 distance: great circle, light in glass (200,000 km per second)
def km(a, b):
    (p, l), (q, m) = [[math.radians(x) for x in z] for z in (a, b)]
    return 6371 * 2 * math.asin(math.sqrt(math.sin((q - p) / 2) ** 2 + math.cos(p) * math.cos(q) * math.sin((m - l) / 2) ** 2))


ADANA, FRA, IAD = (37.0, 35.32), (50.11, 8.68), (39.04, -77.49)
show('km', {n: round(km(ADANA, p)) for n, p in (('Frankfurt', FRA), ('Virginia', IAD))})
show('light there and back, ms', {n: round(2 * km(ADANA, p) / 200, 1) for n, p in (('Frankfurt', FRA), ('Virginia', IAD), ('100 km', None)) if p})
show('light 2,600 km, ms', 2 * 2600 / 200000 * 1e3)
# two jobs (example: 20 Mbit/s, trip 40 ms)
show('send 44 kB at 20 Mbit/s, ms', 44000 * 8 / 20e6 * 1e3)
show('detector far away, ms', 44000 * 8 / 20e6 * 1e3 + 40 + 1)
show('answer of 100 tokens: far / on board, s', [100 / 100 + 0.04, 100 / 20])
# how much data (one camera 1,920 x 1,080, 30 pictures per second)
raw = 1920 * 1080 * 3 * 30
show('bytes per second: raw, video 5 Mbit/s, list (10 things x 24 bytes x 10 per s)', [raw, 5e6 / 8, 10 * 24 * 10])
show('evening of 8 hours: raw TB, video GB, list MB', [raw * 28800 / 1e12, 5e6 / 8 * 28800 / 1e9, 2400 * 28800 / 1e6])

# ---- D4.5
AM = lambda p, k: 1 / (1 - p + p / k)
show('Amdahl, network 60 of 100 ms, 10 times faster', AM(0.6, 10))
show('queue: camera 30, network 25 per second, after 60 s: waiting, seconds old', [60 * 30 - 60 * 25, 60 - 60 * 25 / 30])
show('one after the other / at the same time (10, 25, 10 ms), answers per second', [1000 / 45, 1000 / 25])
show('16 pictures together at 30 per second: the first one waits, ms', 15 / 30 * 1e3)
show('a slow call (1 in 100) in at least one of n stages', {n: round(1 - 0.99**n, 3) for n in (1, 3, 5, 10)})


def wait(load, kind, n=400000, seed=1):
    """average waiting time in units of one calculation, pictures come at random moments"""
    r = np.random.default_rng(seed)
    a = np.cumsum(r.exponential(1 / load, n))
    s = np.ones(n) if kind == 'fixed' else r.exponential(1, n)
    w = np.zeros(n)
    free = 0.0
    for i in range(n):
        w[i] = max(0.0, free - a[i])
        free = max(free, a[i]) + s[i]
    return float(w.mean()), float(np.percentile(w, 99))


show('waiting: load, formula fixed, simulated, 99%', {str(q): [round(q / 2 / (1 - q), 2), *[round(x, 2) for x in wait(q, 'fixed')]] for q in (0.5, 0.7, 0.8, 0.9, 0.95)})

# ---- D4.6
show('failures per day: 1 per 1,000 hours, 10 hours a day: one robot, 1,000 robots', [10 / 1000, 1000 * 10 / 1000])
show('pictures per day: one robot, fleet (30 per s, 10 h)', [30 * 36000, 30 * 36000 * 1000])


def release(waves, p, r):
    bad = r.random(1000) < p
    o = 0
    for w in waves:
        if bad[o : o + w].any():
            return int(bad[o : o + w].sum()), o + w
        o += w
    return 0, 1000


def exact(waves, p):
    e, q = 0.0, 1.0
    for w in waves:
        e += q * w * p                       # the wave is only started if all robots before it were well
        q *= (1 - p) ** w
    return e


for p in (0.03, 0.01, 0.001):
    r = np.random.default_rng(1)
    Q = np.array([release([10, 100, 890], p, r)[0] for _ in range(20000)])
    show(f'fault hits {p}: stuck, all at once / waves exact / waves simulated / seen after 10, 110', [1000 * p, round(exact([10, 100, 890], p), 2), round(float(Q.mean()), 2), round(1 - (1 - p) ** 10, 3), round(1 - (1 - p) ** 110, 3)])
show('robots needed (95%)', {str(p): math.ceil(math.log(0.05) / math.log(1 - p)) for p in (0.1, 0.03, 0.02, 0.01, 0.001)})
show('home per day, GB: heartbeats, reports, events, video 10 Mbit/s', [200 * 600 * 1000 / 1e9, 1000 * 100 * 1000 / 1e9, 10 * 75e6 / 1e9, 10e6 / 8 * 36000 * 1000 / 1e9])
show('false alarms per evening: 1,000 robots, 1 in 100, one signal / four signals', [1000 * 0.01, round(1000 * (1 - 0.99**4), 1)])
show('two evenings in a row, one signal', 1000 * 0.01**2)

# ---- D4.7
W = 576 * 128 + 128 * 128 + 128 * 3
pj = 1300 / 64                                # Horowitz 2014, 45 nm, main memory, per bit
show('connections of the sign reader', W)
show('fetch all weights once from main memory, microjoules (45 nm)', {b: round(W * b * pj / 1e6, 2) for b in (32, 8, 1)})
show('calculate, microjoules (45 nm): 32-bit decimals, 8-bit whole', [round(W * 4.6 / 1e6, 3), round(W * 0.23 / 1e6, 4)])
show('XOR example 8 - 2 x 3', 8 - 2 * bin(0b10011011 ^ 0b11001010).count('1'))
show('quiz XOR', 8 - 2 * bin(0b10110010 ^ 0b10010110).count('1'))
show('ternary bits', math.log2(3))
show('2 billion ternary weights, GB (2 bits stored / 1.58)', [2e9 * 2 / 8 / 1e9, 2e9 * 1.585 / 8 / 1e9])

# ---- D4.G13 which data are smallest? YOLOX-tiny, values between the parts of the network
import onnx

g = onnx.shape_inference.infer_shapes(onnx.load(ROOT + '/C3/net/yolox_tiny.onnx')).graph
shp = {v.name: [d.dim_value for d in v.type.tensor_type.shape.dim] for v in list(g.value_info) + list(g.input) + list(g.output)}
init = {i.name: i for i in g.initializer}
mac, out = 0, []
size = {}
for i, x in enumerate(g.node):
    if x.op_type == 'Conv':
        mac += int(np.prod(shp[x.output[0]][2:])) * int(np.prod(init[x.input[1]].dims))
    s = shp.get(x.output[0], [])
    if len(s) == 4:
        size.setdefault((s[1], s[2]), []).append((i, x.op_type, mac))
    out.append(mac)
last = {k: v[-1] for k, v in size.items()}
show('YOLOX-tiny: channels, side, values, share of the work done when this size appears last', [[c, a, c * a * a, round(m / mac, 2)] for (c, a), (i, o, m) in last.items()][:14])
show('YOLOX-tiny: result before cleaning, values', int(np.prod(shp[g.output[0].name])))
# the narrowest cut: all values that later steps still need, after each step
use = {}
for i, x in enumerate(g.node):
    for y in x.input:
        use[y] = i
alive, cut = {'images'}, []
for i, x in enumerate(g.node):
    alive |= set(x.output)
    alive = {y for y in alive if use.get(y, -1) > i or y == g.output[0].name}
    if all(y in shp for y in alive):
        cut.append((sum(int(np.prod(shp[y])) for y in alive), i, round(out[i] / mac, 2)))
show('YOLOX-tiny: narrowest places [values = bytes with 8 bits, step, share of the work done]', sorted(cut)[:6])
show('narrowest until a tenth / a quarter / half of the work', [min(c for c in cut if c[2] <= q) for q in (0.1, 0.25, 0.5, 0.95)])
# ---- D4.G24 how many of the 256 elementary cellular rules can one neuron with a threshold do?
import itertools

P3 = [(1, 1, 1), (1, 1, 0), (1, 0, 1), (1, 0, 0), (0, 1, 1), (0, 1, 0), (0, 0, 1), (0, 0, 0)]
can = {sum((sum(a * b for a, b in zip(w, p)) > t + 0.5) << (7 - i) for i, p in enumerate(P3)) for w in itertools.product(range(-3, 4), repeat=3) for t in range(-10, 10)}
show('rules that one threshold neuron can do; is 30, 90, 110, 232 among them', [len(can), *[r in can for r in (30, 90, 110, 232)]])
# ---- D4.G25 time between two spikes (time constant 20 ms, threshold 1)
show('time between two spikes, ms: input 1.35 and 2.6', [round(20 * math.log(i / (i - 1)), 1) for i in (1.35, 2.6)])
# drone (Paredes-Valles 2024): energy of one answer. network only (microjoules), and with the whole board (watts / answers per second)
show('spiking chip against small GPU, times: network only, whole board', [round(86188 / 27.2), round((2.238 / 14) / (0.946 / 274))])
# D4.G17 another plan of waves for a fault of 1 in 100
E_ = lambda p, W: sum((1 - p) ** sum(W[:i]) * w * p for i, w in enumerate(W))
show('robots hit on average, p = 0.01: waves 10, 100, 890 / 10, 50, 250, 690', [round(E_(0.01, w), 2) for w in ((10, 100, 890), (10, 50, 250, 690))])
json.dump(J, open(ROOT + '/D4/D4_part2_numbers.json', 'w'), indent=1)
