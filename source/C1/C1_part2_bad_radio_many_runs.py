"""The exercise C1_2_bad_radio without Webots, many times: how often does the robot reach the green line?
The radio, the corridor, the steering and the drive are the original files of the exercise. Only the laser is calculated
here: rays against the walls, with the beam directions and the noise that we measured at the laser in Webots
(beam i points to 179.5 - i degrees, standard deviation 1 mm at every distance).
Every run has another number for LUCK, so other packets are lost, and other laser noise. The results are shares, not single stories.

    python3 C1/C1_part2_bad_radio_many_runs.py        writes C1/C1_part2_bad_radio_many_runs.json (about 1 minute)
"""
import contextlib
import io
import json
import os
import sys
import types
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True                             # leave no files in the folder of the exercise
sys.path.insert(0, os.path.join(HERE, '..', 'webots_exercises', 'C1_2_bad_radio', 'controllers', 'remote'))
import tools  # noqa: E402

source = open(os.path.join(sys.path[0], 'remote.py'), encoding='utf-8').read().split('world = World(')[0]
source = source.replace('from panel_setup import panel\n', '').replace('panel.use(globals())', '')     # no Webots, no panel
remote = types.ModuleType('remote')
exec(source, remote.__dict__)
A = np.array([w[0] for w in tools.WALLS])
D = np.array([w[1] for w in tools.WALLS]) - A
ANGLES = np.radians(179.5 - np.arange(360))


class World(tools.World):
    def setup(self):
        self.dt = 0.02

    def step(self):
        return True

    def move(self, *_):
        pass

    def show(self, *_):
        pass

    def ranges(self, x, y, theta):
        dx, dy = np.cos(ANGLES + theta)[:, None], np.sin(ANGLES + theta)[:, None]
        den = dx * D[:, 1] - dy * D[:, 0]
        ax, ay = A[:, 0] - x, A[:, 1] - y
        with np.errstate(divide='ignore', invalid='ignore'):
            r = (ax * D[:, 1] - ay * D[:, 0]) / den
            u = (ax * dy - ay * dx) / den
        r = np.where((r > 0) & (u >= 0) & (u <= 1), r, 9.0).min(axis=1) + self.noise.normal(0, 0.001, 360)
        return [float(q) if q < 8 else 8.0 for q in r]


def one(job):
    luck, loss, scan, command, camera, watchdog, speed, *start = job
    remote.SPEED = speed
    w = World(loss, scan, command, start[0] if start else ('reliable', 1), camera, watchdog, luck)
    w.noise = np.random.default_rng(luck)
    with contextlib.redirect_stdout(io.StringIO()):
        r = w.run(remote.steer)
    return dict(end=r['end'], ok=r['end'] == 'arrived', worst_cm=r['worst'], typical_ms=r.get('typical'), oldest_ms=r.get('oldest'),
                stopped_s=r.get('stopped', 0.0), seconds=r['time'])


BEST, R100, R1 = ('best_effort', 5), ('reliable', 100), ('reliable', 1)
if __name__ == '__main__':
    out, runs = {}, 200
    with Pool(2) as pool:                                   # two at a time, so that the computer stays free for other work
        for name, q, wd in (('best effort', BEST, 0.5), ('reliable, depth 100', R100, 0.5), ('reliable, depth 1', R1, 0.5)):
            for loss in (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7):
                if loss == 0.7 and q is not BEST:
                    continue
                r = pool.map(one, [(s, loss, q, q, 0, wd, 0.8) for s in range(1, runs + 1)])
                good = [x for x in r if x['ok']]
                out[f'{name}, {loss:g}'] = dict(runs=runs, arrived=len(good), crashed=sum(x['end'].startswith('crash') for x in r),
                                                other_end=sorted({x['end'] for x in r} - {'arrived', 'crashed into the wall'}),
                                                typical_ms=round(float(np.median([x['typical_ms'] for x in r]))),
                                                oldest_ms=round(float(np.median([x['oldest_ms'] for x in r]))),
                                                seconds=round(float(np.median([x['seconds'] for x in good])), 1) if good else None,
                                                stopped_s=round(float(np.median([x['stopped_s'] for x in good])), 1) if good else None)
                print(name, loss, out[f'{name}, {loss:g}'], flush=True)
        for cam in (0, 10, 20, 23, 25, 30):
            r = pool.map(one, [(s, 0, BEST, BEST, cam, 0.5, 0.8) for s in range(1, 41)])
            out[f'camera, {cam}'] = dict(runs=40, arrived=sum(x['ok'] for x in r), typical_ms=round(float(np.median([x['typical_ms'] for x in r]))),
                                         oldest_ms=round(float(np.median([x['oldest_ms'] for x in r]))))
            print('camera', cam, out[f'camera, {cam}'], flush=True)
        for speed in (0.2, 0.4, 0.6):
            r = pool.map(one, [(s, 0.4, R100, R100, 0, 0.5, speed) for s in range(1, 41)])
            out[f'reliable 0.4, speed {speed}'] = dict(runs=40, arrived=sum(x['ok'] for x in r), crashed=sum(x['end'].startswith('crash') for x in r))
            print('speed', speed, out[f'reliable 0.4, speed {speed}'], flush=True)
        r = pool.map(one, [(s, 0.2, BEST, BEST, 0, 0.5, 0.8, ('best_effort', 1)) for s in range(1, runs + 1)])
        out['loss 0.2, start sent once'] = dict(runs=runs, never_started=sum(x['end'] == 'never started' for x in r), arrived=sum(x['ok'] for x in r))
        print('start sent once', out['loss 0.2, start sent once'], flush=True)
        same = [dict(one((1, *j)), name=n) for n, j in {
            'base': (0, BEST, BEST, 0, .5, .8), 'be2': (.2, BEST, BEST, 0, .5, .8), 'be4': (.4, BEST, BEST, 0, .5, .8), 'be6': (.6, BEST, BEST, 0, .5, .8),
            'rel2': (.2, R100, R100, 0, .5, .8), 'rel4': (.4, R100, R100, 0, .5, .8), 'rel4d1': (.4, R1, R1, 0, .5, .8),
            'cam20': (0, BEST, BEST, 20, .5, .8), 'cam30': (0, BEST, BEST, 30, .5, .8)}.items()]
        out['the settings of the exercise, one run each'] = same
        for s in same:
            print(s)
    json.dump(out, open(os.path.join(HERE, 'C1_part2_bad_radio_many_runs.json'), 'w'), indent=1)
