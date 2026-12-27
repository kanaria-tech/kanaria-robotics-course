"""Medians, ranges and tests of the trainings for the slides about masks (C3.5, C3.G20). Needs only NumPy.

    .venv/bin/python C3/C3_part1_masks_table.py [FILE]        calculates the summary again from the single results and compares it
                                                              FILE: another numbers.json, for example of a repeated experiment

The trainings are made by C3_part1_masks_training.py. This program trains nothing and changes nothing.
The tests compare pairs: the two trainings with the same start. If the two ways were equally good, each of the eight differences could
just as well have the other sign. So all 2^8 = 256 combinations of signs are counted (exact, two sides). Smallest possible: 2 / 256."""

import json, os, sys

import numpy as np

SEEDS = 8  # random starts
WEIGHT = 3  # of the cable, the best of 1, 3, 10, 30, 100 in the part "choose"
KINDS = dict(plain={}, weight=dict(w=WEIGHT), overlap=dict(dice=True))
GAINS = (1.0, 0.5, 0.25, 0.125)  # less light


def exact(a, b):
    """pairs with the same start: share of the 2^n combinations of signs with a mean difference at least as large as the real one"""
    from itertools import product

    d = np.array(a) - np.array(b)
    return float(np.mean([abs(np.mean(d * z)) >= abs(d.mean()) - 1e-12 for z in product((1, -1), repeat=len(d))]))


def table(RES):
    """the summary, from the single results"""
    S = {}

    def spread(q):
        q = [float(x) for x in q]
        return dict(all=[round(x, 3) for x in q], median=float(np.median(q)), low=min(q), high=max(q))

    g = lambda name, *way: [__import__('functools').reduce(lambda d, k: d[k], way, RES[f'{name}/{s}']) for s in range(SEEDS)]
    for kind in ('one', 'eight'):
        for n in (5, 20, 80, 320):
            S[f'rooms/{kind}/{n}'] = {t: spread(g(f'rooms/{kind}/{n}', t, 'floor', 'iou')) for t in ('same', 'new')}
    S['cross'] = dict(first=S['rooms/one/320']['new']['all'], second=[round(RES[f'cross/{s}']['new']['floor']['iou'], 3) for s in range(SEEDS)])
    S['tests rooms'] = {
        '20 of eight against 320 of one': exact(g('rooms/eight/20', 'new', 'floor', 'iou'), g('rooms/one/320', 'new', 'floor', 'iou')),
        '320 of eight against 80 of eight': exact(g('rooms/eight/320', 'new', 'floor', 'iou'), g('rooms/eight/80', 'new', 'floor', 'iou')),
        '80 of eight against 20 of eight': exact(g('rooms/eight/80', 'new', 'floor', 'iou'), g('rooms/eight/20', 'new', 'floor', 'iou')),
        '5 of five against 320 of one': exact(g('rooms/eight/5', 'new', 'floor', 'iou'), g('rooms/one/320', 'new', 'floor', 'iou')),
    }
    for kind in KINDS:
        for size in ('small', 'large'):
            k = f'weights/{kind}/{size}'
            S[k] = dict(pixels=spread(g(k, 'new', 'pixels')), floor=spread(g(k, 'new', 'floor', 'iou')), **{m: spread(g(k, 'new', 'cable', m)) for m in ('iou', 'found', 'right')})
    c = lambda k: g('weights/' + k, 'new', 'cable', 'iou')
    S['tests cable'] = {f'{a} against {b}': exact(c(a), c(b)) for a, b in (('plain/small', 'weight/small'), ('plain/small', 'overlap/small'), ('plain/small', 'plain/large'), ('weight/large', 'overlap/large'), ('overlap/small', 'overlap/large'), ('plain/large', 'overlap/large'))}
    S['tests floor'] = {'plain/small against overlap/large': exact(g('weights/plain/small', 'new', 'floor', 'iou'), g('weights/overlap/large', 'new', 'floor', 'iou'))}
    for a, n in (('eight rooms', 0), ('eight rooms', 5), ('eight rooms', 20), ('zero', 5), ('zero', 20)):
        S[f'own/{a}/{n}'] = {m: spread(g(f'own/{a}/{n}', 'home', m, 'iou')) for m in ('floor', 'cable')}
    S['tests pixels'] = {'plain/large against overlap/large': exact(g('weights/plain/large', 'new', 'pixels'), g('weights/overlap/large', 'new', 'pixels'))}
    S['tests own'] = {'0 against 5 more': exact(g('own/eight rooms/0', 'home', 'floor', 'iou'), g('own/eight rooms/5', 'home', 'floor', 'iou')), '5 more against 5 from zero': exact(g('own/eight rooms/5', 'home', 'floor', 'iou'), g('own/zero/5', 'home', 'floor', 'iou'))}
    for kind, size in (('plain', 'small'), ('weight', 'small'), ('weight', 'large'), ('overlap', 'large')):
        k = f'use/{kind}/{size}'
        S[k] = {t: dict(directions=RES[k + '/0'][t]['directions'], **{m: spread(g(k, t, m)) for m in ('median', 'too_far', 'too_short', 'p95')}) for t in ('thing', 'cable', 'near_thing', 'near_cable')}
        S[k]['pixels'] = spread(g(k, 'pixels'))
    u = lambda k, *way: g('use/' + k, *way)
    S['tests use'] = {f'plain/small against overlap/large, {t}, {m}': exact(u('plain/small', t, m), u('overlap/large', t, m)) for t, m in (('cable', 'too_far'), ('thing', 'too_far'), ('thing', 'too_short'))}
    S['directions'], S['examples'] = RES['directions'], RES['examples']
    for gain in GAINS:
        S[f'light/{gain}'] = spread(g(f'light/{gain}', 'home', 'floor', 'iou'))
    S['time'] = RES['time']['milliseconds_on_one_core']
    S['seconds'] = {z: float(np.median([RES[f'weights/weight/{z}/{s}']['seconds'] for s in range(SEEDS)])) for z in ('small', 'large')}
    S['shares'], S['weight by rule'] = RES['shares'], RES['weight by rule']
    return S


if __name__ == '__main__':
    f = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)) + '/C3_part1_masks_numbers.json'
    RES = json.load(open(f))
    S = json.loads(json.dumps(table(RES)))
    short = lambda b: (round(b['median'], 3), round(b['low'], 3), round(b['high'], 3)) if isinstance(b, dict) and 'median' in b and 'all' in b else {k: short(v) for k, v in b.items()} if isinstance(b, dict) else b
    [print(k, short(v)) for k, v in S.items() if k != 'examples']
    same = S == RES['summary']
    print('The summary follows from the', sum('/' in k for k in RES), 'single results:', same)
    sys.exit(not same)
