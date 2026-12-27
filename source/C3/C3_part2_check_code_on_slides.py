"""Runs the programs of the slides and of the book chapter of C3, part 2, and calculates the answers of "Check yourself" again.
python3 C3/C3_part2_check_code_on_slides.py"""

import contextlib, io, os, re, sys
from math import sqrt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import numpy as np
from scipy.stats import chi2

read = lambda f: open(f, encoding='utf8').read()
slides = sum((re.findall(r'D\.code\(\s*s,\s*`(.*?)`', read(f'{ROOT}/C3/C3_part2_deck_slides_{x}.js'), re.S) for x in ('a', 'b', 'c', 'one_thing', 'one_thing_deeper')), [])
CHAPTER = ROOT + '/../book/chapters/C3_2.tex'
book = re.findall(r'\\begin\{lstlisting\}(?:\[[^\]]*\])?\n(.*?)\\end\{lstlisting\}', read(CHAPTER), re.S)


def run(code, **known):
    """runs one program; gives its variables and what it printed"""
    names, out = {'np': np, **known}, io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(code, names)
    names['OUT'] = ' '.join(out.getvalue().split())
    return names


def cart(r, steps=100, dt=0.1, q=1.0, noise=0.05):
    """a cart that follows exactly the model of the filter: places, speeds, measured places"""
    x, v, X, V = 0.0, 0.0, [], []
    for _ in range(steps):
        a = r.normal(0, q)
        x, v = x + v * dt + a * dt**2 / 2, v + a * dt
        X.append(x), V.append(v)
    return np.array(X), np.array(V), np.array(X) + r.normal(0, noise, steps)


def check(name, codes):
    print('=====', name, len(codes), 'programs')

    def pick(word):
        c = next((c for c in codes if word in c), None)
        if c is None:
            print('   not here:', word)
        return c

    if c := pick('np.roll'):
        print('list of places     ', run(c)['OUT'])
    if c := pick('MOVE, SENSE'):
        print('Kalman, eight lines', run(c)['OUT'])
    if c := pick('surprise = measured - expected\nif'):
        f = {}
        exec('def gate(measured, expected, S, x, P):\n' + ''.join('    ' + z + '\n' for z in c.splitlines()) + '    return "correct"', f)
        print('gate               ', f['gate'](2.9, 0, 1.0, 'x', 'P'), f['gate'](3.1, 0, 1.0, 'x', 'P'))
    if c := pick('def look(x, door)'):
        print('particle filter    ', run(c)['OUT'])
        E = [float(run(c.replace('default_rng(0)', f'default_rng({k})'))['OUT']) for k in range(1000)]
        print('   1000 other seeds: mean %.3f, spread %.3f' % (np.mean(E), np.std(E)))
    if c := pick('distance = [[0.9'):
        n = run(c)
        print('assignment         ', n['person'], n['circle'])
    if c := pick('def step(x, P, z)'):
        r = np.random.default_rng(0)
        E = []
        for _ in range(300):
            X, V, Z = cart(r)
            log = []
            names = {'np': np, 'measured': Z, 'log': log}
            exec(c.rstrip() + '\n    log.append(x)', names)
            G = np.array(log)
            E.append([np.mean((G[:, 0] - X) ** 2), np.mean((G[:, 1] - V) ** 2)])
        print('cart, 300 drives    place %.1f cm, speed %.2f m/s' % (100 * sqrt(np.mean(E, 0)[0]), sqrt(np.mean(E, 0)[1])))
        tables = names
    if c := pick('def unscented'):
        n = run(c)
        print('unscented          ', n['OUT'])
        m, C = n['unscented'](lambda p: p[0], n['x'], n['P'], 1.0)  # a sensor that measures one number
        print('   one number        middle', m.round(4), 'variance', C.round(4).tolist(), '(expected 4.0, 0.01)')
    if (c := pick('chi2.ppf')) and 'tables' in locals():
        for text, scale in (('right numbers', 1), ('sensor noise / 3', 1 / 9)):
            r, alarm = np.random.default_rng(1), 0
            for _ in range(500):
                known = {k: tables[k] for k in 'FHQ'} | {'R': tables['R'] * scale, 'x': np.zeros(2), 'P': np.eye(2), 'measured': cart(r)[2]}
                alarm += bool(run(c, **known)['OUT'])
            print(f'NIS test, {text}: alarm in {alarm / 5:.1f}% of 500 runs')
    if c := pick('def draw(w, r)'):
        n = run(c)
        print('drawing             new crowd: mean %.2f, sigma %.2f (expected 4.00, 0.50)' % (n['x'].mean(), n['x'].std()), end='; ')
        k = n['draw'](np.full(1000, 1 / 1000), np.random.default_rng(3))
        i = np.random.default_rng(3).choice(1000, 1000)
        print('equal weights:', len(set(k)), 'different; independent:', len(set(i)))
    if c := pick('GATE = 1.0'):
        print('assignment, gate   ', run(c)['OUT'])
    if c := pick('small = picture[10:18, 5:13]'):
        print('one thing          ', run(c)['OUT'])
        print('   post 36:60, 0.2 ', ' '.join(run(c.replace('36:48', '36:60').replace('s > 0.6', 's > 0.2'))['OUT'].split()[36:42]), '(the pattern is at column 47, hidden)')
    if c := pick('import gtsam'):
        n = run(c)
        print('GTSAM               corners', [(round(p.x(), 2) + 0.0, round(p.y(), 2) + 0.0) for p in (n['result'].atPose2(i) for i in range(5))])
        print('                    wheels ', [(round(p.x(), 2) + 0.0, round(p.y(), 2) + 0.0) for p in (n['guess'].atPose2(i) for i in range(5))], end=' ')
        print('error %.2f -> %.2f' % (n['graph'].error(n['guess']), n['graph'].error(n['result'])))
    if c := pick('ekf_filter_node'):
        p = {k: eval(re.sub(r'#.*', '', v).replace('false', '0').replace('true', '1')) for k, v in re.findall(r'(\w+_config):\s*(\[.*?\])', c, re.S)}
        print('settings file       wheels', [i for i, v in enumerate(p['odom0_config']) if v], 'inertial', [i for i, v in enumerate(p['imu0_config']) if v], '(6 7 = vx vy, 11 = turning speed)')
    if c := pick('USE_BEACONS'):
        E = [re.sub(r'\s*#.*', '', z).strip() for z in read(f'{ROOT}/webots_exercises/C3_2_how_sure/controllers/estimate/estimate.py').splitlines()]
        print('exercise            lines that are not in estimate.py:', [z for z in c.splitlines() if (t := re.sub(r'\s*#.*', '', z).strip()) and t != '...' and t not in E])


check('slides', slides)
check('book', book)

print('===== check yourself')
print('1: %.0f cm, %.0f cm' % (sqrt(400) * 0.5, 400 * 0.5))
print('2: %.0f%%' % (100 * 0.9 * 0.1 / (0.9 * 0.1 + 0.3 * 0.9)))
K = 0.3**2 / (0.3**2 + 0.1**2)
print('3: K %.2f, place %.2f m, width %.1f cm' % (K, 5 + K * 0.4, 100 * sqrt((1 - K) * 0.3**2)))
x = np.linalg.lstsq(np.array([[1, 0], [-1, 1], [0, 1.0]]), np.array([2, 2, 4.6]), rcond=None)[0]
print('springs: places', x.round(2))
a, b = np.array([2.0, 8, 5]), [7, 7, 4, 10, 7, 4, 4, 1]
for i in range(6):  # C3.10, compare two small pictures by hand
    p = np.array(b[i : i + 3], float)
    u, v = a - a.mean(), p - p.mean()
    print('   place', i + 1, 'difference %.0f, minus the average' % np.abs(a - p).sum(), v, 'sum of the products %.0f, score %.2f' % ((u * v).sum(), (u * v).sum() / sqrt((u * u).sum() * (v * v).sum())))
g = np.random.default_rng(0).normal(size=1000000) ** 2
print('average of NIS after a gate of 3 sigma %.2f, of 2 sigma %.2f; chi-square limits' % (g[g < 9].mean(), g[g < 4].mean()), [round(float(chi2.ppf(p, k)), 2) for k in (1, 2, 3) for p in (0.95, 0.99)])
