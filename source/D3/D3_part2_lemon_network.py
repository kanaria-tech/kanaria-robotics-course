"""One usual place or many places? Real small networks look at MuJoCo pictures of the kitchen table and say where the lemon lies (topic D3.5).

Network "one place": 300 pictures, the lemon always at the usual place (each time about 1 cm more or less).
Network "many places": 300 pictures, the lemon anywhere on the free part of the table.
Everything else changes in the same way in both sets: the light, the cup, the tomato and the plate.
Test: the lemon lies exactly d = 1 ... 14 cm beside the usual place. Success: the answer is closer than 2 cm to the lemon.
The first value in the lists (distance_cm 0) is another test, the usual one: places like those of the training, about 1 cm more or less. In the
40 pictures the lemon lies 0.4 to 2.8 cm from the usual place, never at 0. So it does not belong on the axis of distances.
Eight networks of each kind (own pictures, own start values); 40 pictures per network and distance.

    python3 D3/D3_part2_lemon_network.py            pictures, 16 trainings, test -> D3_part2_lemon_network.json (about 5 minutes)
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start
import json, math, pickle, time

sys.argv = ['x', 'none']
from D3_part1_title_picture_and_animations_3d import *  # arm_scene, setb, HOME, LE and the Robot with its camera

import jax, jax.numpy as jnp

W_, H_ = 64, 48
AREA = (0.13, 0.36, -0.02, 0.20)  # metres: here the lemon may lie in "many places" and in the test
USUAL = np.array([LE[0], LE[1]])
DIST = [0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 14]
NNET, NPIC, NTEST = 8, 300, 40
OUT = ROOT + '/D3/D3_part2_lemon_network.json'
T0 = time.time()

R = Robot(spec=arm_scene(), w=W_ * 2, h=H_ * 2, ss=1, fovy=30, amb=0.42)
R.view([0.235, 0.06, 0.02], 0.86, 152, -38)
R.d.qpos[:6] = HOME


def picture(r, lemon):
    """the table with the lemon at this place, other things and light by chance; 64 x 48 pixels"""
    setb(R, 'lemon', (*lemon, 0.021))
    spots = [lemon, np.array([0.235, -0.115])]
    for nm, z, box in (('cup', 0.0, (0.28, 0.40, 0.05, 0.26)), ('tomato', 0.026, (0.12, 0.38, -0.04, 0.22)), ('plate', 0.0, (0.10, 0.36, 0.05, 0.28))):
        for _ in range(200):
            p = np.array([r.uniform(*box[:2]), r.uniform(*box[2:])])
            if all(np.hypot(*(p - q)) > 0.085 for q in spots):
                break
        spots.append(p)
        setb(R, nm, (*p, z))
    im = over(R.frame(), (222, 228, 231)).astype(np.float32) * r.uniform(0.7, 1.15) + r.normal(size=(H_ * 2, W_ * 2, 3)) * 4
    return cv2.resize(np.clip(im, 0, 255), (W_, H_), interpolation=cv2.INTER_AREA).astype(np.uint8)


def beside(r, dist):
    """a place that is dist (metres) away from the usual one and still inside the area"""
    while True:
        a = r.uniform(0, 2 * math.pi)
        p = USUAL + dist * np.array([math.cos(a), math.sin(a)])
        if AREA[0] <= p[0] <= AREA[1] and AREA[2] <= p[1] <= AREA[3]:
            return p


SH = [(5, 5, 3, 16), (3, 3, 16, 24), (3, 3, 24, 24)]
gx, gy = np.linspace(-1, 1, W_ // 2).astype(np.float32), np.linspace(-1, 1, H_ // 2).astype(np.float32)


def init(seed):
    k = jax.random.split(jax.random.PRNGKey(seed), 6)
    p = {f'c{i}': jax.random.normal(k[i], s) * np.sqrt(2 / (s[0] * s[1] * s[2])) for i, s in enumerate(SH)}
    p |= {f'b{i}': jnp.zeros(s[3]) for i, s in enumerate(SH)}
    return p | dict(h=jax.random.normal(k[3], (48, 48)) * 0.15, hb=jnp.zeros(48), o=jax.random.normal(k[4], (48, 2)) * 0.05, ob=jnp.zeros(2))


def net(p, x):
    x = x.astype(jnp.float32) / 255 - 0.5
    for i in range(3):
        x = jax.lax.conv_general_dilated(x, p[f'c{i}'], (2, 2) if i == 0 else (1, 1), 'SAME', dimension_numbers=('NHWC', 'HWIO', 'NHWC')) + p[f'b{i}']
        x = jax.nn.relu(x) if i < 2 else x
    n = x.shape[0]
    a = jax.nn.softmax(x.reshape(n, -1, 24) * 2.0, axis=1).reshape(n, H_ // 2, W_ // 2, 24)
    f = jnp.concatenate([(a.sum(1) * gx[None, :, None]).sum(1), (a.sum(2) * gy[None, :, None]).sum(1)], 1)
    return jax.nn.relu(f @ p['h'] + p['hb']) @ p['o'] + p['ob']


MID, SCALE = np.array([0.245, 0.09]), 0.1
vg = jax.jit(jax.value_and_grad(lambda p, x, y: jnp.abs(net(p, x) - y).mean()))
pred = jax.jit(net)
where = lambda p, x: np.asarray(pred(p, x)) * SCALE + MID


@jax.jit
def upd(p, g, m, v, t, lr):
    m = jax.tree.map(lambda a, b: 0.9 * a + 0.1 * b, m, g)
    v = jax.tree.map(lambda a, b: 0.999 * a + 0.001 * b * b, v, g)
    return jax.tree.map(lambda q, a, b: q - lr * a / (1 - 0.9**t) / (jnp.sqrt(b / (1 - 0.999**t)) + 1e-8), p, m, v), m, v


def fit(X, Y, seed, steps=1500):
    p = init(seed)
    z = jax.tree.map(jnp.zeros_like, p)
    m, v, r = z, z, np.random.default_rng(seed)
    Y = ((Y - MID) / SCALE).astype(np.float32)
    for t in range(1, steps + 1):
        i = r.integers(0, len(X), 32)
        _, g = vg(p, X[i], Y[i])
        p, m, v = upd(p, g, m, v, float(t), 2e-3 * (1 if t < steps * 0.6 else 0.3 if t < steps * 0.85 else 0.1))
    return p


if __name__ == '__main__':
    r = np.random.default_rng(9)
    T = {q: [beside(r, q / 100) if q else USUAL + r.normal(size=2) * 0.01 for _ in range(NTEST)] for q in DIST}
    XT = {q: np.stack([picture(r, p) for p in T[q]]) for q in DIST}
    print('test pictures', round(time.time() - T0), 's', flush=True)
    A = {k: np.zeros((NNET, len(DIST), NTEST)) for k in ('one', 'many')}
    keep = {}
    for s in range(NNET):
        for k in A:
            r = np.random.default_rng(100 + s)
            L = [USUAL + r.normal(size=2) * 0.01 if k == 'one' else np.array([r.uniform(*AREA[:2]), r.uniform(*AREA[2:])]) for _ in range(NPIC)]
            p = fit(np.stack([picture(r, q) for q in L]), np.array(L), s)
            for j, q in enumerate(DIST):
                A[k][s, j] = 100 * np.hypot(*(where(p, XT[q]) - np.array(T[q])).T)
            print(k, s, (A[k][s] < 2).mean(1).round(2).tolist(), round(time.time() - T0), 's', flush=True)
            if s == 0:
                keep[k] = jax.tree.map(np.asarray, p)
    J = dict(distance_cm=DIST, networks=NNET, pictures=NPIC, test_pictures=NTEST, success_cm=2)
    for k in A:
        S = 100 * (A[k] < 2).mean(2)
        J[k] = dict(mean=S.mean(0).round(1).tolist(), lo=S.min(0).round(1).tolist(), hi=S.max(0).round(1).tolist(), error_cm=np.median(A[k], (0, 2)).round(2).tolist())
        print(k, J[k])
    json.dump(J, open(OUT, 'w'), indent=0)
    pickle.dump(dict(nets=keep, examples={q: (XT[q][:6], np.array(T[q][:6])) for q in DIST}), open(ROOT + '/D3/intermediate/lemon_network.pkl', 'wb'))
