"""A real little world model: learn from random pushes in MuJoCo what a push does to a block, then plan by imagination."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import os

os.environ.setdefault('XLA_FLAGS', '--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1')
import numpy as np, mujoco, jax, jax.numpy as jnp, json, pickle, time, math

XML = '''<mujoco><option timestep="0.002" integrator="implicitfast"/><worldbody><geom type="plane" size="1 1 .1" friction=".35 .005 .0001"/>
<body name="b" pos="0 0 .02"><freejoint/><geom type="box" size=".045 .025 .02" mass=".15" friction=".35 .005 .0001"/><geom type="box" pos=".03 .04 0" size=".015 .015 .02" mass=".05" friction=".35 .005 .0001"/></body>
<body name="f" mocap="true" pos="1 1 .03"><geom type="cylinder" size=".008 .025" friction=".5 .005 .0001"/></body></worldbody></mujoco>'''
m = mujoco.MjModel.from_xml_string(XML)
d = mujoco.MjData(m)


def reset(s=(0, 0, 0)):
    mujoco.mj_resetData(m, d)
    d.qpos[:3] = [s[0], s[1], 0.02]
    d.qpos[3:7] = [math.cos(s[2] / 2), 0, 0, math.sin(s[2] / 2)]
    d.mocap_pos[0] = [1, 1, 0.03]
    mujoco.mj_forward(m, d)


def state():
    q = d.qpos
    return np.array([q[0], q[1], 2 * math.atan2(q[6], q[3])])


def rot(a):
    return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])


def push(a, rec=None):
    """a = (direction phi, sideways offset o, length l) in the frame of the block. The finger comes from outside and pushes for l metres after 9 cm of approach."""
    s = state()
    R = rot(s[2])
    v = np.array([math.cos(a[0]), math.sin(a[0])])
    n = np.array([-v[1], v[0]])
    p0 = -v * 0.09 + n * a[1]
    v, p0 = R @ v, s[:2] + R @ p0
    T = (0.03 + a[2] + 0.03) / 0.12
    T = (0.09 + a[2]) / 0.15
    N = int(T / 0.002)
    for i in range(N):
        d.mocap_pos[0] = [*(p0 + v * (0.09 + a[2]) * (i / N) * 1.0), 0.03] if 1 else 0
        mujoco.mj_step(m, d)
        if rec is not None and i % 25 == 0:
            rec.append((state(), d.mocap_pos[0][:2].copy()))
    d.mocap_pos[0] = [1, 1, 0.03]
    for i in range(40):
        mujoco.mj_step(m, d)
    if rec is not None:
        rec.append((state(), np.array([1.0, 1.0])))


def sample(r, n):
    return np.column_stack([r.uniform(-np.pi, np.pi, n), r.uniform(-0.035, 0.035, n), r.uniform(-0.035, 0.05, n)])


def delta(s0, s1):
    e = rot(-s0[2]) @ (s1[:2] - s0[:2])
    return np.array([e[0], e[1], (s1[2] - s0[2] + np.pi) % (2 * np.pi) - np.pi])


def feat(a):
    a = np.atleast_2d(a)
    return np.column_stack([np.cos(a[:, 0]), np.sin(a[:, 0]), a[:, 1] / 0.035, a[:, 2] / 0.05, np.cos(2 * a[:, 0]), np.sin(2 * a[:, 0])]).astype(np.float32)


SC = np.array([0.03, 0.03, 0.5])


def fit(A, D, steps=2500, seed=0, n=48):
    k = jax.random.split(jax.random.PRNGKey(seed), 6)
    p = [
        (jax.random.normal(k[0], (6, n)) * 0.6, jnp.zeros(n)),
        (jax.random.normal(k[1], (n, n)) * 0.2, jnp.zeros(n)),
        (jax.random.normal(k[2], (n, 3)) * 0.05, jnp.zeros(3)),
    ]

    def f(p, x):
        for w, b in p[:-1]:
            x = jnp.tanh(x @ w + b)
        return x @ p[-1][0] + p[-1][1]

    X, Y = feat(A), (D / SC).astype(np.float32)
    vg = jax.jit(jax.value_and_grad(lambda p, x, y: jnp.abs(f(p, x) - y).mean()))

    @jax.jit
    def up(p, g, mm, v, t, lr):
        mm = jax.tree.map(lambda a, b: 0.9 * a + 0.1 * b, mm, g)
        v = jax.tree.map(lambda a, b: 0.999 * a + 0.001 * b * b, v, g)
        return jax.tree.map(lambda q, a, b: q - lr * a / (1 - 0.9**t) / (jnp.sqrt(b / (1 - 0.999**t)) + 1e-8), p, mm, v), mm, v

    z = jax.tree.map(jnp.zeros_like, p)
    mm, v = z, z
    r = np.random.default_rng(seed)
    for t in range(1, steps + 1):
        i = r.integers(0, len(X), 64)
        l, g = vg(p, X[i], Y[i])
        p, mm, v = up(p, g, mm, v, float(t), 4e-3 * (1 if t < steps * 0.6 else 0.3 if t < steps * 0.85 else 0.1))
    P = [(np.asarray(w), np.asarray(b)) for w, b in p]

    def pred(a):
        x = feat(a)
        for w, b in P[:-1]:
            x = np.tanh(x @ w + b)
        return (x @ P[-1][0] + P[-1][1]) * SC

    return pred


def step(s, D):
    s = np.atleast_2d(s)
    c, q = np.cos(s[:, 2]), np.sin(s[:, 2])
    return np.column_stack([s[:, 0] + c * D[:, 0] - q * D[:, 1], s[:, 1] + q * D[:, 0] + c * D[:, 1], s[:, 2] + D[:, 2]])


cost = lambda s, g: np.hypot(s[:, 0] - g[0], s[:, 1] - g[1]) * 100 + np.abs((s[:, 2] - g[2] + np.pi) % (2 * np.pi) - np.pi) * 3.0  # cm + 3 cm per radian
good = lambda s, g: math.hypot(s[0] - g[0], s[1] - g[1]) < 0.015 and abs((s[2] - g[2] + np.pi) % (2 * np.pi) - np.pi) < math.radians(15)


def plan(pred, s, g, r, n=600, keep=None):
    A = sample(r, n)
    F = step(np.repeat(np.atleast_2d(s), n, 0), pred(A))
    c = cost(F, g)
    i = int(c.argmin())
    if keep is not None:
        keep.append((A, F, i))
    return A[i], float(c[i])


if __name__ == '__main__':
    t0 = time.time()
    r = np.random.default_rng(0)
    A = sample(r, 4200)
    D = []
    for a in A:
        reset()
        s0 = state()
        push(a)
        D.append(delta(s0, state()))
    D = np.array(D)
    print(
        '4200 pushes',
        round(time.time() - t0),
        's; moved',
        (np.hypot(D[:, 0], D[:, 1]) > 0.002).mean(),
        'median cm',
        100 * np.median(np.hypot(D[:, 0], D[:, 1])),
        flush=True,
    )
    T = slice(4000, 4200)
    J = {}
    models = {n: fit(A[:n], D[:n]) for n in (30, 100, 300, 1000, 4000)}
    for n, p in models.items():
        e = p(A[T]) - D[T]
        J.setdefault('one', {})[n] = [float(100 * np.median(np.hypot(e[:, 0], e[:, 1]))), float(np.degrees(np.median(np.abs(e[:, 2]))))]
        print(n, J['one'][n], flush=True)
    # dream: k pushes in a row, never looking
    K = 10
    E = np.zeros((60, K, 2))
    for j in range(60):
        reset()
        s = state()[None]
        for k in range(K):
            a = sample(r, 1)[0]
            s = step(s, models[4000](a))
            push(a)
            q = state()
            E[j, k] = [100 * math.hypot(*(s[0, :2] - q[:2])), abs(math.degrees((s[0, 2] - q[2] + np.pi) % (2 * np.pi) - np.pi))]
    J['dream'] = np.median(E, 0).tolist()
    print('dream cm', np.median(E[..., 0], 0).round(2), 'deg', np.median(E[..., 1], 0).round(1), flush=True)
    goals = [np.array([0.12 * math.cos(q), 0.12 * math.sin(q), z]) for q, z in zip(r.uniform(-np.pi, np.pi, 60), r.uniform(-1.2, 1.2, 60))]

    def runs(sel, N=8, cl=True, ng=60):
        ok = 0
        used = []
        exp = []
        real = []
        for g in goals[:ng]:
            reset()
            im = state()
            for k in range(N):
                s = state() if cl else im
                a, c = sel(s, g)
                im = step(s, PR(a))[0] if PR else im
                push(a)
                exp.append(c)
                real.append(float(cost(state()[None], g)[0]))
                if good(state(), g) and cl:
                    used.append(k + 1)
                    break
            ok += good(state(), g)
        return ok / ng * 100, float(np.mean(used)) if used else None, float(np.median(exp)), float(np.median(real))

    J['plan'] = {}
    for n in (30, 100, 1000, 4000):
        PR = models[n]
        J['plan'][f'look_{n}'] = runs(lambda s, g: plan(PR, s, g, r))
        print(n, J['plan'][f'look_{n}'], flush=True)
    PR = models[4000]
    J['plan']['blind_4000'] = runs(lambda s, g: plan(PR, s, g, r), cl=False)
    print('blind', J['plan']['blind_4000'])
    for nn in (1, 5, 20, 100):
        J['plan'][f'futures_{nn}'] = runs(lambda s, g: plan(PR, s, g, r, nn))
        print('futures', nn, J['plan'][f'futures_{nn}'], flush=True)
    # a nice example for the film
    best = None
    for gi, g in enumerate(goals):
        rr = np.random.default_rng(gi)
        reset()
        film = []
        for k in range(8):
            s = state()
            keep = []
            a, c = plan(PR, s, g, rr, keep=keep)
            rec = []
            push(a, rec)
            film.append((s, keep[0], rec, a))
            if good(state(), g):
                break
        if good(state(), g) and len(film) == 4:
            best = (g, film)
            break
    pickle.dump(best, open((ROOT + '/D3/intermediate/push_film.pkl'), 'wb'))
    json.dump(J, open((ROOT + '/D3/D3_part2_world_model_of_pushing.json'), 'w'), indent=0)
    print('done', round(time.time() - t0), 'film', best is not None and len(best[1]))
