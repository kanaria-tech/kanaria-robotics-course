import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import os

os.environ.setdefault('XLA_FLAGS', '--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1')
import numpy as np, jax, jax.numpy as jnp, time, json, sys, cv2

raw = open((ROOT + '/D3/intermediate/pics.bin'), 'rb').read()
L = 2 + 16 + 3072
n = len(raw) // L
K = [raw[i * L : i * L + L] for i in range(n)]
kind = np.array([k[:1].decode() for k in K])
W = np.array([0 if k[1:2] == b'R' else 1 for k in K])
P = np.array([[float(k[2:10]), float(k[10:18])] for k in K])
X = np.stack([np.frombuffer(k[18:], np.uint8).reshape(24, 32, 4)[..., 2::-1] for k in K])
Y = np.column_stack([(P[:, 0] - 0.36) / 0.12, P[:, 1] / 0.18]).astype(np.float32)
SH = [(5, 5, 3, 10), (3, 3, 10, 14), (3, 3, 14, 14)]


def init(seed):
    k = jax.random.split(jax.random.PRNGKey(seed), 9)
    p = {}
    for i, s in enumerate(SH):
        p[f'c{i}'] = jax.random.normal(k[i], s) * np.sqrt(2 / (s[0] * s[1] * s[2]))
        p[f'b{i}'] = jnp.zeros(s[3])
    p['film'] = jax.random.normal(k[4], (2, 14)) * 0.3
    p['h'] = jax.random.normal(k[5], (28, 24)) * 0.2
    p['hb'] = jnp.zeros(24)
    p['o'] = jax.random.normal(k[6], (24, 2)) * 0.1
    p['ob'] = jnp.zeros(2)
    return p


gx = (np.arange(16) / 7.5 - 1).astype(np.float32)
gy = (np.arange(12) / 5.5 - 1).astype(np.float32)


def net(p, x, w):
    x = x.astype(jnp.float32) / 255 - 0.5
    for i in range(3):
        x = jax.lax.conv_general_dilated(x, p[f'c{i}'], (2, 2) if i == 0 else (1, 1), 'SAME', dimension_numbers=('NHWC', 'HWIO', 'NHWC')) + p[f'b{i}']
        if i < 2:
            x = jax.nn.relu(x)
    x = x * (1 + p['film'][w])[:, None, None, :]
    m = x.shape[0]
    a = jax.nn.softmax(x.reshape(m, -1, 14) * 2.0, axis=1).reshape(m, 12, 16, 14)
    f = jnp.concatenate([(a.sum(1) * gx[None, :, None]).sum(1), (a.sum(2) * gy[None, :, None]).sum(1)], 1)
    return jax.nn.relu(f @ p['h'] + p['hb']) @ p['o'] + p['ob']


loss = lambda p, x, w, y: jnp.abs(net(p, x, w) - y).mean()
vg = jax.jit(jax.value_and_grad(loss))
pred = jax.jit(net)


@jax.jit
def upd(p, g, m, v, t, lr):
    m = jax.tree.map(lambda a, b: 0.9 * a + 0.1 * b, m, g)
    v = jax.tree.map(lambda a, b: 0.999 * a + 0.001 * b * b, v, g)
    return jax.tree.map(lambda q, a, b: q - lr * a / (1 - 0.9**t) / (jnp.sqrt(b / (1 - 0.999**t)) + 1e-8), p, m, v), m, v


def err(p, I, w=None):
    w = W[I] if w is None else w
    e = (np.asarray(pred(p, X[I], w)) - Y[I]) * [0.12, 0.18]
    return np.hypot(*e.T) * 1000


if __name__ == '__main__':
    print(n, {k: int((kind == k).sum()) for k in 'ABCT'})
    T = np.where(kind == 'T')[0]
    idx = {k: np.where(kind == k)[0] for k in 'ABC'}
    out = {}
    steps = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    cv2.imwrite(
        '/tmp/robotics/D3/pp.png', np.vstack([np.hstack([cv2.resize(X[i][..., ::-1], None, fx=6, fy=6, interpolation=0) for i in idx[k][3:9]]) for k in 'ABC'])
    )
    for k in 'ABC':
        I = idx[k]
        tr, te = I[:-100], I[-100:]
        r = np.random.default_rng(0)
        p = init(1)
        z = jax.tree.map(jnp.zeros_like, p)
        m, v = z, z
        t0 = time.time()
        S = steps if k != 'C' else int(steps * 1.4)
        for t in range(1, S + 1):
            i = r.choice(tr, 48)
            l, g = vg(p, X[i], W[i], Y[i])
            p, m, v = upd(p, g, m, v, float(t), 3e-3 * (1 if t < S * 0.6 else 0.3 if t < S * 0.85 else 0.1))
        e = err(p, te)
        eT = err(p, T)
        print(
            k,
            'own test median mm %.1f <15mm %.2f' % (np.median(e), (e < 15).mean()),
            ' everything-test %.2f' % ((eT < 15).mean()),
            round(time.time() - t0),
            's',
            flush=True,
        )
        out[k] = {a: np.round(np.asarray(b, np.float64), 4).tolist() for a, b in p.items()}
    json.dump(out, open((ROOT + '/D3/D3_part2_exercise_networks.json'), 'w'), separators=(',', ':'))
    print(os.path.getsize((ROOT + '/D3/D3_part2_exercise_networks.json')))
