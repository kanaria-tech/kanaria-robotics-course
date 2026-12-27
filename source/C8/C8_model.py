"""C8: the museum with two halls that look alike. The model behind every number of the lecture. Standard library and NumPy.

The story. At night the guard robot of the museum (lecture C4) has to bring a box to the workshop in the west wing.
It stands in the north hall or in the south hall. Both look the same to the laser; from the north hall the west wing is
on the right, from the south hall on the left. The east wing is locked at night: whoever goes there sets off the alarm.
The only difference is the exhibit: a statue in the north, a vase in the south.

Prices in seconds:  a look with the camera 10, the wrong side 600 (alarm, the guard has to come), asking the guard 90,
giving up 240 (the box stays here until the morning).  The camera answers "statue" or "vase" and is right in 80% of the looks.

b is the belief: the probability that the robot stands in the north hall."""
from functools import lru_cache
from math import log2

LOOK, WRONG, ASK, LEAVE, EYE = 10.0, 600.0, 90.0, 240.0, 0.80
INF = float('inf')


def bayes(b, statue, eye=EYE):
    """belief after one answer of the camera"""
    p, q = (eye, 1 - eye) if statue else (1 - eye, eye)
    return p * b / (p * b + q * (1 - b))


def belief(lead, eye=EYE, start=0.5):
    """belief after n answers "statue" and m answers "vase": only the lead n - m counts"""
    o = start / (1 - start) * (eye / (1 - eye)) ** lead
    return o / (1 + o)


def race(k, eye=EYE, look=LOOK, wrong=WRONG):
    """Rule "stop as soon as one side leads by k". Start 50%. Returns price, share of mistakes, mean number of looks (exact)."""
    r = eye / (1 - eye)
    err = 1 / (1 + r ** k)
    n = k / (2 * eye - 1) * (1 - 2 * err) if eye != 0.5 else k * k
    return look * n + wrong * err, err, n


def fixed(n, eye=EYE, look=LOOK, wrong=WRONG):
    """Rule "n looks, then the majority" (n odd). Returns price, share of mistakes"""
    from math import comb
    err = sum(comb(n, i) * eye ** i * (1 - eye) ** (n - i) for i in range(0, (n - 1) // 2 + 1))
    return look * n + wrong * err, err


class Best:
    """The best rule, exactly. States: the lead (statue minus vase), from -N to N. Rounds until nothing changes (value iteration).
    exits: fixed prices to get out (ask, give up). wrong: (price if it goes right and stands in the south, ... goes left and stands in the north)."""

    def __init__(self, eye=EYE, look=LOOK, wrong=WRONG, exits=(), start=0.5, N=60, looks=None):
        self.eye, self.look, self.start, self.N = eye, look, start, N
        self.wrong = wrong if isinstance(wrong, tuple) else (wrong, wrong)
        self.exits = tuple(x for x in exits if x is not None)
        self.L = range(-N, N + 1)
        self.b = {k: belief(k, eye, start) for k in self.L}
        self.stop = {k: self.now(self.b[k]) for k in self.L}
        V, self.rounds, self.history = dict(self.stop), 0, []
        while True:
            W = {k: self.stop[k] if abs(k) == N else min(self.stop[k], self.more(k, V)) for k in self.L}
            self.rounds += 1
            self.history.append(dict(W))
            d = max(abs(W[k] - V[k]) for k in self.L)
            V = W
            if d < 1e-12 or self.rounds == looks:
                break
        self.V = V

    def now(self, b):
        return min(b * self.wrong[1], (1 - b) * self.wrong[0], *self.exits)

    def more(self, k, V):
        b, e = self.b[k], self.eye
        p = b * e + (1 - b) * (1 - e)
        return self.look + p * V[k + 1] + (1 - p) * V[k - 1]

    def act(self, k):
        """what the rule does at this lead"""
        if abs(k) < self.N and self.more(k, self.V) < self.stop[k] - 1e-9:
            return 'look'
        b = self.b[k]
        c = {'right': (1 - b) * self.wrong[0], 'left': b * self.wrong[1]}
        c.update({f'exit{i}': x for i, x in enumerate(self.exits)})
        return min(c, key=c.get)

    def borders(self):
        """smallest and largest lead at which it goes on looking, or None"""
        q = [k for k in self.L if self.act(k) == 'look']
        return (min(q), max(q)) if q else None


def follow(rule, eye=EYE, start=0.5, trust=None, prices=None, most=400, misled=0.0):
    """What happens if the robot follows the rule: exact, by carrying all probabilities forward.
    rule(b, looks) -> 'look', 'left', 'right', 'ask', 'leave'. start: how often it stands in the north.
    trust: what the robot believes about its camera. misled: share of evenings in which all looks are wrong together
    (the single look stays right in `eye` of all cases)."""
    P = dict(look=LOOK, wrong=WRONG, ask=ASK, leave=LEAVE)
    P.update(prices or {})
    t = trust or eye
    good = (eye if not misled else eye / (1 - misled))
    out = dict(price=0.0, wrong=0.0, looks=0.0, ask=0.0, leave=0.0, dist={}, says=0.0)
    for north in (True, False):
        for bad in ((False, True) if misled else (False,)):
            w = (start if north else 1 - start) * ((misled if bad else 1 - misled) if misled else 1)
            if not w:
                continue
            p = 0.0 if bad else good                  # chance that one look is right
            up = p if north else 1 - p                # chance of the answer "statue"
            S = {0: w}
            for n in range(most + 1):
                N = {}
                for k, q in S.items():
                    b = belief(k, t, start)
                    a = rule(b, n) if n < most else 'ask'
                    if a == 'look':
                        if up:
                            N[k + 1] = N.get(k + 1, 0) + q * up
                        if up < 1:
                            N[k - 1] = N.get(k - 1, 0) + q * (1 - up)
                        continue
                    err = (a == 'right') != north and a in ('left', 'right')
                    c = n * P['look'] + (P['wrong'] if err else 0) + (P['ask'] if a == 'ask' else 0) + (P['leave'] if a == 'leave' else 0)
                    out['price'] += q * c
                    out['looks'] += q * n
                    out['wrong'] += q * err
                    out['says'] += q * max(b, 1 - b)
                    if a in ('ask', 'leave'):
                        out[a] += q
                    out['dist'][round(c, 6)] = out['dist'].get(round(c, 6), 0) + q
                S = {k: q for k, q in N.items() if q > 1e-18}
                if not S:
                    break
    return out


def limit(sure, last='ask', most=10 ** 9):
    """Rule "go as soon as you are sure enough" """
    return lambda b, n: ('right' if b >= sure - 1e-12 else 'left' if 1 - b >= sure - 1e-12 else 'look' if n < most else last)


def H(p):
    """uncertainty of a list of probabilities in bits"""
    return -sum(x * log2(x) for x in p if x > 0)


def gain(b, eye=EYE, eye2=None):
    """expected information of one look in bits. eye: P(yes | north), eye2: P(no | south)"""
    e2 = eye if eye2 is None else eye2
    p = b * eye + (1 - b) * (1 - e2)
    after = 0
    for q, l1, l2 in ((p, eye, 1 - e2), (1 - p, 1 - eye, e2)):
        if q > 0:
            x = b * l1 / q
            after += q * H((x, 1 - x))
    return H((b, 1 - b)) - after
