"""The networks that the pictures and animations show: one DQN for the weak arm, and two learned models (3 and 10 seconds of practice).

    python3 D2/D2_part1_networks_for_pictures.py

Writes intermediate/picture_dqn.pkl, picture_model3.pkl, picture_model10.pkl and intermediate/picture_fit.npz (a network that learns one row of the table)."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import pickle, numpy as np, jax, jax.numpy as jnp
from D2_part1_deep_rl import dqn, train, init, net, adam0, adam
from D2_part1_world_model import fit
from D2_part1_world_model_many import practise, attempt

I = 'D2/intermediate/'
X, Y, Z, P = train(dqn(), [0], 24000)
print('DQN exams', Y[0][::4].round(2), 'last', Y[0][-1])
pickle.dump(jax.tree.map(lambda a: np.array(a[0]), P), open(I + 'picture_dqn.pkl', 'wb'))
print('numbers in the network', sum(int(np.prod(a.shape[1:])) for a in jax.tree.leaves(P)))
for sec in (3, 10):  # seed 0 of D2_part1_world_model_many.py
    k1, k2, k3 = jax.random.split(jax.random.PRNGKey(0), 3)
    x, u, y, n = practise(np.random.default_rng(1000), sec)
    M = fit(init(k1, (4, 48, 48, 2)), jnp.array(x), jnp.array(u), jnp.array(y), n, k2)
    a, w, _ = attempt(M, k3)
    print('model', sec, 's: up for', float((np.cos(np.array(a)) < -0.87).mean()))
    pickle.dump(jax.tree.map(np.array, M), open(I + f'picture_model{sec}.pkl', 'wb'))

# a small network learns one row of the table: how many points will follow, for the arm at rest, at 36 angles. Every third angle is left out.
E = np.load(I + 'e8.npz')
V = E['q'][-1].max(1).reshape(36, 25)[:, 12]
deg = (np.arange(36) + 0.5) * 10 - 180  # 0 stands, -180 and 180 hang
rad = np.radians(deg)
x = jnp.stack([jnp.cos(rad), jnp.sin(rad)], -1)
use = np.arange(36) % 3 != 1
t = jnp.array(V / 10)
P = init(jax.random.PRNGKey(3), (2, 32, 32, 1))
o = adam0(P)
fine = np.radians(np.linspace(-180, 180, 181))
xf = jnp.stack([jnp.cos(fine), jnp.sin(fine)], -1)
loss = lambda P: jnp.mean((net(P, x[use])[:, 0] - t[use]) ** 2)
step = jax.jit(lambda P, o: adam(P, jax.grad(loss)(P), o, 2e-3))
S, C, L, H = [], [], [], []
for k in range(3001):
    if k in list(range(0, 61, 2)) + [80, 100, 150, 200, 300, 500, 1000, 3000]:
        q = np.array(net(P, xf)[:, 0]) * 10
        p = np.array(net(P, x)[:, 0]) * 10
        S.append(k); C.append(q)
        L.append(float(np.abs(p - V)[use].mean())); H.append(float(np.abs(p - V)[~use].mean()))
    P, o = step(P, o)
np.savez(I + 'picture_fit.npz', deg=deg, V=V, use=use, fine=np.degrees(fine), steps=S, curves=C, known=L, left=H)
