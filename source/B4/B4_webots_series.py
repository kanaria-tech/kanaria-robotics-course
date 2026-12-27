"""Curves over time from the exercise "Through the door" for the charts of lecture B4.   python3 B4/B4_webots_series.py
-> B4/B4_webots_series.json: for each run t, angle, x, v, reach, push, reserve (every 0.04 s), and the tilt with and without "sleep"."""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / 'tools'), str(HERE)]
from run_exercise import Run  # noqa: E402
from B4_webots_checks import RAMP  # noqa: E402

RUNS = {'push': {}, 'pull': {'DOOR': '"pull"'}, 'heavy': {'CLOSER': '60'}, 'falls': {'CLOSER': '90'}, 'leans': {'CLOSER': '90', 'LEAN': '0.15'},
        'fast': {'SPEED': '0.8'}}
LOG = """        n = self.log
        if round(self.time * 1000) % 40 == 0:
            print('ROW' + repr([round(q, 4) for q in (self.time - (self.t0 or 0), degrees(self.angle), self.x, self.speed, self.reach, self.push[0], 100 * self.reserve)]), flush=True)
"""


def series(values):
    def prepare(copy):
        f = copy / 'controllers/door/tools.py'
        t = f.read_text()
        assert t.count('        n = self.log\n') == 1
        f.write_text(t.replace('        n = self.log\n', LOG))
    with Run('B4_through_the_door', values, prepare=prepare) as run:
        run.wait('Result|Traceback', 120)
        rows = [json.loads(x[3:]) for x in run.output(True).splitlines() if x.startswith('ROW')]
    return dict(zip(('t', 'angle', 'x', 'v', 'reach', 'push', 'reserve'), map(list, zip(*rows))))


def tilt(sleep):
    program = re.sub(r'(?m)^(while r\._read\(\).*)$', r"\1\n    if round(r.time * 1000) % 40 == 0: print('ROW' + repr([round(r.time - start, 3), round(r.tilt, 4)]), flush=True)", RAMP)

    def prepare(copy):
        folder = copy / 'controllers/door'
        (folder / 'job.json').write_text(json.dumps(['centre', 'push', 0.0, 0.8, 95.0]))
        (folder / 'door.py').write_text(program, encoding='utf-8')
        w = copy / 'worlds/through_the_door.wbt'
        if sleep:
            w.write_text(w.read_text().replace('  physicsDisableLinearThreshold 0\n  physicsDisableAngularThreshold 0\n', ''))
    with Run('B4_through_the_door', None, prepare=prepare) as run:
        run.wait('ALL DONE|Traceback', 120)
        rows = [json.loads(x[3:]) for x in run.output(True).splitlines() if x.startswith('ROW')]
    return dict(zip(('t', 'tilt'), map(list, zip(*rows))))


if __name__ == '__main__':
    out = {n: series(v) for n, v in RUNS.items()}
    out['tilt right'], out['tilt sleeping'] = tilt(False), tilt(True)
    (HERE / 'B4_webots_series.json').write_text(json.dumps(out))
    for n, s in out.items():
        print(n, len(s['t']), {k: (min(v), max(v)) for k, v in s.items()})
