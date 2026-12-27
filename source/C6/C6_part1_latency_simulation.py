"""One piece of news on its way from the laser to the wheels: 10,000 random moments. C6_part1_numbers.py uses the same model for all numbers of C6.3."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import random, json

R = random.Random(6)
PER = [('laser', 100, 5), ('map', 200, 15), ('path follower', 50, 10), ('wheel controller', 10, 1)]
MOTOR = 50


def one(r=None, phase=None):
    """returns total, waited, worked with nodes on their own clocks"""
    t = 0.0
    w = 0.0
    k = []
    for i, (n, p, c) in enumerate(PER):
        ph = phase[i] if phase else r.random() * p
        wait = (ph - t) % p
        k.append((n, t, t + wait, t + wait + c))
        t += wait + c
        w += wait
    k.append(('motor', t, t, t + MOTOR))
    return t + MOTOR, w, k


def event(r):
    """map and path follower are woken by the message; laser and wheels keep their clocks"""
    return r.random() * 100 + 5 + 15 + 10 + r.random() * 10 + 1 + MOTOR


def reflex(r):
    a = r.random() * 100 + 5
    return a + 5 + r.random() * 10 + 1 + MOTOR


if __name__ == '__main__':
    N = 10000
    A = sorted(one(R)[0] for _ in range(N))
    B = sorted(event(R) for _ in range(N))
    C = sorted(reflex(R) for _ in range(N))
    m = lambda q: sum(q) / N
    J = {}
    for n, q in (('timer', A), ('event', B), ('reflex', C)):
        print(n, 'min %.0f mean %.0f 95%% %.0f max %.0f' % (q[0], m(q), q[int(0.95 * N)], q[-1]))
        J[n] = dict(min=q[0], mean=m(q), p95=q[int(0.95 * N)], max=q[-1], hist=[sum(1 for x in q if b <= x < b + 20) / N * 100 for b in range(60, 460, 20)])
    print('possible: timer 81..441, event 81..191, reflex 61..171')
    json.dump(J, open((ROOT + '/C6/C6_part1_latency_simulation.json'), 'w'))
