"""How much of the exercise D1_1_clear_the_table is luck? The functions of the exercise itself (find.py and tools.py), run without
Webots on the depth picture of the exercise, thousands of times.
python3 D1/D1_part1_webots_luck.py --picture    takes the depth picture from Webots once, writes intermediate/D1_1_depth.json
python3 D1/D1_part1_webots_luck.py              all calculations, writes D1_part1_webots_luck.json (about 5 minutes)
The arm is replaced by the rule of tools.touch(). D1_part1_webots_measurements.json has the runs in Webots for comparison."""

import json, os, random, sys, types
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = ROOT + '/webots_exercises/D1_1_clear_the_table/controllers/find'
PICTURE, OUT = ROOT + '/D1/intermediate/D1_1_depth.json', ROOT + '/D1/D1_part1_webots_luck.json'


def take_picture():
    sys.path[:0] = [ROOT + '/tools']
    from run_exercise import Run

    def prepare(folder):
        p = folder / 'controllers' / 'find' / 'tools.py'
        t, a = p.read_text(), '        self.depth.disable()\n'
        assert t.count(a) == 1
        p.write_text(t.replace(a, a + f"        import json\n        json.dump([self.depth.getWidth(), self.depth.getHeight(), self.depth.getFov(), list(picture)], open({PICTURE!r}, 'w'))\n        print('picture saved')\n"))

    with Run('D1_1_clear_the_table', prepare=prepare) as r:
        if not r.wait('picture saved', 90):
            sys.exit(r.output())


def program():
    """The constants and functions of find.py, without the part that moves the robot."""
    class Panel:
        use = show = draw = result = lambda *a, **k: None
    sys.modules['controller'] = types.SimpleNamespace(Supervisor=None, Robot=None)
    sys.modules['panel_setup'] = types.SimpleNamespace(panel=Panel())
    sys.path.insert(0, HERE)
    text = open(HERE + '/find.py', encoding='utf-8').read().split('robot = Robot3D(')[0]
    g = {}
    exec(compile(text, 'find.py', 'exec'), g)
    return g


def things_places():
    """The places of the seven things, from the world file."""
    import re
    w = open(ROOT + '/webots_exercises/D1_1_clear_the_table/worlds/clear_the_table.wbt', encoding='utf-8').read()
    return {n: tuple(map(float, re.search(rf'DEF {n} Solid {{ translation (\S+) (\S+) (\S+)', w).groups())) for n in ('CARTON', 'CAN', 'BALL', 'SUGAR', 'CUBE_A', 'CUBE_B', 'CARD')}


def clear(g, picture, noise=7, refit=False, touch=None, **values):
    """One run: which things are in the box? Returns (number, groups, list of (thing, mm, why lost))"""
    import tools
    g.update(dict(GAP=0.015, TOLERANCE=0.010, TOP=None, TRIES=50, TILT_ERROR=0.0, SEED=1, SMALLEST=25), **values)
    random.seed(g['SEED'])
    points = list(tools.Robot3D.cloud(picture[3], *picture[:3], g['TILT_ERROR'], noise))
    height = g['find_table'](points)
    if refit:
        height = refit(points, height)
    groups = g['group']([p for p in points if height(p) > g['TOLERANCE']])
    places, log = things_places(), []
    for one in groups:
        x, y = (touch or g['where_to_touch'])(one)
        x, y, top = max(-0.4, min(0.4, x)), max(-0.25, min(0.25, y)), max(-0.05, min(0.2, max(height(p) for p in one)))      # as in Robot3D.pick
        name, node, mm, lost = tools.touch(x, y, top, places)
        log.append((name, mm, lost))
        if not lost:
            del places[node]
    return 7 - len(places), len(groups), log


BEST = dict(GAP=0.008, TOLERANCE=0.003, TOP=0.006)
if __name__ == '__main__':
    if '--picture' in sys.argv:
        take_picture()
        sys.exit()
    g, picture, J = program(), json.load(open(PICTURE)), {}
    for name, v in dict(delivered={}, gap8=dict(GAP=.008), gap5=dict(GAP=.005), gap30=dict(GAP=.03), tol3=dict(GAP=.008, TOLERANCE=.003), tol1=dict(GAP=.008, TOLERANCE=.001),
                        top_only=dict(TOP=.006), best=BEST, **{f'tilt{t}': dict(BEST, TILT_ERROR=t) for t in (.5, 1, 1.5, 2, 3, -1, -2, -3)}).items():
        J[name] = clear(g, picture, **v)
        print(name, J[name], flush=True)
        J[name + ', 100 other noises'] = Counter(clear(g, picture, noise=100 + k, **{**v, 'SEED': k})[0] for k in range(100))
        print('    100 runs with other noise and other guesses:', dict(J[name + ', 100 other noises']), flush=True)
    second = lambda points, height: tools.plane_near([p for p in points if abs(height(p)) < g['TOLERANCE']])      # the last experiment
    import tools
    for words, v, fit in (('tolerance 3 mm', BEST, False), ('tolerance 3 mm, second step', BEST, second), ('tolerance 2 mm', BEST | dict(TOLERANCE=.002), False)):
        for n in (1, 3, 10, 50, 200):
            c = [clear(g, picture, refit=fit, **v | dict(TRIES=n, SEED=k))[0] for k in range(1, 1001)]
            J[f'{words}, {n} guesses'] = dict(first_ten=c[:10], all_seven_of_1000=c.count(7), counts=Counter(c))
            print(words, n, c[:10], 'all seven in', c.count(7), 'of 1000 runs', dict(Counter(c)), flush=True)
    for tol in (.001, .002, .003, .004):
        c = [clear(g, picture, noise=100 + k, GAP=.008, TOLERANCE=tol, SEED=k)[0] for k in range(200)]
        J[f'all points, tolerance {1000 * tol:g} mm, 200 other noises'] = Counter(c)
        print('all points, tolerance', tol, 'other noise', dict(Counter(c)), flush=True)
    json.dump(J, open(OUT, 'w'), indent=1)
