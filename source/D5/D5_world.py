"""D5: the canteen of the exercise for numpy, and many copies of its network trained side by side.

cups(...) calls canteen.py of the exercise, so the pictures are the same. first_day(...) trains S robots with the same dice as
first_year.py. The section `same` of D5_numbers.py checks that both programs give the same answers.

A set of cups is a dictionary: X pictures (m, 48), t places in mm (m,), blue (m,), wet (m,). For S robots with their own cups there
is one more dimension in front."""
import copy
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D5_exercise_runs import load  # noqa: E402

K = load('canteen')
MIDDLE, UNIT, ROOM, WEEKS, CUPS, CHANGE_WEEK = K.MIDDLE, K.UNIT, K.ROOM, K.WEEKS, K.CUPS, K.CHANGE_WEEK
NEURONS, RATE, STARTS = 8, 0.05, 30


def pack(list_of_cups):
    c = list_of_cups
    return dict(X=np.array([q.picture for q in c]), t=np.array([q.place for q in c]), blue=np.array([q.colour == 'blue' for q in c]), wet=np.array([q.wet for q in c]))


def cups(number=400, seed=1, **how):
    d = random.Random(seed)
    return pack([K.make_cup(d, **how) for _ in range(number)])


def many(sets):
    return {k: np.array([s[k] for s in sets]) for k in sets[0]}


def join(a, b):
    """The cups of both sets, robot by robot"""
    return {k: np.concatenate([a[k], b[k]], 1) for k in a}


def spread(v, digits=0):
    """median, lowest, highest"""
    v = np.asarray(v, float)
    return [round(float(np.median(v)), digits), round(float(v.min()), digits), round(float(v.max()), digits)]


class Nets:
    """S networks: 48 inputs, n neurons with ReLU, one output in units of 100 mm"""

    def __init__(self, dice, n=NEURONS):
        S = len(dice)
        self.W, self.b, self.v, self.c = np.zeros((S, n, 48)), np.zeros((S, n)), np.zeros((S, n)), np.zeros(S)
        for i, d in enumerate(dice):
            self.W[i] = [[d.gauss(0, 0.05) for _ in range(48)] for _ in range(n)]
            self.v[i] = [d.gauss(0, 0.35) for _ in range(n)]

    def copy(self):
        return copy.deepcopy(self)

    def forward(self, X):
        """X: (m, 48) for all robots or (S, m, 48)"""
        X = np.broadcast_to(X, (len(self.c),) + X.shape) if X.ndim == 2 else X
        H = np.maximum(0, np.einsum('snk,smk->smn', self.W, X) + self.b[:, None])
        return H, np.einsum('smn,sn->sm', H, self.v) + self.c[:, None]

    def place(self, X):
        return MIDDLE + UNIT * self.forward(X)[1]

    def error(self, s):
        """how many mm the hand is to the right of the cup"""
        return self.place(s['X']) - s['t']

    def share(self, s):
        """of 100 cups, for each robot"""
        return 100 * (np.abs(self.error(s)) <= ROOM).mean(1)

    def step(self, x, t, rate=RATE, pull=None):
        """One picture for every robot. pull = (strength per number, anchor): holds the numbers back (EWC)"""
        H = np.maximum(0, np.einsum('snk,sk->sn', self.W, x) + self.b)
        g = 2 * ((H * self.v).sum(1) + self.c - (t - MIDDLE) / UNIT)
        back = g[:, None] * self.v * (H > 0)
        dW, db, dv, dc = back[:, :, None] * x[:, None, :], back, g[:, None] * H, g
        if pull:
            F, A = pull
            dW, db, dv, dc = dW + F.W * (self.W - A.W), db + F.b * (self.b - A.b), dv + F.v * (self.v - A.v), dc + F.c * (self.c - A.c)
        self.W -= rate * dW
        self.b -= rate * db
        self.v -= rate * dv
        self.c -= rate * dc


def learn(nets, new, old, steps, dice, half=0.5, watch=None, every=100, **more):
    """As learn_again in the exercise: before each step it is decided by chance whether an old or a new picture is used."""
    S, a, log = len(nets.c), np.arange(len(nets.c)), []
    n_new, n_old = (new['t'].shape[1] if new else 0), (old['t'].shape[1] if old else 0)
    for k in range(steps):
        if watch and k % every == 0:
            log.append(watch(nets))
        use_old = np.full(S, not n_new) if not (n_new and n_old) else dice.random(S) < half
        i, j = dice.integers(max(1, n_new), size=S), dice.integers(max(1, n_old), size=S)
        x, t = np.empty((S, 48)), np.empty(S)
        if n_new:
            x[~use_old], t[~use_old] = new['X'][a, i][~use_old], new['t'][a, i][~use_old]
        if n_old:
            x[use_old], t[use_old] = old['X'][a, j][use_old], old['t'][a, j][use_old]
        nets.step(x, t, **more)
    if watch:
        log.append(watch(nets))
        return nets, log
    return nets


def first_day(starts=STARTS, steps=60 * 400):
    """The robots of the exercise with SEED 1, 2, ...: their 400 pictures, their 200 exam pictures, the trained networks"""
    dice = [random.Random(s) for s in range(1, starts + 1)]
    school = [[K.make_cup(d) for _ in range(400)] for d in dice]
    exam = [[K.make_cup(d) for _ in range(200)] for d in dice]
    nets = Nets(dice)
    school = many([pack(c) for c in school])
    a = np.arange(starts)
    order = np.array([[d.choice(range(400)) for _ in range(steps)] for d in dice])
    for k in range(steps):
        nets.step(school['X'][a, order[:, k]], school['t'][a, order[:, k]])
    return nets, school, many([pack(c) for c in exam])
