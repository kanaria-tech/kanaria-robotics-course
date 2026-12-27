"""The weeding robot on many beds that the network has never seen. One bed is only one sample: here we see how much chance is in it.
   source/.venv/bin/python E5/E5_many_beds.py        (some minutes)   ->  E5_many_beds.json
Uses the program of the exercise with the stand-in for Webots (E5_fake_webots). Nothing is written into the exercise.
Beds 11 to 16 are the six beds of the training. Beds 101 to 130 are new."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5', ROOT + '/E5/E5_fake_webots']
sys.dont_write_bytecode = True
import start
import contextlib, io, json, shutil, tempfile
from math import exp, hypot, log
from multiprocessing import Pool

import numpy as np

TMP = os.environ.get('E5_BEDS') or tempfile.mkdtemp(prefix='E5_beds_')
os.environ['E5_BEDS'] = TMP
os.makedirs(TMP + '/worlds', exist_ok=True)
os.makedirs(TMP + '/controllers/weeder', exist_ok=True)
EX = ROOT + '/webots_exercises/E5_which_weed/controllers/weeder/'
shutil.copy(EX + 'tools.py', TMP + '/controllers/weeder/tools.py')
sys.path.insert(0, TMP + '/controllers/weeder')
import E5_make_webots_world as M
import controller as K
import tools

M.D = TMP + '/'
_find = tools.Bed.find_plants


def find(s):  # size and colour as the camera of Webots gives them (E5_camera_calibration.py)
    o = _find(s)
    for q in o:
        q['size'], q['colour'] = 1.0853 * q['size'] + 0.357, 0.8542 * q['colour'] + 0.1138
    return o


tools.Bed.find_plants = find


def drive(seed, young, rows, cuts):
    """one drive without liquid: every plant with its looks. Then the liquid for each threshold is calculated from the same looks."""
    name = f"{'y' if young else 'm'}{seed}"
    P = M.field(seed, young)
    M.world(name, name, P, 'x')
    K.WORLD = TMP + f'/worlds/{name}.wbt'
    b = tools.Bed(0.5, 10, rows, 10, 60, 0.5)
    b.draw = lambda: None
    order = []
    while b.step():
        if b.new_picture():
            for s in b.find_plants():
                b.remember(s, b.network(s))
        for q in b.under_the_nozzles(0.15):
            order.append((b.time, q))
    truth = b.truth
    kind = lambda t: t['n'][0] == 'W'
    looks, plants = [], []
    for q in b.plants:
        t = min(truth, key=lambda t: hypot(t['x'] - q.x, t['y'] - q.y))
        if hypot(t['x'] - q.x, t['y'] - q.y) < 0.05:
            looks += [(kind(t), s) for s in q.scores]
            plants.append((kind(t), q.p))
    res = {}
    for cut in cuts:
        for t in truth:
            t.pop('dead', None)
        ml = shots = 0
        rnd = __import__('random').Random(3)
        for time, q in order:
            if q.p > cut:
                shots += 1
                n = int((q.y + 0.60) // 0.10)
                t0 = time + tools.VALVE + rnd.gauss(0, 0.012)
                x0 = -1.2 + 0.5 * t0 + tools.BAR
                a, c, y = x0 - 0.02, x0 + 0.5 * tools.OPEN + 0.02, -0.60 + n * 0.10
                ml += (c - a) * 0.10 * 100
                for t in truth:
                    if tools.Bed.hits((a, c, y, y + 0.10), t):
                        t['dead'] = True
        m = sum(1 for t in truth if kind(t) and not t.get('dead'))
        k = sum(1 for t in truth if not kind(t) and t.get('dead'))
        res[round(cut, 2)] = (m, k, shots, ml)
    os.remove(K.WORLD)
    return seed, looks, plants, res


def job(a):
    return drive(*a)


if __name__ == '__main__':
    cuts = [round(0.02 * i, 2) for i in range(51)] + [0.87, 0.95]
    train, test = range(11, 17), range(101, 131)
    with Pool(6) as pool:
        A = pool.map(job, [(s, False, False, cuts) for s in train])
        B = pool.map(job, [(s, False, False, cuts) for s in test])
        R = pool.map(job, [(s, False, True, cuts) for s in test])
        Y = pool.map(job, [(s, True, False, cuts) for s in test])
        YR = pool.map(job, [(s, True, True, cuts) for s in test])
    out = {}
    cost = lambda r, k=60: 10 * r[0] + k * r[1]
    for name, S in (('train', A), ('new', B), ('new_rows', R), ('young', Y), ('young_rows', YR)):
        L = [x for s in S for x in s[1]]
        Pl = [x for s in S for x in s[2]]
        acc = lambda q: float(np.mean([w == (p > 0.5) for w, p in q]))
        o = out[name] = dict(beds=len(S), looks=len(L), plants=len(Pl), acc_look=acc(L), acc_plant=acc(Pl))
        for kill in (60, 2):
            mean = {c: float(np.mean([cost(s[3][c], kill) for s in S])) for c in cuts}
            best = min(mean, key=mean.get)
            o[f'mean_{kill}'] = mean
            o[f'best_{kill}'] = [best, mean[best]]
            o[f'own_{kill}'] = [min(cuts, key=lambda c: cost(s[3][c], kill)) for s in S]
        for c in (0.5, 0.86, 0.87):
            v = [cost(s[3][c]) for s in S]
            o[f'at_{c}'] = dict(mean=float(np.mean(v)), sd=float(np.std(v, ddof=1)), lo=min(v), hi=max(v), missed=float(np.mean([s[3][c][0] for s in S])), killed=float(np.mean([s[3][c][1] for s in S])),
                                shots=[s[3][c][2] for s in S], costs=v, worse_than_nothing=sum(q > 600 for q in v))
        # calibration: how often is it a weed if the network says p?
        for what, Q in (('look', L), ('plant', Pl)):
            b = []
            for i in range(10):
                q = [w for w, p in Q if 0.1 * i <= p < 0.1 * (i + 1) + (i == 9)]
                pp = [p for w, p in Q if 0.1 * i <= p < 0.1 * (i + 1) + (i == 9)]
                b.append([len(q), float(np.mean(pp)) if q else None, float(np.mean(q)) if q else None])
            o['bins_' + what] = b
        print(name, 'looks', len(L), 'plants', len(Pl), 'accuracy per look %.3f per plant %.3f' % (o['acc_look'], o['acc_plant']))
        print('   best threshold, lettuce', o['best_60'], ' cheap crop', o['best_2'], ' at 0.5:', {k: v for k, v in o['at_0.5'].items() if k != 'shots'}, ' at 0.86:', {k: v for k, v in o['at_0.86'].items() if k != 'shots'})
        print('   shots at 0.87:', min(o['at_0.87']['shots']), 'to', max(o['at_0.87']['shots']), ' calibration of plants', [(n, p and round(p, 2), w and round(w, 2)) for n, p, w in o['bins_plant']])
    out['scores_new'] = [[int(w), round(p, 3)] for s in B for w, p in s[2]]
    json.dump(out, open(ROOT + '/E5/E5_many_beds.json', 'w'))
