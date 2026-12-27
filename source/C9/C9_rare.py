"""C9.G12: a rare case is played more often than it happens, and every ride gets a weight.
Rule: next car at least 62.55 m away (4.5 s at 50 km/h). Natural share of far too fast drivers: 1 in 100.
    .venv/bin/python C9/C9_rare.py   ->  C9_rare.json          about 5 minutes with two cores"""

import json
from math import sqrt
from multiprocessing import Pool
from pathlib import Path

from C9_rides import CONST, GO, Ride

NATURAL = 0.01


class Test(Ride):
    """like Ride, but the share of fast drivers is `share`, and the weight of the ride is kept"""

    share, weight = NATURAL, 1.0

    def new_car(self):
        self.fast = self.share
        super().new_car()
        s = self.share
        self.weight *= NATURAL / s if self.next_is_fast else (1 - NATURAL) / (1 - s)


def one(job):
    number, share = job
    k = dict(CONST, GAP=4.5, RULE='distance')
    exec(GO, k)

    class T(Test):
        pass

    T.share = share
    r = T(number, surprise='fast driver')
    while r.step(k['go'](r.seen(), r.t)):
        pass
    return r.end.startswith('contact'), r.weight


if __name__ == '__main__':
    J = {}
    with Pool(2) as p:
        for share, first in ((NATURAL, 0), (0.05, 100000), (0.10, 200000)):
            rows = p.map(one, [(first + n, share) for n in range(1, 10001)], chunksize=50)
            for n in (4000, 10000):
                x = [w if c else 0.0 for c, w in rows[:n]]
                m = sum(x) / n
                se = sqrt(sum((q - m) ** 2 for q in x) / n / n)
                J[f'{share} {n}'] = dict(contacts=sum(c for c, _ in rows[:n]), per10000=round(1e4 * m, 1), error=round(1e4 * 1.96 * se, 1), mean_weight=round(sum(w for _, w in rows[:n]) / n, 3))
                print(share, n, J[f'{share} {n}'], flush=True)
    json.dump(J, open(Path(__file__).with_name('C9_rare.json'), 'w'), indent=1)
