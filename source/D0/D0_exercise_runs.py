"""Runs the program of the exercise D0_sixteen_pixels itself, without the page, with other values and many random starts.

    from D0_exercise_runs import runs
    runs([dict(CUPS='red', SEED=1), ...])      -> list of {'result': {...}, 'curve': [(round, training, new), ...], 'net': {...}}

The source text of the exercise is executed as it is. Only the constants are replaced, as the control panel does it."""

import importlib.util
import io
import contextlib
import os
import sys
import types
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(os.path.dirname(HERE), 'webots_exercises', 'D0_sixteen_pixels', 'controllers', 'sixteen_pixels')


def load(name):
    """kitchen.py or my_step.py of the exercise, as a module"""
    spec = importlib.util.spec_from_file_location(name, os.path.join(FOLDER, name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def run(values):
    keep = {'curve': [], 'nets': {}}
    at = values.pop('KEEP_AT', ())

    class Panel:
        robot = None

        def use(self, program):
            unknown = set(values) - set(program)
            assert not unknown, unknown
            program.update(values)

        def show(self, **v):
            keep['curve'].append((int(v['round']), v['training'], v['new']))

        def result(self, **v):
            keep['result'] = v

    class Supervisor:
        time = 0

        def step(self, n):
            self.time += n
            return 0

        def getTime(self):
            return self.time

    def show_inside(panel, network, *_):
        r = keep['curve'][-1][0]
        if r in at:
            keep['nets'][r] = [[list(w) for w in network.first], list(network.first_bias), list(network.last), network.last_bias]

    fake = {'controller': dict(Supervisor=Supervisor), 'inside': dict(show_inside=show_inside), 'panel_setup': dict(panel=Panel())}
    for name, content in fake.items():
        sys.modules[name] = types.ModuleType(name)
        sys.modules[name].__dict__.update(content)
    sys.modules['kitchen'], sys.modules['my_step'] = load('kitchen'), load('my_step')
    program = {'__name__': 'exercise'}
    with open(os.path.join(FOLDER, 'sixteen_pixels.py'), encoding='utf-8') as f, contextlib.redirect_stdout(io.StringIO()):
        exec(compile(f.read(), 'sixteen_pixels.py', 'exec'), program)
    n = program['network']
    keep['net'] = [n.first, n.first_bias, n.last, n.last_bias]
    return keep


def runs(jobs, workers=2):
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(run, [dict(j) for j in jobs]))


if __name__ == '__main__':
    import json
    print(json.dumps(run(eval('dict(' + ','.join(sys.argv[1:]) + ')'))['result']))
