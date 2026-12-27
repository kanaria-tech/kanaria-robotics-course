"""The exercise E7_help_at_the_elbow without Webots: the same people and the same sleeve, with a few lines instead of the physics
of Webots. Fast enough for thousands of people. All other scripts of E7 use it.     .venv/bin/python E7/E7_model.py"""
import os
import random
import statistics
import sys
from math import degrees, radians, sin, sqrt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/webots_exercises/E7_help_at_the_elbow/controllers/sleeve']
from device import Device
from people import *
from tools import Sums

DT = 0.004


def rule(listen):
    if listen == 'muscle':
        return lambda d, s: s / (1 - s) * d.muscle
    if listen == 'movement':
        return lambda d, s: s * d.heavy if d.speed > 10 else 0.0
    return lambda d, s: s * d.heavy


def as_needed(share, missing):
    """next_share() of sleeve.py with AS_NEEDED"""
    return min(0.85, 0.85 * share + 0.02 * max(0.0, missing - 10)) if share > 0 else share


def lift(person, side=0, seed=1, sleeve=True, listen='muscle', help_=0.5, late=0.0, fitted=False, needed=False, battery=12, keep=False, own=None, after=None):
    """twelve lifts of one arm -> dict with the numbers of the report. The sums are the ones of the exercise (class Sums in tools.py)."""
    arm = Arm(person, side, sleeve, seed, DT)
    dev = Device(help_, late, fitted, person, battery, DT) if sleeve else None
    f, after = own or rule(listen), after or (as_needed if needed else None)
    q, w, h, log, miss, off, add = LOW, 0.0, 0.0, [], [], [0.0, 0], Sums(DT)
    shares, tops, pick = [help_], [], []
    while True:
        n = arm.lift
        m = arm.step(q, w)
        if arm.lift > n:
            pick.append(degrees(q))                       # where the hand is when the lift begins
        if arm.news:
            miss.append(off[0] / off[1])
            tops.append(degrees(arm.top))
            off = [0.0, 0]
            if dev:
                if after:
                    dev.share = max(0.0, min(0.95, after(dev.share, max(0.0, degrees(HIGH - arm.top)))))
                shares.append(dev.share)
        if arm.done:
            add.torques(arm, 0.0, 0.0, 0.0)
            break
        h = dev.step(arm, q, w, f) if dev else 0.0
        add.torques(arm, m, h, h / CUFF)
        g, j = arm.load()
        w += DT * (m + h - g * sin(q) - (TISSUE + (DRAG if sleeve else 0)) * w) / j
        old, q = q, q + DT * w
        if q < LOW:
            q, w = LOW, max(0.0, w)
        if q > STOP:
            q, w = STOP, min(0.0, w)
        add.turned(arm, m, h, q - old)
        if arm.phase in ('up', 'top'):
            off[0] += degrees(abs(arm.plan - q))
            off[1] += 1
        if keep:
            log.append((arm.t, degrees(q), degrees(arm.plan), m, h, arm.box, dev.muscle if dev else 0.0, arm.lift, arm.phase, degrees(w)))
    count = arm.marks.count
    return dict(effort=add.effort(), per=add.lifts, miss=miss, last=miss[-1], cuff=add.cuff, own=add.part(), boxes=arm.boxes, high=count('high'), low=count('low'), none=count('none'),
                marks=arm.marks, tops=tops, pick=pick, tired=100 * arm.tired, battery=add.joule / LIFTS, log=log, shares=shares, seconds=arm.t, expects=arm.expects, holds=arm.holds)


def both(person, seed=1, **k):
    """The same person with the sleeve on one arm and nothing on the other. Both arms are equal, so the difference is the effect of the sleeve."""
    s = 1 if person.coin else 0
    a, b = lift(person, 1 - s, seed, sleeve=False), lift(person, s, seed, **k)
    return dict(b, bare=a['effort'], change=100 * (b['effort'] / a['effort'] - 1), bare_run=a)


def people(group, n=12, strength=45.0):
    r = random.Random(group)
    return [Person(strength, r) for _ in range(n)]


if __name__ == '__main__':
    def show(name, r):
        print(f"{name:34s} change {r['change']:+4.0f}%  effort {r['effort']:.2f} of {r['bare']:.2f}  own {r['own'] or 0:3.0f}%  off {r['miss'][0]:4.1f} -> {r['last']:4.1f} deg  boxes {r['boxes']:2d} high {r['high']} low {r['low']} none {r['none']}  "
              f"opens at {r['tops'][-1]:.0f}  cuff {r['cuff']:2.0f} N  battery {r['battery']:4.1f} J  tired {r['tired']:.1f}/{r['bare_run']['tired']:.1f}")
    p = Person()
    print('average person, twelve lifts in', round(lift(p)['seconds'], 1), 's; weight at the horizontal', round(weight(BOX, 0), 2), 'Nm, with the sleeve', round(weight(BOX, SLEEVE), 2))
    for h in (0.0, 0.2, 0.35, 0.5, 0.65, 0.75, 0.8, 0.85, 0.9): show(f'muscle, help {h}', both(p, help_=h))
    for d in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6): show(f'muscle, late {d}', both(p, late=d))
    for l in ('movement', 'spring'):
        for h in (0.2, 0.35, 0.5, 0.75): show(f'{l}, help {h}', both(p, listen=l, help_=h))
    show('movement .5 late .2', both(p, listen='movement', late=.2))
    for h in (0.35, 0.5, 0.75): show(f'battery empty after 11, help {h}', both(p, help_=h, battery=11))
    for st in (8, 9, 10, 11, 12):
        w = Person(st)
        a = lift(w, sleeve=False)
        print('strength', st, 'bare: boxes', a['boxes'], 'tired', round(a['tired']), 'last', round(a['last']))
        for n in (False, True):
            r = both(w, help_=0.7, needed=n)
            show(f'   help 0.7, as needed {n}', r)
            print('      shares', [round(x, 2) for x in r['shares']])
