"""Runs the exercise "Through the door" many times in a hidden Webots and stores every result.

    python3 B4/B4_webots_experiments.py                 all settings, 10 tries each  ->  B4/B4_webots_results.json
    python3 B4/B4_webots_experiments.py heavy lean      only the settings whose name contains one of these words
    python3 B4/B4_webots_experiments.py --tries 5 ...
    python3 B4/B4_webots_experiments.py --table         prints the table of the stored results, runs nothing
    python3 B4/B4_webots_experiments.py --maps          door force x lean and door force x grip, 5 tries each  ->  B4/B4_webots_maps.json

TRY = 1 to 10 are the tries of the tables. TRY = 0, the run without random differences, is printed separately and never counted.
"first": what came first in this run, sliding by more than 2 cm ("slide") or a tilt of more than 1 degree ("tilt")?

One Webots does many runs: a small program takes the place of door.py in a COPY of the exercise. It runs the text of
door.py again and again with other constants and resets the world in between. The exercise itself is not changed."""

import json
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
from run_exercise import Run  # noqa: E402

OUT = HERE / 'B4_webots_results.json'
GOOD = 'def allowed_push(centre):\n    return WEIGHT * centre / HEIGHT\n'       # the repaired function of experiment 7
# name: (constants, repaired function?)
SETTINGS = {
    '1 arm alone': dict(MOVE='arm'),
    '1 wheels alone': dict(MOVE='wheels'),
    '2 both': {},
    '3 pull': dict(DOOR='pull'),
    '4 closer 60': dict(CLOSER=60),
    '4 closer 90': dict(CLOSER=90),
    '5 closer 90 lean': dict(CLOSER=90, LEAN=0.15),
    '6 wet floor': dict(FRICTION=0.15, CLOSER=60),
    '6 wet floor light door': dict(FRICTION=0.15),
    'x wet floor lean': dict(FRICTION=0.15, CLOSER=60, LEAN=0.15),
    'x speed 0.5': dict(SPEED=0.5),
    'x speed 0.8': dict(SPEED=0.8),
    'x comfort 0.4': dict(COMFORT=0.4),
    'x comfort 0.8': dict(COMFORT=0.8),
    'x follow 1': dict(FOLLOW=1.0),
    'x follow 0.5': dict(FOLLOW=0.5),
    'x pull 60': dict(DOOR='pull', CLOSER=60),
    'x pull 90': dict(DOOR='pull', CLOSER=90),
    'x pull 90 lean': dict(DOOR='pull', CLOSER=90, LEAN=0.15),
    'x closer 75': dict(CLOSER=75),
    'x closer 120 lean': dict(CLOSER=120, LEAN=0.15),
    '7 balance first': dict(CLOSER=90, FIRST='balance'),
    '7 balance first lean': dict(CLOSER=90, FIRST='balance', LEAN=0.15),
    '7 balance first repaired': dict(CLOSER=90, FIRST='balance', REPAIRED=True),
    '7 balance first lean repaired': dict(CLOSER=90, FIRST='balance', LEAN=0.15, REPAIRED=True),
}

BATCH = '''
import json, re, sys
from controller import Supervisor
import tools
world = Supervisor()
tools.Supervisor = lambda: world
original = tools.DoorRobot.step

def step(self):
    goes_on = original(self)
    if not hasattr(self, "first") and (self.log["slide"] > 2 or self.log["tilt"] > 1):
        self.first = "slide" if self.log["slide"] > 2 else "tilt"
    return goes_on

tools.DoorRobot.step = step
source = open("door_original.py", encoding="utf-8").read()
for job in json.load(open("jobs.json")):
    text = source
    for name, value in job["values"].items():
        if name == "REPAIRED":
            text = re.sub(r"(?s)def allowed_push.*?HEIGHT\\n", lambda m: job["function"], text)
            continue
        text, n = re.subn(rf"(?m)^{name} = [^#\\n]*", lambda m: f"{name} = {value!r}   ", text)
        assert n == 1, name
    space = {"__name__": "__main__"}
    exec(compile(text, "door.py", "exec"), space)
    robot = space["robot"]
    print("JSON" + json.dumps({"job": job["name"], "try": job["values"]["TRY"], "end": robot.end, "time": robot.time - (robot.t0 or 0), "first": getattr(robot, "first", None), **robot.log}), flush=True)
    world.simulationReset()
    world.step(4)
    for m in robot.wheels + robot.joints + [robot.body, world.getDevice("hook")]:
        m.setVelocity(0)
    for m, p in zip(robot.joints + [robot.body, world.getDevice("hook")], (-1.3, 1.8, 0, 0)):
        m.setPosition(p)
    world.simulationReset()
    world.step(4)
print("ALL DONE", flush=True)
'''


def measure(jobs, seconds=1800):
    def prepare(copy):
        folder = copy / 'controllers/door'
        text = (folder / 'door.py').read_text(encoding='utf-8')
        text = text.replace('from panel_setup import panel\n', '').replace('panel.use(globals())', '')
        text = '\n'.join(line for line in text.split('\n') if 'panel.' not in line or 'panel.result' in line)
        text = text.replace('panel.result(**report(robot))', 'report(robot)')
        (folder / 'door_original.py').write_text(text, encoding='utf-8')
        (folder / 'jobs.json').write_text(json.dumps(jobs))
        (folder / 'door.py').write_text(BATCH, encoding='utf-8')
    with Run('B4_through_the_door', prepare=prepare) as run:
        if not run.wait('ALL DONE|Traceback', seconds):
            print('not finished in time')
        text = run.output(True)
        if 'Traceback' in text:
            print(text[-3000:])
        return [json.loads(line[4:]) for line in text.splitlines() if line.startswith('JSON')]


def table(results, names=None):
    print(f"{'setting':34s} {'n':>3s}  result                          angle       time       push        reserve      tilt        slide       turn")
    for name in SETTINGS:
        r = [x for x in results if x["job"] == name]
        if not r or (names and not any(w in name for w in names)):
            continue
        ends = {}
        for x in r:
            ends[x['end']] = ends.get(x['end'], 0) + 1

        def f(key, digits=0):
            v = [x[key] for x in r]
            return f"{st.mean(v):.{digits}f} ({min(v):.{digits}f}..{max(v):.{digits}f})"
        print(f"{name:34s} {len(r):3d}  {', '.join(f'{v} {k}' for k, v in ends.items()):28s} {f('angle'):14s} {f('time', 1):18s} {f('push'):14s} {f('reserve', 1):18s} "
              f"{f('tilt', 1):16s} {f('slide'):14s} {f('turn')}")


def both_tables(results, names=None):
    """The tries with random differences, as in the README, and the run without them (TRY = 0)."""
    table([x for x in results if x['try']], names)
    print('without random differences (TRY = 0):')
    table([x for x in results if not x['try']], names)


if __name__ == '__main__':
    a = sys.argv[1:]
    tries = 10
    if '--tries' in a:
        i = a.index('--tries')
        tries = int(a[i + 1])
        del a[i:i + 2]
    old = json.loads(OUT.read_text()) if OUT.exists() else []
    if '--table' in a:
        both_tables(old)
        sys.exit()
    if '--maps' in a:
        lean = [{'name': f'lean {b} {c}', 'values': dict(CLOSER=c, LEAN=b, TRY=k), 'function': GOOD}
                for b in (0.0, 0.05, 0.10, 0.15) for c in range(40, 121, 5) for k in range(1, 6)]
        grip = [{'name': f'grip {m} {c}', 'values': dict(CLOSER=c, FRICTION=m, TRY=k), 'function': GOOD}
                for m in (0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50) for c in range(10, 101, 10) for k in range(1, 6)]
        new = measure(lean) + measure(grip)
        (HERE / 'B4_webots_maps.json').write_text(json.dumps(new, indent=0))
        for job in dict.fromkeys(x['job'] for x in new):
            r = [x for x in new if x['job'] == job]
            print(job, [x['end'] for x in r], round(st.mean(x['push'] for x in r), 1), round(st.mean(x['angle'] for x in r), 0))
        sys.exit()
    chosen = {n: v for n, v in SETTINGS.items() if not a or any(w in n for w in a)}
    jobs = [{'name': n, 'values': {**v, 'TRY': k}, 'function': GOOD} for n, v in chosen.items() for k in range(0, tries + 1)]
    new = measure(jobs)
    both_tables(new, a)
    done = {x['job'] for x in new}
    OUT.write_text(json.dumps([x for x in old if x['job'] not in done] + new, indent=0))
