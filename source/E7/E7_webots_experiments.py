"""All experiments of the exercise E7_help_at_the_elbow in a hidden Webots, each with GROUP = 1 to 5 (other pauses and other noise, and with
twelve people also other people). One Webots after the other: one session for each group, and the world is loaded again for each setting.
Writes E7_webots.json with every single run.      .venv/bin/python E7/E7_webots_experiments.py [name of a setting ...]"""
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools')]
from run_exercise import Run, set_constant

ONE = re.compile(r'effort ([\d.]+) Nm with the sleeve, ([\d.]+) Nm without: ([+-]\d+) % \| own part of the lifting work (\d+|-) % \| boxes on the shelf (\d+) of 12, too high (\d+), too low (\d+), '
                 r'not picked up (\d+) \| bare arm (\d+) \| hand opens at ([\d.]+) deg in the last lift \| cuff (\d+) N \| battery ([\d.]+) J per lift')
KEYS = ('effort', 'bare', 'change', 'own', 'boxes', 'high', 'low', 'none', 'bare_boxes', 'open', 'cuff', 'joule')
ALL = re.compile(r'(\d+) people: ([+-]\d+) % on average, 95 % interval ([+-]\d+) to ([+-]\d+) % \| from ([+-]\d+) to ([+-]\d+) % \| more effort for (\d+)')
END = re.compile(r'than that of the arm without\.|more effort for \d+')
W = {'STRENGTH': 8.0, 'HELP': 0.7}
TWELVE = {'PEOPLE': 12}
SETS = {
    'as delivered': {}, 'off': {'HELP': 0.0},
    'late 0.1': {'LATE': 0.1}, 'late 0.2': {'LATE': 0.2}, 'late 0.3': {'LATE': 0.3}, 'late 0.4': {'LATE': 0.4}, 'late 0.5': {'LATE': 0.5}, 'late 0.6': {'LATE': 0.6},
    'help 0.35': {'HELP': 0.35}, 'help 0.65': {'HELP': 0.65}, 'help 0.75': {'HELP': 0.75}, 'help 0.9': {'HELP': 0.9},
    'movement': {'LISTEN': 'movement'}, 'spring': {'LISTEN': 'spring'}, 'movement 0.35': {'LISTEN': 'movement', 'HELP': 0.35}, 'spring 0.35': {'LISTEN': 'spring', 'HELP': 0.35},
    'empty 0.35': {'HELP': 0.35, 'BATTERY': 11}, 'empty 0.5': {'BATTERY': 11},
    'training same': W, 'training needed': dict(W, AS_NEEDED=True),
    'twelve': TWELVE, 'twelve fitted': dict(TWELVE, FITTED=True), 'twelve movement': dict(TWELVE, LISTEN='movement'), 'twelve own': dict(TWELVE, LISTEN='own'),
}
OWN = '    return share * arm.heavy if arm.speed > 10 else 0.0\n'       # 'twelve own': the example of the README takes the place of this line in own_rule()
EXAMPLE = '    return min(8.0, max(share * arm.heavy if arm.speed > 10 else 0.0, share / (1 - share) * arm.muscle))\n'
GROUPS = (1, 2, 3, 4, 5)
AGAIN = '''import os
from controller import Supervisor
s = Supervisor()
while s.step(40) != -1:
    if os.path.exists(%r):
        os.remove(%r)
        s.worldReload()
'''


def read(out):
    """The report of one run -> dict"""
    rows = [dict(zip(KEYS, (None if x == '-' else float(x) for x in r))) for r in ONE.findall(out)]
    if not rows:
        return None
    for x in rows:
        x['change'] = 100 * (x['effort'] / x['bare'] - 1)          # finer than the printed whole number
    mean = lambda k: sum(x[k] for x in rows if x[k] is not None) / max(1, sum(x[k] is not None for x in rows))
    r = {k: mean(k) for k in KEYS}
    m = ALL.search(out)
    if m:
        r.update(zip(('people', 'mean', 'low95', 'high95', 'best', 'worst', 'harder'), map(float, m.groups())))
        r.update(all=[x['change'] for x in rows], each=[x['boxes'] for x in rows], cuff=max(x['cuff'] for x in rows))
    else:
        r['lifts'] = re.search(r'Lift by lift: (.*)', out)[1]
    return r


def session(group, names):
    """All these settings in one Webots. Yields (name, result)."""
    def prepare(copy):
        go = str(copy / 'go')
        (copy / 'controllers/again').mkdir()
        (copy / 'controllers/again/again.py').write_text(AGAIN % (go, go), encoding='utf-8')
        with open(next((copy / 'worlds').glob('*.wbt')), 'a', encoding='utf-8') as f:
            f.write('\nRobot { name "again" controller "again" supervisor TRUE }\n')
        change(copy, names[0])

    def change(copy, name):
        program = 'controllers/sleeve/sleeve.py'
        assert plain.count('\n' + OWN) == 1
        (copy / program).write_text(plain.replace('\n' + OWN, '\n' + EXAMPLE), encoding='utf-8')
        for k, v in dict(SETS[name], GROUP=group).items():
            set_constant(copy, k, json.dumps(v) if isinstance(v, str) else repr(v))

    plain = (ROOT / 'webots_exercises/E7_help_at_the_elbow/controllers/sleeve/sleeve.py').read_text(encoding='utf-8')
    with Run('E7_help_at_the_elbow', prepare=prepare, options=['--no-rendering']) as run:
        at = 0
        for i, name in enumerate(names):
            if i:
                change(run.copy, name)
                (run.copy / 'go').touch()
            t = time.time()
            while time.time() - t < 200 and run.running():
                out = run.output()[at:]
                if END.search(out) or 'Traceback' in out:
                    break
                time.sleep(0.3)
            time.sleep(0.3)
            whole = run.output()
            out, at = whole[at:], len(whole)
            r = read(out)
            print(f'{name:16s} group {group}  {time.time() - t:4.0f} s ', {k: round(v, 1) for k, v in r.items() if isinstance(v, float)} if r else 'NO REPORT ' + out[-800:], flush=True)
            if not r:
                return
            yield name, r


OUT = Path(__file__).with_name('E7_webots.json')

if __name__ == '__main__':                                  # only the runs that are missing: delete E7_webots.json by hand to start again
    res = json.loads(OUT.read_text()) if OUT.exists() else {}
    for g in GROUPS:
        names = [n for n in sys.argv[1:] or SETS if str(g) not in res.get(n, {})]
        for n, r in session(g, names) if names else ():
            res.setdefault(n, {})[str(g)] = r
            OUT.write_text(json.dumps(res, indent=1))
    for n, d in res.items():
        f = lambda k: f"{sum(r[k] for r in d.values()) / len(d):6.1f} ({min(r[k] for r in d.values()):.0f} to {max(r[k] for r in d.values()):.0f})"
        print(f"{n:16s} change {f('change')}  own {f('own')}  boxes {f('boxes')} high {f('high')} low {f('low')} none {f('none')} bare {f('bare_boxes')}  opens {f('open')}  cuff {f('cuff')}  J {f('joule')}"
              + (f"  worst {f('worst')} more effort {f('harder')}" if 'worst' in d['1'] else ''))
