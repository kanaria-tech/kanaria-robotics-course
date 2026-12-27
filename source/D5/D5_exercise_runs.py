"""Runs the program of the exercise D5_first_year_at_work itself, without the page, with other values and many random starts.

    from D5_exercise_runs import runs
    runs([dict(CHANGE='blue cups', SEED=1), ...])      -> list of {'result': {...}, 'curve': [...], 'versions': [...], 'text': '...'}
    python3 D5/D5_exercise_runs.py "LEARN='after an alarm', SEED=3"

The source text of the exercise is executed as it is. Only the constants are replaced, as the control panel does it.
RULE='return missed[-1] > 5' takes the place of the function in my_alarm.py."""

import contextlib
import importlib.util
import io
import os
import sys
import types
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(os.path.dirname(HERE), 'webots_exercises', 'D5_first_year_at_work', 'controllers', 'first_year')


def load(name):
    """canteen.py, network.py ... of the exercise, as a module"""
    spec = importlib.util.spec_from_file_location(name, os.path.join(FOLDER, name + '.py'))
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def run(values):
    values = dict(values)
    keep = {'curve': [], 'values': dict(values)}
    rule = values.pop('RULE', None)

    class Panel:
        robot = None

        def use(self, program):
            unknown = set(values) - set(program)
            assert not unknown, unknown
            program.update(values)

        def show(self, **v):
            keep['curve'].append(v)

        def result(self, **v):
            keep['result'] = v

    class Supervisor:
        def step(self, n):
            return 0

    fake = {'controller': dict(Supervisor=Supervisor), 'panel_setup': dict(panel=Panel())}
    for name, content in fake.items():
        sys.modules[name] = types.ModuleType(name)
        sys.modules[name].__dict__.update(content)
    for name in ('canteen', 'network', 'my_alarm', 'report'):
        load(name)
    if rule:
        space = {}
        exec('def my_alarm(missed):\n' + '\n'.join('    ' + line for line in rule.split('\n')), space)
        sys.modules['my_alarm'].my_alarm = space['my_alarm']
    program, text = {'__name__': 'exercise'}, io.StringIO()
    with open(os.path.join(FOLDER, 'first_year.py'), encoding='utf-8') as f, contextlib.redirect_stdout(text):
        exec(compile(f.read(), 'first_year.py', 'exec'), program)
    keep['versions'], keep['alarms'], keep['text'] = program['report'].versions, program['report'].alarms, text.getvalue()
    return keep


def runs(jobs, workers=2):
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(run, [dict(j) for j in jobs]))


if __name__ == '__main__':
    import time
    t = time.time()
    r = run(eval('dict(' + ','.join(sys.argv[1:]) + ')'))
    print(r['text'], r['result'], [round(c['missed']) for c in r['curve']], f'{time.time() - t:.1f} s')
