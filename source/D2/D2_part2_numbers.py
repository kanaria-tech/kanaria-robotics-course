"""Every number on the slides of lecture D2, part 2, calculated again or read from the measurements.
Writes D2_part2_numbers.json, which the deck script and the book pictures read.

    python3 D2/D2_part2_numbers.py

The measurements themselves: D2_part2_webots_measurements.py (settings of the exercise), D2_part2_webots_copies.py (many copies),
D2_part2_pieces_of_movement.py, D2_part2_average_against_diffusion.py, D2_part2_which_demonstrations.py, D2_part2_deeper_numbers.py."""

import json, math, os, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np
from scipy import stats

J = lambda name: json.load(open(f'D2/D2_part2_{name}.json'))
N = {}
r1 = lambda v: round(float(v), 1)
spread = lambda v: dict(mean=r1(np.mean(v)), lo=r1(min(v)), hi=r1(max(v)), n=len(v))


def wilson(k, n, z=1.96):
    p = k / n
    m, h = p + z * z / (2 * n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [100 * (m - h) / (1 + z * z / n), 100 * (m + h) / (1 + z * z / n)]


def head(t):
    print('\n== ' + t)


head('D2.3 small mistakes multiply, 20 decisions per second')
for p in (0.99, 0.999):
    print(p, {f'{n} steps': round(p**n, 3) for n in (10, 20, 100, 200)})

head('D2.3 the settings of the exercise in Webots: ten times 100 exams with other pushes')
M = J('webots_measurements')
g = defaultdict(dict)
for k, v in M.items():
    name, trials, seed = k.split('/')
    g[name, int(trials)][int(seed)] = v
N['settings'] = {}
for (name, trials), v in sorted(g.items()):
    good = [v[s][0] for s in sorted(v)]
    q = dict(spread(good), pictures=v[min(v)][1], seed1=v[1][0], all=good)
    N['settings'][f'{name}/{trials}'] = q
    print(f'{name:14s} {trials:3d} exams, {len(v):2d} seeds: seed 1 {q["seed1"]}, mean {q["mean"]}, {q["lo"]} to {q["hi"]}, pictures {q["pictures"]}')
print('the twenty tests with 10 exams together:', sum(N['settings']['standard/10']['all']), 'of 200')

if os.path.exists('D2/D2_part2_webots_copies.json'):
    head('D2.3 many copies in Webots, each one has watched its own lap')
    C = J('webots_copies')
    sets = defaultdict(dict)
    for k, v in C.items():
        name, seed = k.split('/')
        sets[name][int(seed)] = v
    N['copies'] = {}
    for name, v in sets.items():
        if name.startswith('teacher'):
            far = np.sum([w[0][2] for w in v.values()], axis=0)
            N.setdefault('teacher', {})['disturbed' if name.endswith('wobble') else 'calm'] = [r1(100 * f / far.sum()) for f in far]
            print(name, len(v), 'laps, distance classes of 2 cm:', [r1(100 * f / far.sum()) for f in far])
            continue
        for q in range(len(next(iter(v.values())))):
            rate = [100 * sum(e == 200 for e in v[s][q][1]) / len(v[s][q][1]) for s in sorted(v)]
            ends = np.concatenate([v[s][q][1] for s in v])
            far = np.sum([v[s][q][2] for s in v], axis=0)
            alive = [round(float(100 * np.mean((ends > 20 * t) | (ends == 200))), 2) for t in range(11)]  # still on the road after t seconds
            n = len(v[min(v)][q][1])
            d = dict(spread(rate), exams=n, all=sorted(rate), alive=alive, far=[r1(100 * f / far.sum()) for f in far], pictures=round(float(np.mean([v[s][q][0] for s in v]))))
            m = np.mean(rate) / 100
            var = np.var(rate, ddof=1) / 1e4
            test = m * (1 - m) / n  # what the few tests alone would give
            d['sd'] = r1(100 * var**0.5)
            d['sd_tests'] = r1(100 * test**0.5)
            d['sd_copies'] = r1(100 * max(0, (var - test) * n / (n - 1)) ** 0.5)
            d['median'] = r1(np.median(rate))
            N['copies'][f'{name}/{q}'] = d
            print(f'{name} round {q}: {d["n"]} copies with {n} exams: mean {d["mean"]}, median {d["median"]}, {d["lo"]} to {d["hi"]}; sd {d["sd"]}, from the tests {d["sd_tests"]}, between copies {d["sd_copies"]}; pictures {d["pictures"]}')
            print('    still on the road after 0 to 10 s:', alive, ' distance classes of 2 cm:', d['far'])
            if name == 'lap':
                print('    beyond 6 cm:', r1(sum(d['far'][3:])), 'within 2 cm:', d['far'][0], ' copies below 50:', sum(x < 50 for x in rate), ' above 90:', sum(x > 90 for x in rate))

head('D2.3 where is the teacher during one lap? (own simulation of the same road)')
from D2_part2_winding_road import demo

for name, noise in (('calm', 0.0), ('disturbed', 0.5)):
    d = np.concatenate([demo(s, 448, noise)[0][:, 3] for s in range(1, 51)])
    h = np.histogram(np.minimum(d, 0.239), bins=12, range=(0, 0.24))[0]
    N['teacher_' + name] = [r1(100 * v / h.sum()) for v in h]
    print(name, N['teacher_' + name], 'largest distance', r1(100 * d.max()), 'cm')

N.setdefault('teacher', dict(calm=N['teacher_calm'], disturbed=N['teacher_disturbed']))

head('D2.4 left or right: the squared error')
for a in (0.0, 0.6):
    print('answer', a, [round((a - t) ** 2, 2) for t in (-0.6, 0.6)], 'average', round(np.mean([(a - t) ** 2 for t in (-0.6, 0.6)]), 2))
T = J('average_against_diffusion')
N['tree'] = dict(average=spread(T['average']), diffusion=spread(T['all50']), left=spread(T['left']), left_data=spread(T['left_data']), few={k: spread(v['hits']) for k, v in T['few'].items()}, average_all=sorted(T['average']))
for k in ('average', 'diffusion', 'left', 'left_data'):
    print(k, N['tree'][k])
print('fewer steps', {k: (v['mean'], v['lo'], v['hi']) for k, v in N['tree']['few'].items()})

head('D2.4 pieces of movement (own simulation, 50 copies)')
Q = J('pieces_of_movement')
N['pieces'] = {k: {n: spread(v) for n, v in q.items()} for k, q in dict(push={n: v['push'] for n, v in Q['road'].items()}, calm={n: v['calm'] for n, v in Q['road'].items()}, pause=Q['pause']).items()}
for k, q in N['pieces'].items():
    print(k, {f'{int(n) * 0.05:.2f} s': (v['mean'], v['lo'], v['hi']) for n, v in q.items()})
print('distance during half a second at 0.6 m/s:', 0.5 * 0.6, 'm')

head('D2.5 one recording of ten seconds')
print('moments', 10 * 50, 'pictures', 500 * 4, 'GB', 2000 * 640 * 480 * 3 / 1e9, 'angles', 500 * 14, 'numbers,', 500 * 14 * 4 / 1000, 'kB', 'ratio', round(2000 * 640 * 480 * 3 / (500 * 14 * 4)))
W = J('which_demonstrations')
N['places'] = {k: spread(v) for k, v in W['R'].items()}
print({k: (v['mean'], v['lo'], v['hi']) for k, v in N['places'].items()}, 'repetitions', W['runs'])
print('the maps:', {k: r1(v['share']) for k, v in W['M'].items()})
print('seconds per recording: AgiBot', r1(2976.4 * 3600 / 1003672), 'DROID', r1(350 * 3600 / 76000), 'RoboMIND', r1(305.5 * 3600 / 107000), '; years of one person for 2,976 h:', round(2976.4 / 1700, 2))
print('our lap: 448 pairs,', 448 / 20, 's, size as numbers of 4 bytes:', 448 * 17 * 4 / 1000, 'kB')

head('D2.9 a robot with 70%, ten tests')
b = stats.binom(10, 0.7)
print('9 or 10:', r1(100 * (1 - b.cdf(8))), ' 5 or fewer:', r1(100 * b.cdf(5)), ' 6 to 8:', r1(100 * (b.cdf(8) - b.cdf(5))))
print('p = 0.5: 8 or more of 10:', r1(100 * (1 - stats.binom(10, 0.5).cdf(7))))
for k, n in ((8, 10), (16, 20), (40, 50), (80, 100), (400, 500), (10, 10), (28, 40), (19, 20), (115, 200), (7, 10), (6, 10), (37, 40), (35, 40), (54, 100)):
    lo, hi = wilson(k, n)
    print(f'{k} of {n}: {lo:.1f} to {hi:.1f}, width {hi - lo:.1f}')
print('no failure in 10: failure rate up to', r1(100 * (1 - 0.05 ** (1 / 10))), '%; rule of three', 30, '; in 60:', r1(100 * (1 - 0.05 ** (1 / 60))), 'rule', 5)
f = lambda a, b, n: stats.fisher_exact([[a, n - a], [b, n - b]])[1]
print('Fisher 6:8 of 10', round(f(6, 8, 10), 3), ' 12:16 of 20', round(f(12, 16, 20), 3), ' 30:40 of 50', round(f(30, 40, 50), 3), ' 60:80 of 100', round(f(60, 80, 100), 4), ' 35:37 of 40', round(f(35, 37, 40), 2), ' 1:16 of 40', f'{f(1, 16, 40):.1e}')
D = J('deeper_numbers')
print('tests for each robot (Fisher, 80%):', D['needed'], 'power', D['power10'], D['power100'])
N['deeper'] = D

# the difference with a 95% range (Newcombe, from two Wilson ranges)
def newcombe(a, n, b, m):
    p, q = a / n, b / m
    l1, u1 = (v / 100 for v in wilson(a, n))
    l2, u2 = (v / 100 for v in wilson(b, m))
    d = p - q
    return [r1(100 * v) for v in (d, d - math.sqrt((p - l1) ** 2 + (u2 - q) ** 2), d + math.sqrt((u1 - p) ** 2 + (q - l2) ** 2))]


for a, n, b, m in ((8, 10, 6, 10), (80, 100, 60, 100), (37, 40, 35, 40)):
    print(f'{a} of {n} minus {b} of {m}: difference and range', newcombe(a, n, b, m))

json.dump(N, open('D2/D2_part2_numbers.json', 'w'), indent=1)
