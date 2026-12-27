"""The exercise C4_2_long_corridor without Webots, with its own program and its own tools.py: calculated beams instead of the laser of Webots.

    .venv/bin/python C4/C4_part2_exercise_without_webots.py            one drive with every setting and the delivered random numbers
    .venv/bin/python C4/C4_part2_exercise_without_webots.py many 100   every setting with 100 different random numbers -> C4_part2_corridor_runs.json
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FOLDER = ROOT + '/webots_exercises/C4_2_long_corridor/controllers/laser_odometry'
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4', FOLDER]
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import contextlib, io, json, math, types
from multiprocessing import get_context

import numpy as np
import C4_shared_slam_2d as SL
import tools

BEFORE = dict(GUESS='same as before')
EXPERIMENTS = {
    '1 as delivered': {},
    '2 same as before': BEFORE,
    '3a pillars': dict(PILLARS=True),
    '3b pillars, same as before': dict(PILLARS=True, **BEFORE),
    '4 pillars, same, map': dict(PILLARS=True, REFERENCE='map', **BEFORE),
    '5 pillars, same, map, every 4th': dict(PILLARS=True, REFERENCE='map', EVERY=4, **BEFORE),
    '6a wheels': dict(GUESS='wheels'),
    '6b wheels, laser off': dict(GUESS='wheels', ROUNDS=0),
    '7 no pillars, same, map': dict(REFERENCE='map', **BEFORE),
}


class Cart(tools.Cart):
    """The cart of the exercise, but its beams are calculated."""

    def __init__(self, pillars, every, seed):
        self.dt = 40
        self.walls = tools.BUILDING + (tools.PILLAR_WALLS if pillars else [])
        self.prepare(every, seed)

    def step(self):
        pass

    place = step

    def laser(self):
        angles = np.array([math.pi - 2 * math.pi * (i + 0.5) / 240 for i in range(240)])
        return self.points([99 if r != r else float(r) for r in SL.cast(self.path[self.i], angles, self.walls, 5.0)])

    def show(self, points, pose):
        self.drawn += points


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

    setup = sys.modules['panel_setup'] = types.ModuleType('panel_setup')
    setup.panel, setup.draw_building, setup.draw_points = NoPanel(), lambda pillars: None, lambda points, pillars: None
    tools.Cart, tools.save = Cart, lambda name, poses, pause: None
    exec(open(FOLDER + '/laser_odometry.py').read(), {'__name__': 'laser_odometry'})
    return results


def one(job):
    with contextlib.redirect_stdout(io.StringIO()):
        r = run(SEED=job[1], **EXPERIMENTS[job[0]])
    return job[0], job[1], [r[k] for k in ('corridor', 'end', 'ate', 'rpe')]


if __name__ == '__main__':
    if sys.argv[1:2] == ['many']:
        n = int(sys.argv[2])
        with get_context('fork').Pool(3) as pool:
            R = pool.map(one, [(k, 100 + s) for k in EXPERIMENTS for s in range(n)], chunksize=2)
        R = {k: [[round(q, 4) for q in v] for name, _, v in R if name == k] for k in EXPERIMENTS}
        json.dump(R, open('C4/C4_part2_corridor_runs.json', 'w'))
        print(f'{n} drives for every setting. The middle value, and the range of 90 percent of the drives')
        for k, v in R.items():
            print(f'{k:32}', '   '.join(f'{name}: {np.median(c):.2f} ({np.percentile(c, 5):.2f} to {np.percentile(c, 95):.2f})'
                                      for name, c in zip(('corridor', 'end', 'ATE', 'RPE %'), np.array(v).T)))
    else:
        for k, values in EXPERIMENTS.items():
            print('##', k)
            run(**values)
