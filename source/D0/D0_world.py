"""D0: the world of the exercise for numpy, and many copies of its network trained side by side.

examples(...) calls kitchen.py of the exercise, so the pictures are the same. Nets trains S networks at once (S random starts),
one picture per step, with the same first weights and the same order as the exercise. The section `same` of D0_numbers.py checks
that both programs give the same miss for every start."""
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D0_exercise_runs import load  # noqa: E402

K = load('kitchen')
MIDDLE, UNIT, ROOM = K.MIDDLE, K.UNIT, K.ROOM
KINDS = ('same kind', 'cup alone', 'blue cups', 'red box', 'shadow', 'right half')


def examples(cups='red', number=400, seed=1, places='everywhere', clutter=False):
    e = K.Kitchen(cups, places, clutter).examples(number, seed)
    return np.array([p for p, _ in e]), np.array([t for _, t in e])


def tests(cups='red', places='everywhere', clutter=False, number=200):
    t = K.Kitchen(cups, places, clutter).tests(number)
    return {k: (np.array([p for p, _ in v]), np.array([a for _, a in v])) for k, v in t.items()}


def spread(v, digits=1):
    """median, lowest, highest"""
    v = np.asarray(v, float)
    return [round(float(np.median(v)), digits), round(float(v.min()), digits), round(float(v.max()), digits)]


class Nets:
    """S networks with the same shape: 48 inputs, n neurons with ReLU (0 = one sum), one output in units of 100 mm."""

    def __init__(self, seeds, n, first=0.05, last=0.35):
        S = len(seeds)
        self.n = n
        self.W, self.b = np.zeros((S, n, 48)), np.zeros((S, n))
        self.v, self.c = np.zeros((S, n or 48)), np.zeros(S)
        self.dice = [random.Random(s) for s in seeds]           # the exercise uses the same dice for the first weights and for the shuffling
        for i, d in enumerate(self.dice):
            if n:
                self.W[i] = [[d.gauss(0, first) for _ in range(48)] for _ in range(n)]
                self.v[i] = [d.gauss(0, last) for _ in range(n)]

    def forward(self, X):
        """X: (S, m, 48) -> values (S, m, n), answers (S, m)"""
        H = np.maximum(0, np.einsum('snk,smk->smn', self.W, X) + self.b[:, None]) if self.n else X
        return H, np.einsum('smn,sn->sm', H, self.v) + self.c[:, None]

    def miss(self, X, t):
        """average distance in mm for each start; X (m,48) for all, or (S,m,48)"""
        return np.abs(self.error(X, t)).mean(1)

    def error(self, X, t):
        if X.ndim == 2:
            X, t = np.broadcast_to(X, (len(self.c),) + X.shape), np.broadcast_to(t, (len(self.c), len(t)))
        return MIDDLE + UNIT * self.forward(X)[1] - t

    def round(self, X, t, rate, dice, decay=0.0, order=None):
        """One round through all examples of every start, one picture per step (X: S,m,48)"""
        S, m, _ = X.shape
        order = order if order is not None else np.array([d.permutation(m) for d in dice])
        y = (t - MIDDLE) / UNIT
        a = np.arange(S)
        for j in range(m):
            x, z = X[a, order[:, j]], y[a, order[:, j]]
            H = np.maximum(0, np.einsum('snk,sk->sn', self.W, x) + self.b) if self.n else x
            g = 2 * ((H * self.v).sum(1) + self.c - z)
            if self.n:
                back = g[:, None] * self.v * (H > 0)
                self.W -= rate * (back[:, :, None] * x[:, None, :] + 2 * decay * self.W)
                self.b -= rate * back
            self.v -= rate * (g[:, None] * H + 2 * decay * self.v)
            self.c -= rate * g


def train(cups='red', n=0, number=400, rounds=100, rate=0.01, starts=30, seeds=None, places='everywhere', clutter=False, decay=0.0, change=None, watch=None):
    """S starts, each with its own examples. Returns the networks, the examples and a list of what `watch` returned after each round."""
    seeds = list(seeds or range(1, starts + 1))
    data = [examples(cups, number, s, places, clutter) for s in seeds]
    X, t = np.array([d[0] for d in data]), np.array([d[1] for d in data])
    if change:
        X, t = change(X, t, seeds)
    nets, log = Nets(seeds, n), []
    order = [list(range(number)) for _ in seeds]
    for r in range(rounds):
        for d, o in zip(nets.dice, order):
            d.shuffle(o)                                        # the same order as in the exercise
        nets.round(X, t, rate, None, decay, np.array(order))
        if watch:
            log.append(watch(nets, X, t))
    return nets, X, t, log
