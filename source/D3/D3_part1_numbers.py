"""Every calculated number of D3, part 1, in one place. Run it after a change of the slides:

    .venv/bin/python D3/D3_part1_numbers.py            prints all numbers, writes D3_part1_calculations.json
    .venv/bin/python D3/D3_part1_numbers.py flow sym   only these blocks

Blocks: read, tokens, bins, drift, range, waves, vase, flow (trains a small network), sym (trains small networks), blind, data,
        few_steps, memory, lora, cake, quiz
What was measured somewhere else: the exercise in D3_part1_webots_measurements.json, the toy robots in D3_part1_toy_vla_seeds.json."""

import json, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
os.environ.setdefault('XLA_FLAGS', '--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1')
import numpy as np

OUT = ROOT + '/D3/D3_part1_calculations.json'
J = json.load(open(OUT)) if os.path.exists(OUT) else {}
want = sys.argv[1:]
pi = math.pi


def block(name):
    def w(f):
        if not want or name in want:
            J[name] = f()
            print(f'== {name}')
            for k, v in J[name].items():
                print('  ', k, v)
            json.dump(J, open(OUT, 'w'), indent=1)

    return w


@block('read')
def read():
    """One answer of the network, read by hand: 256 numbers per axis, 128 = stay, largest change 50 mm and 20 degrees"""
    a = [118, 178, 124, 128, 131, 139, 198]
    mm = [(v - 128) / 128 * 50 for v in a[:3]]
    deg = [(v - 128) / 128 * 20 for v in a[3:6]]
    return dict(mm=[round(v, 1) for v in mm], deg=[round(v, 1) for v in deg], grip=round(a[6] / 255, 2), answers=33, numbers=33 * 7)


@block('tokens')
def tokens():
    """Pieces of a picture, and the shares of attention in the small example"""
    # the two yellow squares of the picture have the scores 6.43 and 5.95 (D3_part1_animations_2d.py, part attn), 254 others have 0
    def share(*s):
        e = [math.exp(v) for v in s]
        return [round(100 * v / (sum(e) + 256 - len(s)), 1) for v in e]

    other = lambda *s: round(100 / (sum(math.exp(v) for v in s) + 256 - len(s)), 3)
    return dict(per_side=224 // 14, per_picture=(224 // 14) ** 2, three=3 * 256, big_picture=(448 // 14) ** 2,
                words=round(256 * 0.75), e_scores=[round(math.exp(v)) for v in (6.43, 5.95)], share_lemon=share(6.43, 5.95), other=other(6.43, 5.95),
                half_scores=share(3.215, 2.975), rest=round(100 / 256, 2),
                products_one_picture=(256 + 10) ** 2, products_three=(768 + 10) ** 2, ratio=round((778 / 266) ** 2, 1))


def chunk50():
    """50 movements (1 s at 50 Hz) of the hand from the lemon to the bowl, in mm: the same as in D3_part1_animations_2d.py"""
    t = np.linspace(0, 1, 51)
    s = t**3 * (10 + t * (6 * t - 15))
    P = np.column_stack([215 + 20 * s + 34 * np.sin(pi * s) ** 2, 85 - 200 * s, 60 + 70 * np.sin(pi * s)])
    return P, np.diff(P, axis=0)


def into_bins(v, N, L):
    return (np.clip(((v + L) / (2 * L) * N).astype(int), 0, N - 1) + 0.5) / N * 2 * L - L


@block('bins')
def bins():
    P, d = chunk50()
    r = {N: round(float(np.linalg.norm((into_bins(d, N, 8.0) - d).sum(0)[:2])), 2) for N in (4, 8, 16, 32, 64, 256)}
    v, N, L = 2.3, 16, 8.0
    k = int((v + L) / (2 * L) * N)
    return dict(beside_goal_mm=r, one_bin=2 * L / N, example=f'{v} mm -> bin {k} -> {(k + .5) / N * 2 * L - L} mm', largest_error=L / N, worst_50_one_axis=50 * L / N, worst_50_both_axes=round(50 * L / N * 2**0.5, 2))


@block('drift')
def drift():
    """Every written number is wrong by 1 mm (standard deviation). Changes are added up, places are not"""
    r = np.random.default_rng(1)
    e = r.normal(size=(4000, 250))
    c = np.cumsum(e, 1)
    return dict(change_50=round(float(c[:, 49].std()), 1), change_250=round(float(c[:, 249].std()), 1), place=round(float(e.std()), 1),
                rule=[round(math.sqrt(50), 1), round(math.sqrt(250), 1)], five_hz=round(65 / 5, 1), fifty_hz=round(65 / 50, 2))


@block('range')
def range_():
    r = np.random.default_rng(2)
    v = np.clip(np.r_[r.normal(size=20000) * 1.6, r.normal(size=60) * 4 + 90], -6, None)
    lo, hi = v.min(), v.max()
    q1, q99 = np.percentile(v, [1, 99])
    w = (hi - lo) / 256
    bin_of = lambda x: np.clip(((x - lo) / w).astype(int), 0, 255)
    good = v[:20000]
    return dict(lo=round(float(lo), 1), hi=round(float(hi), 1), q1=round(float(q1), 2), q99=round(float(q99), 2), bin_all=round(float(w), 2),
                bin_percentile=round(float((q99 - q1) / 256), 3), used=len(set(bin_of(v[(v >= q1) & (v <= q99)]))), used_by_all_normal=len(set(bin_of(good))), share_bad=round(60 / 20060 * 100, 2))


def dct(n=50):
    return np.array([[math.sqrt((1 if k == 0 else 2) / n) * math.cos(pi * (i + 0.5) * k / n) for i in range(n)] for k in range(n)])


@block('waves')
def waves():
    """Cosine transform of the 50 movements, rounded. 'shaky': the same movement with the tremble of a hand (0.15 mm per step)"""
    P, d = chunk50()
    T = dct()
    q = np.round(T @ d[:, 1])
    r = np.random.default_rng(5)
    out = dict(first=[int(x) for x in q[:8]], not_zero=int((q != 0).sum()))
    for name, D in (('smooth', d), ('shaky', d + r.normal(size=d.shape) * 0.15)):
        for step in (0.25, 0.5, 1, 2, 4, 8):
            Q = np.round(T @ D / step)
            e = np.cumsum(T.T @ (Q * step) - D, 0)
            out[f'{name}_{step}'] = [int((Q != 0).sum()), round(float(np.linalg.norm(e, axis=1).max()), 2)]
    out['fast_paper'] = {k: round(a / b, 2) for k, a, b in (('bridge', 35, 20), ('droid', 105, 29), ('busing', 140, 28), ('shirt', 700, 53))}
    out['naive_shirt_s'] = round(700 / 53 * 0.75, 1)
    out['openvla_ms_per_token'] = round(1000 / 6 / 7, 1)
    return out


def demos(n=160, M=24, seed=0):
    r = np.random.default_rng(seed)
    t = np.linspace(0, 1, M)
    o = []
    for i in range(n):
        a = (1 if i % 2 else -1) * (0.62 + 0.10 * r.normal())
        b = 0.10 * r.normal()
        o.append(a * np.sin(pi * t) + b * np.sin(2 * pi * t))
    return np.array(o)


def exact(Y):
    def v(x, t):
        w = -((x[:, None] - t * Y[None]) ** 2).sum(-1) / (2 * (1 - t) ** 2)  # t < 1 always: the last step starts at 1 - 1/S
        w = np.exp(w - w.max(1, keepdims=True))
        return (w / w.sum(1, keepdims=True) @ Y - x) / (1 - t)

    return v


def walk(v, x, S):
    for k in range(S):
        x = x + v(x, k / S) / S
    return x


def distance(f):
    """Smallest distance between each path (24 points, straight lines between them) and the middle of the vase, in pixels of the animation:
    hand and goal are 1,040 pixels apart, 205 pixels are one unit to the side, the vase is a circle with the radius 52"""
    x = np.broadcast_to(np.linspace(-520, 520, f.shape[1]), f.shape)
    P = np.stack([x, f * 205], -1)
    a, b = P[:, :-1], P[:, 1:] - P[:, :-1]
    s = np.clip(-(a * b).sum(-1) / (b * b).sum(-1), 0, 1)
    return np.linalg.norm(a + s[..., None] * b, axis=-1).min(1)


HIT = lambda f: float((distance(f) < 52).mean() * 100)
STEPS = (1, 2, 3, 5, 10, 20)


@block('vase')
def vase():
    Y = demos()
    x = np.random.default_rng(8).normal(size=(4000, 24))
    v = exact(Y)
    return dict(average_in_the_middle=round(float(Y.mean(0)[12]), 3), demonstrations_that_hit=HIT(Y), hit={S: round(HIT(walk(v, x, S)), 1) for S in STEPS},
                squared_error='for +60 and -60 cm the best single number is 0 cm')


@block('flow')
def flow():
    """A small network learns the arrows from the 160 demonstrations. Five trainings, 4,000 starts each"""
    import jax, jax.numpy as jnp

    Y = jnp.array(demos())

    def init(k):
        s = [24 + 16, 256, 256, 256, 24]
        ks = jax.random.split(k, 4)
        return [(jax.random.normal(q, (a, b)) * math.sqrt(2 / a) * (0.1 if b == 24 else 1), jnp.zeros(b)) for q, a, b in zip(ks, s, s[1:])]

    def net(p, x, t):
        f = 2.0 ** jnp.arange(8) * 0.5
        h = jnp.concatenate([x, jnp.sin(t[:, None] * f * pi), jnp.cos(t[:, None] * f * pi)], 1)
        for i, (W, b) in enumerate(p):
            h = h @ W + b
            if i < 3:
                h = jax.nn.silu(h)
        return h

    def loss(p, k):
        a, b, c = jax.random.split(k, 3)
        y = Y[jax.random.randint(a, (256,), 0, len(Y))]
        e = jax.random.normal(b, y.shape)
        t = jax.random.uniform(c, (256,))
        return ((net(p, t[:, None] * y + (1 - t[:, None]) * e, t) - (y - e)) ** 2).mean()

    @jax.jit
    def step(p, m, u, k, i):
        g = jax.grad(loss)(p, k)
        lr = 1e-3 * jnp.minimum(1, i / 200) * 0.5 * (1 + jnp.cos(pi * i / 12000))
        m = jax.tree.map(lambda a, b: 0.9 * a + 0.1 * b, m, g)
        u = jax.tree.map(lambda a, b: 0.999 * a + 0.001 * b * b, u, g)
        p = jax.tree.map(lambda a, b, c: a - lr * (b / (1 - 0.9 ** (i + 1))) / (jnp.sqrt(c / (1 - 0.999 ** (i + 1))) + 1e-8), p, m, u)
        return p, m, u

    R = {S: [] for S in STEPS}
    side = []
    for seed in range(5):
        p = init(jax.random.PRNGKey(seed))
        z = jax.tree.map(jnp.zeros_like, p)
        m, u = z, z
        for i in range(12000):
            p, m, u = step(p, m, u, jax.random.fold_in(jax.random.PRNGKey(100 + seed), i), i)
        x = np.random.default_rng(50 + seed).normal(size=(4000, 24))
        f = jax.jit(lambda x, t: net(p, x, jnp.full(len(x), t)))
        for S in STEPS:
            y = walk(lambda x, t: np.asarray(f(x, t)), x, S)
            R[S].append(HIT(y))
        side.append(float((y[:, 12] > 0).mean() * 100))
        print('   training', seed, {S: round(R[S][-1], 1) for S in STEPS}, flush=True)
    return dict(hit={S: [round(float(np.mean(v)), 1), round(min(v), 1), round(max(v), 1)] for S, v in R.items()}, one_side_percent=[round(s, 1) for s in side],
                parameters=int(sum(a * b + b for a, b in zip((40, 256, 256, 256), (256, 256, 256, 24)))))


@block('sym')
def sym():
    """Where must the hand go to push a box to a goal? 6 cm behind the box, seen from the goal.
    A network without symmetry against the same network behind a turn that puts the box on the x axis (equivariant for turns of the table).
    Error on 2,000 new scenes, 10 trainings per bar"""
    import jax, jax.numpy as jnp

    def scenes(r, n):
        a, q = r.uniform(0, 2 * pi, n), r.uniform(0.10, 0.30, n)
        o = np.c_[q * np.cos(a), q * np.sin(a)]
        b, c = r.uniform(0, 2 * pi, n), r.uniform(0.10, 0.30, n)
        g = o + np.c_[c * np.cos(b), c * np.sin(b)]
        return o, g, o - 0.06 * (g - o) / c[:, None]

    def turn(v, a):
        return np.c_[np.cos(a) * v[:, 0] - np.sin(a) * v[:, 1], np.sin(a) * v[:, 0] + np.cos(a) * v[:, 1]]

    def f(p, x):
        for i, (W, b) in enumerate(p):
            x = x @ W + b
            if i < 2:
                x = jnp.tanh(x)
        return x

    def fit(x, y, k):
        s = [4, 64, 64, 2]
        p = [(jax.random.normal(q, (a, b)) / math.sqrt(a), jnp.zeros(b)) for q, a, b in zip(jax.random.split(jax.random.PRNGKey(k), 3), s, s[1:])]
        z = jax.tree.map(jnp.zeros_like, p)

        def one(c, i):
            p, m, u = c
            g = jax.grad(lambda p: ((f(p, x) - y) ** 2).mean() + 1e-5 * sum((W**2).sum() for W, _ in p) / 100)(p)
            m = jax.tree.map(lambda a, b: 0.9 * a + 0.1 * b, m, g)
            u = jax.tree.map(lambda a, b: 0.999 * a + 0.001 * b * b, u, g)
            lr = 3e-3 * 0.5 * (1 + jnp.cos(pi * i / 6000))
            p = jax.tree.map(lambda a, b, c: a - lr * (b / (1 - 0.9 ** (i + 1))) / (jnp.sqrt(c / (1 - 0.999 ** (i + 1))) + 1e-8), p, m, u)
            return (p, m, u), 0

        return jax.jit(lambda c: jax.lax.scan(one, c, jnp.arange(6000)))((p, z, z))[0][0]

    To, Tg, Ty = scenes(np.random.default_rng(999), 2000)
    err = lambda q: float(np.linalg.norm(q - Ty, axis=1).mean() * 1000)
    K = 5.0
    R = {}
    for n in (10, 25, 50, 100, 200):
        A, B = [], []
        for s in range(10):
            o, g, y = scenes(np.random.default_rng(s), n)
            p = fit(jnp.array(np.c_[o, g] * K), jnp.array(y * K), s)
            A.append(err(np.asarray(f(p, jnp.array(np.c_[To, Tg] * K))) / K))
            a, ta = np.arctan2(o[:, 1], o[:, 0]), np.arctan2(To[:, 1], To[:, 0])
            p = fit(jnp.array(np.c_[turn(o, -a), turn(g, -a)] * K), jnp.array(turn(y, -a) * K), s)
            B.append(err(turn(np.asarray(f(p, jnp.array(np.c_[turn(To, -ta), turn(Tg, -ta)] * K))) / K, ta)))
        R[n] = [round(float(np.mean(A)), 1), round(float(np.std(A)), 1), round(float(np.mean(B)), 1), round(float(np.std(B)), 1)]
        print('  ', n, 'without / with symmetry, mean error in mm', R[n], flush=True)
    return R


@block('blind')
def blind():
    d = {f'{v} cm/s, {t} s': round(v * t, 1) for v in (5, 15, 50) for t in (0.2, 0.5, 1.0)}
    think, chunk, T = 0.35, 1.0, 5.0
    stop = sum(min(T, k * (think + chunk) + think + chunk) - min(T, k * (think + chunk) + think) for k in range(5))
    return dict(cm=d, stop_and_think=round(stop, 2), think_while_moving=T - think, pi0_ms=14 + 32 + 27, pi0_look_every_s=25 / 50)


@block('data')
def data():
    # Open X-Embodiment: counted in the project's own table (linked from its GitHub page) on 26 December 2026
    o = dict(sets=60 + 12, episodes=1403481 + 1015712, first_version=1403481, added_later=1015712)
    tok, rate = 15e12, 4
    h = tok / rate / 3600
    return dict(o, reading_hours=round(h / 1e9, 2), reading_years=round(h / 24 / 365.25 / 1000) * 1000, pi0_years=round(10000 / 8766, 2), ratio=round(h / 10000 / 1000) * 1000,
                video_years=round(402730 / 8766, 1), smolvla_hours=round(10.6e6 / 30 / 3600), oneperson_years=round(10000 / 1700, 1), fifty_robots_h=10000 / 50)


@block('few_steps')
def few_steps():
    """Exact arrows for one number with the two answers +0.62 and -0.62 (picture G4_field), followed with few steps"""
    A = np.array([0.62, -0.62])

    def end(x, steps):
        for k in range(steps):
            t = k / steps
            e = -(x[:, None] - t * A) ** 2 / (2 * (1 - t) ** 2)
            w = np.exp(e - e.max(1, keepdims=True))        # the larger weight is 1, so the sum is never 0
            x = x + ((w @ A) / w.sum(1) - x) / (1 - t) / steps
        return x

    x = np.random.default_rng(1).normal(size=20000)
    off = lambda y: np.minimum(abs(y - A[0]), abs(y - A[1]))
    assert np.isfinite(end(x, 100)).all()
    return dict(start_1_two_steps=round(float(end(np.array([1.0]), 2)[0]), 3), start_0=float(end(np.array([0.0]), 100)[0]),
                percent_more_than_001_beside_both={n: round(100 * float((off(end(x, n)) > 0.01).mean()), 2) for n in (5, 10, 20, 50, 100)})


@block('memory')
def memory():
    return {f'{b} billion': {'2 bytes': round(b * 2, 1), 'half a byte': round(b * 0.5, 2)} for b in (0.45, 3, 3.3, 7, 55)}


@block('lora')
def lora():
    d, r = 4096, 32
    return dict(full=d * d, small=2 * d * r, percent=round(200 * r / d, 2), adam_full_GB=round(7 * (2 + 2 + 8), 0), openvla_percent=1.4)


@block('cake')
def cake():
    s = math.radians(6) * 85
    return dict(candle_mm_s=round(s, 1), in_1_s=round(s, 1), in_02_s=round(s * 0.2, 1), wait_s=0.08, moving_share_chunk1=round(20 / 100 * 100), bin16=12 / 16, creep_mm=0.375,
                creep_mm_s=0.375 * 50, bin_largest120=round(240 / 256, 2), like_bins=round(12 / (240 / 256), 1), thinking_bins50=round(150 * 0.02, 1))


@block('quiz')
def quiz():
    return dict(q_pieces=2 * (336 // 14) ** 2, q_bin_mm=round(20 / 256, 3), q_err=round(10 / 256, 3), q_arm_tokens=6 * 30, q_arm_s=6 * 30 * 0.02, q_blind_cm=15 * 0.5,
                q_64=round((64 - 128) / 128 * 50, 1), q_mem=3 * 2, q_looks=round(1 / 0.25), q_success=[40 / 50, 0.4])
