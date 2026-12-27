"""Runs the exercise C7_full_bowl in a hidden Webots with many settings.

    .venv/bin/python C7/C7_webots_experiments.py              everything that is not yet in the file, one Webots after the other
    .venv/bin/python C7/C7_webots_experiments.py crosses ...  these settings again
    .venv/bin/python C7/C7_webots_experiments.py show         all results

Two files:
C7_webots_results.json   100 bowls for each setting with a trolley. Measured in December 2026, before the last corrections of the program (the table of the
                         guest in the map, exact limits of the motors, plan B in a bend, the end at 40.0 s). It is not written any more.
C7_webots_ten.json       The present program: ten bowls with a trolley (the ten bowls of the control panel, same LUCK), one bowl without. With the way of
                         every trip. 'again': bowls of the first file that followed a collision and ran over, driven again with the soup at rest."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools')]
from run_exercise import Run  # noqa: E402

SERIES, OUT, N = ROOT / 'C7/C7_webots_results.json', ROOT / 'C7/C7_webots_ten.json', 10
RETURN, FORGETS = '    return False, grip\n', 'plan, grip = None, GRIP'
WATCHMAN = '''    if miss > 0.05:                     # the wheels did not hold: plan again, and assume a slippery floor until the end of this trip
        return True, 0.05
    return trolley_miss > 0.10, grip    # the trolley is not where the plan expects it: plan again
'''
LINE = re.compile(r'^Soup (\d+): (served|too late|touched [a-z ]+?) after ([\d.]+) s, soup tilted up to ([\d.]+) degrees( \(SPILLED\))?, smallest gap (\d+) cm', re.M)
TRACK = re.compile(r'^TRACK (.*)$', re.M)
LAST = re.compile(r'([\d.]+) plans per bowl, ([\d.]+) ms for one plan, the longest ([\d.]+) ms')
q = '"{}"'.format
NONE, CROSS, HES, SLIP = {'TROLLEY': q('none')}, {'TROLLEY': q('crosses')}, {'TROLLEY': q('hesitates')}, {'FLOOR': q('slippery')}
JOBS = {'none': NONE, 'crosses': CROSS, 'hesitates': HES}
JOBS |= {f'spilling {s:g}': {**NONE, 'SPILLING': str(s)} for s in (0.5, 1.0, 2.0, 3.0, 6.0, 12.0, 20.0)}
JOBS |= {f'look {s:g}': {**NONE, 'LOOK_AHEAD': str(s)} for s in (0.5, 1.0, 1.5, 2.0, 3.0, 4.0)}
JOBS |= {f'hesitates every {s:g}': {**HES, 'PLAN_EVERY': str(s)} for s in (0.5, 1.0, 2.0)}
JOBS |= {f'hesitates look {s:g}': {**HES, 'LOOK_AHEAD': str(s)} for s in (1.5, 4.0)}
JOBS |= {'hesitates once': {**HES, 'PLAN_EVERY': 'None'}}
JOBS |= {'slippery none': {**NONE, **SLIP}, 'slippery assumes 0.6': {**CROSS, **SLIP}, 'slippery assumes 0.05': {**CROSS, **SLIP, 'GRIP': '0.05'},
         'slippery every 1': {**CROSS, **SLIP, 'PLAN_EVERY': '1.0'}, 'crosses every 1': {**CROSS, 'PLAN_EVERY': '1.0'}, 'dry assumes 0.05': {**CROSS, 'GRIP': '0.05'}}
JOBS |= {'simple none': {**NONE, 'METHOD': q('simple')}, 'simple crosses': {**CROSS, 'METHOD': q('simple')}, 'simple hesitates': {**HES, 'METHOD': q('simple')}}
JOBS |= {'watchman hesitates every 1': {**HES, 'PLAN_EVERY': '1.0'}, 'watchman hesitates every 2': {**HES, 'PLAN_EVERY': '2.0'},
         'watchman slippery every 1': {**CROSS, **SLIP, 'PLAN_EVERY': '1.0'}, 'watchman crosses every 1': {**CROSS, 'PLAN_EVERY': '1.0'},
         'watchman slippery every 1, remembers': {**CROSS, **SLIP, 'PLAN_EVERY': '1.0'}}

# In the 100 bowls the soup had only one second to come to rest. After a collision this was too short: it still swung when the next trip began. These bowls
# were served, but ran over, directly after a collision. They were driven again with the program that waits until the soup is at rest.
AGAIN = {'hesitates': [70], 'hesitates every 1': [45, 83, 90], 'hesitates every 2': [17, 24, 33, 42, 45, 72, 90, 100], 'watchman hesitates every 1': [61],
         'watchman hesitates every 2': [14, 96]}
JOBS |= {name + ' again': JOBS[name] for name in AGAIN}
OLD = {'slippery assumes 0.6': 'slippery believes 0.6', 'slippery assumes 0.05': 'slippery believes 0.05', 'dry assumes 0.05': 'dry believes 0.05'}      # names in the file of December


def trips(name):
    """All bowls of a setting as slides, chapter and README count them: the 100 bowls of the first file, with the bowls of AGAIN in the place of the old
    ones. One bowl without a trolley: from the present program."""
    series, ten = [json.loads(f.read_text()) for f in (SERIES, OUT)]
    if JOBS[name]['TROLLEY'] == q('none'):
        return ten[name]['bowls']
    bowls = list(series[OLD.get(name, name)]['bowls'])
    for n, bowl in zip(AGAIN.get(name, []), ten[name + ' again']['bowls'] if name in AGAIN else []):
        bowls[n - 1] = bowl
    return bowls


def count(bowls):
    """Each bowl is counted once: touched something, too late, served but spilled, or full. The time is the mean of the served ones."""
    t = sorted(b['time'] for b in bowls if b['end'] == 'served')
    return dict(n=len(bowls), full=sum(b['end'] == 'served' and not b['spilled'] for b in bowls), touched=sum(b['end'].startswith('touched') for b in bowls),
                spilled=sum(b['end'] == 'served' and b['spilled'] for b in bowls), late=sum(b['end'] == 'too late' for b in bowls),
                time=sum(t) / len(t) if t else None, first=t[0] if t else None, last=t[-1] if t else None, tilt=max(b['tilt'] for b in bowls))


def write_down(copy, only):
    """The copy also prints how far the soup still swings at the start of each trip (degrees), and every tenth of a second: time, x, y, tilt, push of the plan, place of the trolley."""
    p = copy / 'controllers/waiter/tools.py'
    s = p.read_text(encoding='utf-8')
    for old, new in (
            ("        self.tilt = 0.0\n        return True\n", """        self.tilt = 0.0
        self.track, self.lean = [round(self.swing(), 2)], 0.0
        return True
"""),
            ("        speed, turning = plan.start_of_step()[3:]\n", """        speed, turning = plan.start_of_step()[3:]
        x, y, *_ = self.measure()
        now = self.trolley_now()
        self.track.append([round(self.t, 1), round(x, 3), round(y, 3), round(self.lean, 1), round(pair[0], 2), round(now[1], 2) if now else None])
"""),
            ('        self.results.append({"end"', '        print("TRACK", self.track, flush=True)\n        self.results.append({"end"'),
            ("        self.colleague = Colleague(self.trolley_does, self.luck)\n", f"""        for _ in range({only!r}[self.n - 1] - ([0] + {only!r})[self.n - 1]):
            self.colleague = Colleague(self.trolley_does, self.luck)
""" if only else "        self.colleague = Colleague(self.trolley_does, self.luck)\n")):
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s, encoding='utf-8')


def one(name):
    only = AGAIN.get(name[:-6]) if name.endswith(' again') else None
    values = {**JOBS[name], 'SOUPS': str(1 if JOBS[name]['TROLLEY'] == q('none') else len(only) if only else N)}

    def prepare(copy):
        write_down(copy, only)
        if name.startswith('watchman'):
            p = copy / 'controllers/waiter/waiter.py'
            s = p.read_text(encoding='utf-8')
            assert RETURN in s and FORGETS in s
            s = s.replace(RETURN, WATCHMAN)
            if name.endswith('remembers'):              # the assumed grip stays for the next bowls
                s = s.replace(FORGETS, 'plan, grip = None, globals().get("grip", GRIP)')
            p.write_text(s, encoding='utf-8')

    with Run('C7_full_bowl', values, prepare=prepare) as run:
        good = run.wait(r'RESULT.*\n|Traceback[\s\S]*Error.*\n', 3600)
        text = run.output()
    assert good and 'RESULT' in text, text[-2000:]
    bowls = [dict(end=m[2], time=float(m[3]), tilt=float(m[4]), spilled=bool(m[5]), gap=int(m[6]), track=json.loads(k[1].replace('None', 'null'))) for m, k in zip(LINE.finditer(text), TRACK.finditer(text))]
    assert len(bowls) == int(values['SOUPS']), text[-2000:]
    plans = LAST.search(text)
    result = dict(values=values, plans=float(plans[1]) if plans else 0, ms=float(plans[2]) if plans else 0, longest=float(plans[3]) if plans else 0, bowls=bowls)
    found = json.loads(OUT.read_text()) if OUT.exists() else {}
    found[name] = result
    OUT.write_text(json.dumps(found))
    print(line(name, result), flush=True)


def line(name, r, n=None):
    b = r['bowls'][:n]
    t = sorted(x['time'] for x in b if x['end'] == 'served')
    full = sum(x['end'] == 'served' and not x['spilled'] for x in b)
    tilt = sorted(x['tilt'] for x in b)
    return (f"{name:28s} full {full:3d} of {len(b):3d} | touched {sum(x['end'].startswith('touched') for x in b):3d} spilled {sum(x['spilled'] for x in b):3d} late {sum(x['end'] == 'too late' for x in b):2d}"
            f" | {sum(t) / len(t) if t else 0:5.1f} s ({t[0] if t else 0:.1f} to {t[-1] if t else 0:.1f}) | tilt {tilt[len(b) // 2]} max {tilt[-1]} | gap {min(x['gap'] for x in b)} | {r['plans']:.0f} plans {r['ms']:.0f} ms, longest {r['longest']:.0f}")


if __name__ == '__main__':
    found, series = [json.loads(f.read_text()) if f.exists() else {} for f in (OUT, SERIES)]
    if sys.argv[1:] == ['show']:
        for k in JOBS:
            old = series.get(OLD.get(k, k))
            if old:
                print(line(k, old))
                if len(old['bowls']) > 10:
                    print(line('   first ten', old, 10))
            if k in found:
                print(line('   ' + 'present program', found[k]), '| swing at the start', max(b['track'][0] for b in found[k]['bowls']))
        sys.exit()
    for name in sys.argv[1:] or [k for k in JOBS if k not in found]:
        one(name)
