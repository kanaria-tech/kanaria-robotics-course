"""The large maps of lecture A6, each point is one simulated arm. "starts" calculates only the map of starts again. Writes A6/intermediate/A6_maps.npz (about 1 minute).

    .venv/bin/python A6/A6_maps.py"""

import sys

import numpy as np
from A6_model import *

OUT = 'A6/intermediate/A6_maps.npz'


def strength_delay(load, S, D, **k):
    """works[delay, strength]"""
    out = np.zeros((len(D), len(S)), bool)
    for i, d in enumerate(D):
        out[i] = facts(run(load=load, strength=S, delay=d, keep=False, **k))['works']
    return out


def starts(A, V, motor=7.0, target=45.0, load=1.0, T=5.0, delay=0.02, **k):
    """From which angle and speed does the arm come back to the target? 2: directly, 1: after swinging through the bottom, 0: not within T seconds.
    A turn over the top (more than 180 degrees beside the target) counts as lost. The sum of I already holds the load, as it does before a push,
    and the queue of old angles is filled with the angle of the start. """
    held = (float(pull(load)) - WEIGHT) * np.cos(np.radians(target))
    a, v = np.meshgrid(A, V)
    out = np.zeros(a.shape, int)
    for i in range(len(V)):
        o = run(load=load, target=target, motor=motor, delay=delay, start=a[i], speed0=np.radians(v[i]), push=0.0, load_at=0.0, push_at=T, T=T, held=held, **k)
        q = o['q']
        far = np.abs(q - target).max(0) > 180
        end = np.abs(q[-250:] - target).max(0) < 3
        deep = q.min(0) < -90
        out[i] = np.where(end & ~far, np.where(deep, 1, 2), 0)
    return out


if __name__ == '__main__':
    S, D = np.geomspace(0.25, 4, 161), np.arange(0, 0.1001, 0.002)
    W = np.load(OUT)['W'] if 'starts' in sys.argv else np.array([strength_delay(m, S, D) for m in LOADS])
    A, V = np.linspace(-90, 120, 141), np.linspace(-500, 500, 121)
    R = starts(A, V)
    np.savez(OUT, S=S, D=D, W=W, A=A, V=V, R=R)
    print('strength x delay:', W.shape, 'share that works', W.mean((1, 2)).round(3), 'all three', W.all(0).mean().round(3))
    ok = W.all(0)
    for i in range(0, len(D), 5):
        s = S[ok[i]]
        print(f'{1000 * D[i]:.0f} ms:', f'{s.min():.2f} to {s.max():.2f}' if len(s) else 'none')
    print('oldest data with a strength for all three:', 1000 * D[ok.any(1)].max(), 'ms')
    print('starts:', R.shape, 'directly', (R == 2).mean().round(3), 'after a swing', (R == 1).mean().round(3))
    z = R[len(V) // 2]
    print('from rest: comes back directly from', A[z == 2], 'degrees; after a swing from', A[z == 1])
