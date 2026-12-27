"""The exercise C4_1_museum_at_night without Webots, with its own program and its own tools.py: calculated beams instead of the laser of Webots.

    .venv/bin/python C4/C4_part1_exercise_without_webots.py            one round with every setting and the delivered random numbers
    .venv/bin/python C4/C4_part1_exercise_without_webots.py many 50    every setting with 50 different random numbers
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FOLDER = ROOT + '/webots_exercises/C4_1_museum_at_night/controllers/night_guard'
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4', FOLDER]
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import contextlib, io, math, types
from multiprocessing import get_context

import numpy as np
import C4_shared_slam_2d as SL
import tools

EXPERIMENTS = {
    '1': {},
    '2': dict(CLOSE_LOOP=False),
    '3': dict(MATCH=False, CLOSE_LOOP=False),
    '4': dict(MATCH=False),
    '5a': dict(VISITOR=True),
    '5b': dict(VISITOR=True, MISS=0.05),
    '6a': dict(MISS=1.5),
    '6b': dict(CELL=0.20),
}


class Guard(tools.Guard):
    """The robot of the exercise. It jumps from scan to scan, and its beams are calculated."""

    def __init__(self, cell, visitor, seed):
        self.prepare(cell, visitor, seed)

    def drive(self, way):
        if self.first:
            return super().drive(way)
        goal = self.i + int(round(way * 100))
        if goal >= len(self.path):
            return False
        self.time += 0.04 * math.ceil((goal - self.i) / 2)      # steps of 2 cm in 0.04 s, as in Webots
        self.i = goal
        self.slip()
        return True

    def laser(self):
        walls = tools.MUSEUM + (tools.ring(*self.walker(), 0.17) if self.visitor else [])
        angles = np.array([math.pi - 2 * math.pi * (i + 0.5) / 360 for i in range(0, 360, 3)])
        points = []
        for r, a in zip(SL.cast(self.path[self.i], angles, walls, 3.5), angles):
            if r == r:
                d = r + self.random.gauss(0, 0.03)
                points.append((d * math.cos(a), d * math.sin(a)))
        return points

    def show(self, *a):
        pass


def run(**values):
    """values: constants of the program. Returns the line of the result table."""
    results = {}

    class NoPanel:
        def use(self, program):
            assert set(values) <= set(program), 'the program has no such constant'
            program.update(values)

        def show(self, **news):
            pass

        def result(self, **line):
            results.update(line)

    sys.modules['panel_setup'] = types.ModuleType('panel_setup')
    sys.modules['panel_setup'].panel, sys.modules['panel_setup'].draw_map_on_panel = NoPanel(), lambda grid, cell: None
    tools.Guard, tools.save = Guard, lambda grid, cell: None
    exec(open(FOLDER + '/night_guard.py').read(), {'__name__': 'night_guard'})
    return results


def one(job):
    with contextlib.redirect_stdout(io.StringIO()):
        return job[0], job[1], run(SEED=job[1], **EXPERIMENTS[job[0]])


if __name__ == '__main__':
    if sys.argv[1:2] == ['many']:
        n = int(sys.argv[2])
        with get_context('fork').Pool(3) as pool:
            R = pool.map(one, [(k, s) for k in EXPERIMENTS for s in range(1001, 1001 + n)], chunksize=2)
        print(f'{n} rounds for every setting. The middle value, and the range of 90 percent of the rounds')
        for k in EXPERIMENTS:
            line = [r for name, _, r in R if name == k]
            print(f'{k:3}', '   '.join(f'{c}: {np.median(v):.1f} ({np.percentile(v, 5):.1f} to {np.percentile(v, 95):.1f}, worst {max(v):.1f})'
                                      for c in ('end', 'turned', 'average', 'walls', 'wrong') for v in [[r[c] for r in line]]),
                  f'  less than 10% of the wall squares are wrong in {sum(r["wrong"] < 10 for r in line)} rounds')
    else:
        for k, values in EXPERIMENTS.items():
            print('##', k, values)
            run(**values)
