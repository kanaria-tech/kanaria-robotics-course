"""Runs the exercise "Build before you buy" many times in a hidden Webots and stores every result.

    python3 E8/E8_webots_experiments.py                     all settings  ->  E8/E8_webots_results.json
    python3 E8/E8_webots_experiments.py real sick           only the settings whose name contains one of these words
    python3 E8/E8_webots_experiments.py --robots 10         at most robots 1 to 10 of each list; the stored runs of the other robots stay
    python3 E8/E8_webots_experiments.py --table             prints the table of the stored results, runs nothing
    python3 E8/E8_webots_experiments.py --tracks "real d"   the same runs again, stores way and voltage  ->  E8/E8_webots_tracks.json

One Webots does many runs: a small program takes the place of bookworm.py in a COPY of the exercise. It runs the text of
bookworm.py again and again with other constants and resets the world in between. The exercise itself is not changed.

"program": 2 marks the runs with the program of 27 December 2026, afternoon (restart, braking, standing still and rotor inertia were corrected).
Robots 11 to 60 of each list were not driven again. Two reasons: robots 1 to 10 of the 14 lists were driven again in Webots and all 140 had the same end
as before; and in the simple world of E8_test_tools.py (no slip, no wall) all 840 robots had the same end with the old and with the new program."""

import json
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
from run_exercise import Run  # noqa: E402

OUT = HERE / 'E8_webots_results.json'
GOOD = dict(MOTOR='middle', WHEEL=80, BATTERY='pack11', GUIDE='tape', TASK='whole')
CHEAP = dict(BATTERY='pack7', TASK='whole')
N = 60                                                               # robots with unequal parts for each list
ROBOTS = range(1, N + 1)
SETTINGS = {                                                         # name: (constants, numbers of the robots)
    '1 cheapest list, 2 m': ({}, [0]),
    '2 cheapest list, 6 m': (dict(TASK='whole'), [0]),
    '3 better battery': (CHEAP, [0]),
    '4 slow, no soft start': ({**GOOD, 'MOTOR': 'slow', 'START': 0.0}, [0]),
    '4 middle, no soft start': ({**GOOD, 'START': 0.0}, [0]),
    '4 fast, no soft start': ({**GOOD, 'MOTOR': 'fast', 'START': 0.0}, [0]),
    '5 fast, soft start': ({**GOOD, 'MOTOR': 'fast'}, [0]),
    '5 fast, both wheels held': ({**GOOD, 'MOTOR': 'fast', 'TEST': 'battery'}, [0]),
    '5 fast, one wheel held': ({**GOOD, 'MOTOR': 'fast', 'TEST': 'one wheel'}, [0]),
    'x good list': (GOOD, [0]),
    'x plastic pack7 with tape, paper': ({**CHEAP, 'GUIDE': 'tape'}, [0]),
    'x middle motor, paper, count': ({**GOOD, 'GUIDE': 'count'}, [0]),
    'x good list, pack 7.4 V': ({**GOOD, 'BATTERY': 'pack7'}, [0]),
    'x slow, 120 mm': ({**GOOD, 'MOTOR': 'slow', 'WHEEL': 120}, [0]),
    'x lead battery': ({**GOOD, 'BATTERY': 'lead'}, [0]),
    'x middle, cells': ({**GOOD, 'BATTERY': 'cells'}, [0]),
    'x linux on cells': (dict(COMPUTER='linux'), [0]),
    'real a cheapest, 2 m, count': ({}, ROBOTS),
    'real b cheapest, 6 m, count': (dict(TASK='whole'), ROBOTS),
    'real c plastic pack7, 2 m, count': (dict(BATTERY='pack7'), ROBOTS),
    'real d plastic pack7, 6 m, count': (CHEAP, ROBOTS),
    'real e plastic pack7, 6 m, tape': ({**CHEAP, 'GUIDE': 'tape'}, ROBOTS),
    'real f plastic pack7 80 mm, 6 m, tape': ({**CHEAP, 'GUIDE': 'tape', 'WHEEL': 80}, ROBOTS),
    'real g middle pack7, 6 m, tape': ({**GOOD, 'BATTERY': 'pack7'}, ROBOTS),
    'real h middle pack11, 6 m, tape': (GOOD, ROBOTS),
    'real i middle pack11, 6 m, count': ({**GOOD, 'GUIDE': 'count'}, ROBOTS),
    'real j middle pack7 linux, 6 m, tape': ({**GOOD, 'BATTERY': 'pack7', 'COMPUTER': 'linux'}, ROBOTS),
    'real k fast pack11 soft, 6 m, tape': ({**GOOD, 'MOTOR': 'fast'}, ROBOTS),
    'real l middle pack7, 6 m, tape, 0.25 m/s': ({**GOOD, 'BATTERY': 'pack7', 'SPEED': 0.25}, ROBOTS),
    'real m plastic pack7 80 mm, 6 m, tape, 0.25 m/s': ({**CHEAP, 'GUIDE': 'tape', 'WHEEL': 80, 'SPEED': 0.25}, ROBOTS),
    'real n fast pack11, no soft start': ({**GOOD, 'MOTOR': 'fast', 'START': 0.0}, ROBOTS),
    **{f'sick {k} {t}': (dict(SICK=k, TEST=t), [0]) for k in range(1, 7) for t in ('drive', 'battery', 'wheels up', 'push', 'sensor')},
    **{f'healthy {t}': ({**GOOD, 'GUIDE': 'count', 'TEST': t}, [0]) for t in ('drive', 'battery', 'wheels up', 'push', 'sensor')},
    '8 left 0.98': (dict(SICK=4, LEFT=0.98), [0]),
    '8 left 0.985': (dict(SICK=4, LEFT=0.985), [0]),
    '8 left 0.975': (dict(SICK=4, LEFT=0.975), [0]),
}

BATCH = '''
import json, re, sys, copy
from controller import Supervisor
import tools
world = Supervisor()
tools.Supervisor = lambda: world
source = open("bookworm_original.py", encoding="utf-8").read()
measure = tools.Bookworm._measure
def with_trace(robot):
    measure(robot)
    if TRACKS:                                              # every 40 ms, with the lowest voltage and the largest current since the last one
        old = robot.__dict__.setdefault("worst", [99.0, 0.0])
        robot.worst = [min(old[0], robot.electric.volts), max(old[1], robot.electric.total)]
        if robot.count % 10 == 0:
            robot.__dict__.setdefault("trace", []).append([round(robot.time, 2), round(robot.x, 3), round(robot.y, 4), round(robot.worst[0], 2), round(robot.worst[1], 2)])
            robot.worst = [99.0, 0.0]
tools.Bookworm._measure = with_trace
for job in json.load(open("jobs.json")):
    text = source
    for name, value in job["values"].items():
        text, n = re.subn(rf"(?m)^{name} = [^#\\n]*", lambda m: f"{name} = {value!r}   ", text)
        assert n == 1, name
    space = {"__name__": "__main__"}
    exec(compile(text, "bookworm.py", "exec"), space)
    robot, out = space["robot"], space["out"]
    print("JSON" + json.dumps({"job": job["name"], "robot": job["values"]["ROBOT"], **out, "x": robot.x, "y": robot.y, "t": robot.time, "motor": robot.log["motor"], "hot": robot.log["hot"], "program": 2, **({"trace": robot.trace} if TRACKS else {})}), flush=True)
    world.simulationReset()
    world.step(4)
    for m in robot.motors:
        m.setTorque(0)
    world.simulationReset()
    world.step(4)
print("ALL DONE", flush=True)
'''


def measure(jobs, seconds=3000, tracks=False):
    def prepare(copy):
        folder = copy / 'controllers/bookworm'
        text = (folder / 'bookworm.py').read_text(encoding='utf-8')
        text = text.replace('from panel_setup import panel\n', 'panel = None\n').replace('panel.use(globals())', '')
        text = text.replace('panel.result(**report(robot, ANSWER, strong_enough))', 'out = report(robot, ANSWER, strong_enough)')
        text = '\n'.join(line for line in text.split('\n') if 'panel.' not in line)
        (folder / 'bookworm_original.py').write_text(text, encoding='utf-8')
        (folder / 'jobs.json').write_text(json.dumps(jobs))
        (folder / 'bookworm.py').write_text(BATCH.replace('TRACKS', str(tracks)), encoding='utf-8')
    with Run('E8_build_before_you_buy', prepare=prepare) as run:
        if not run.wait('ALL DONE|Traceback', seconds):
            print('not finished in time')
        text = run.output(True)
        if 'Traceback' in text:
            print(text[-3000:])
        return [json.loads(line[4:]) for line in text.splitlines() if line.startswith('JSON')]


def table(results, words=None):
    for name in SETTINGS:
        r = [x for x in results if x['job'] == name]
        if not r or (words and not any(w in name for w in words)):
            continue
        ends = {}
        for x in r:
            ends[x['end']] = ends.get(x['end'], 0) + 1

        def f(key, digits=1):
            v = [x[key] for x in r if x.get(key) is not None]
            return (f'{st.median(v):.{digits}f}' + (f' ({min(v):.{digits}f}..{max(v):.{digits}f})' if len(v) > 1 else '')) if v else '-'
        print(f"{name:38s} {len(r):3d}  {', '.join(f'{v}x {k}' for k, v in sorted(ends.items(), key=lambda a: -a[1]))}\n{'':43s} t {f('time')} miss {f('miss')} side {f('side')} volts {f('volts', 2)} amps {f('amps', 2)} motor {f('motor', 2)} restarts {f('restarts', 0)}")


if __name__ == '__main__':
    a = sys.argv[1:]
    old = json.loads(OUT.read_text()) if OUT.exists() else []
    tracks = '--tracks' in a
    a = [w for w in a if w != '--tracks']
    most = 10 ** 6
    if '--robots' in a:
        k = a.index('--robots')
        most = int(a[k + 1])
        del a[k:k + 2]
    if '--table' in a:
        table(old, [w for w in a if w != '--table'])
        sys.exit()
    chosen = {n: v for n, v in SETTINGS.items() if not a or any(w in n for w in a)}
    jobs = [{'name': n, 'values': {**v, 'ROBOT': k}} for n, (v, robots) in chosen.items() for k in list(robots)[:most]]
    new = measure(jobs, tracks=tracks)
    if tracks:
        f = HERE / 'E8_webots_tracks.json'
        kept = json.loads(f.read_text()) if f.exists() else []
        f.write_text(json.dumps([x for x in kept if x['job'] not in {y['job'] for y in new}] + new))
        sys.exit(table(new))
    table(new, a)
    before = {(x['job'], x['robot']): x for x in old}
    for x in new:                                                    # what has changed since the last time?
        y = before.get((x['job'], x['robot']))
        if y and x.get('time') and (y['end'], round(y['time'], 1)) != (x['end'], round(x['time'], 1)):
            print(f"   {x['job']}, robot {x['robot']}: {y['end']} {y['time']:.2f} s  ->  {x['end']} {x['time']:.2f} s")
    done = {(x['job'], x['robot']) for x in new}
    OUT.write_text(json.dumps([x for x in old if (x['job'], x['robot']) not in done] + new, indent=0))
