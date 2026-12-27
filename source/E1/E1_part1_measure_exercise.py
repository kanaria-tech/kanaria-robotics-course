"""Measures the exercise E1_1_flock_with_bad_radio, every setting with ten different starts (START = 1 to 10).
START moves each robot by up to 12 cm to each side, turns it by up to 34 degrees, and lets other messages get lost.
Runs on COPIES of the exercise in a hidden Webots (tools/run_exercise.py). Results: E1_part1_exercise_measured.json

    python3 E1/E1_part1_measure_exercise.py                 all settings that are not measured yet
    python3 E1/E1_part1_measure_exercise.py --table         only prints the table
    python3 E1/E1_part1_measure_exercise.py normal boss     only these
"""

import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
from run_exercise import Run  # noqa: E402

EX = 'E1_1_flock_with_bad_radio'
OUT = HERE / 'E1_part1_exercise_measured.json'
STARTS = range(1, 11)
NOW = ('return news.x, news.y', 'return news.x + news.vx * news.age, news.y + news.vy * news.age')
GUIDE = '        vx += 0.6                                              # a guide knows: go east\n'
WRONG = GUIDE + '    if me.number == 7:\n        vx -= 0.6\n'
S = dict(  # name: (constants, extra changes of flock.py)
    normal=({}, []),
    nosep=(dict(SEPARATION=0.0), []),
    noali=(dict(ALIGNMENT=0.0), []),
    nocoh=(dict(COHESION=0.0), []),
    guides0=(dict(GUIDES=0), []),
    guides1=(dict(GUIDES=1), []),
    guides5=(dict(GUIDES=5), []),
    range15=(dict(RADIO_RANGE=1.5), []),
    boss=(dict(BOSS=True), []),
    boss_dead5=(dict(BOSS=True, BROKEN=5), []),
    boss_dead0=(dict(BOSS=True, BROKEN=0), []),
    dead0=(dict(BROKEN=0), []),
    loss50=(dict(LOSS=0.5), []),
    loss80=(dict(LOSS=0.8), []),
    loss90=(dict(LOSS=0.9), []),
    now=({}, [NOW]),
    now_loss50=(dict(LOSS=0.5), [NOW]),
    now_loss80=(dict(LOSS=0.8), [NOW]),
    now_loss90=(dict(LOSS=0.9), [NOW]),
    now_loss80_keep3=(dict(LOSS=0.8, FORGET=3.0), [NOW]),
    now_boss=(dict(BOSS=True), [NOW]),
    boss_loss80=(dict(BOSS=True, LOSS=0.8), []),
    now_boss_loss80=(dict(BOSS=True, LOSS=0.8), [NOW]),
    wrong_g0=(dict(GUIDES=0), [(GUIDE, WRONG)]),
    wrong_g1=(dict(GUIDES=1), [(GUIDE, WRONG)]),
    wrong_g3=({}, [(GUIDE, WRONG)]),
)


def swap(path, old, new):
    t = path.read_text(encoding='utf-8')
    assert t.count(old) == 1, (path.name, old, t.count(old))
    path.write_text(t.replace(old, new), encoding='utf-8')


def prepare(extra):
    def change(folder):
        for old, new in extra:
            swap(folder / 'controllers/flock/flock.py', old, new)
        # one more line in the report: where everybody is at the end, and when each one crossed the line
        swap(
            folder / 'controllers/judge/judge.py',
            '        print("End of the report.")\n',
            '        print("XEND", [[round(p[0], 2), round(p[1], 2)] for p in self.pos], "TIMES", [[k, round(v, 2)] for k, v in self.crossed.items()])\n'
            '        print("End of the report.")\n',
        )

    return change


def one(job):
    name, start = job
    const, extra = S[name]
    for _ in range(3):  # Webots may fail to start when the computer is very busy
        try:
            with Run(EX, {k: str(v) for k, v in {**const, 'START': start}.items()}, prepare=prepare(extra)) as run:
                run.wait('End of the report', 400)
                t = run.output()
        except (Exception, SystemExit) as problem:
            print('again', name, start, repr(problem)[:200], flush=True)
            continue
        m = re.search(r'Over the line +(\d+) of (\d+)', t)
        x = re.search(r'XEND (\[.*\]) TIMES (\[.*\])', t)
        if m and x:
            times = dict(json.loads(x[2]))
            return name, start, dict(
                over=int(m[1]), crew=int(m[2]), last=max(times.values()) if m[1] == m[2] else None, times=times, end=json.loads(x[1]),
                bumps=int(re.search(r'Bumps +(\d+)', t)[1]), far=float(re.search(r'farthest robot ([\d.]+)', t)[1]),
            )
    return name, start, None


def table(d):
    print(f'{"setting":18}{"start 1":>24}   all starts: over the line | all arrived | last one, mean (min-max) | bumps mean (min-max) | farthest mean (min-max)')
    for name in S:
        r = d.get(name, {})
        if not r:
            continue
        v = [r[k] for k in sorted(r, key=int)]
        a = v[0] if '1' in r else None
        full = [q for q in v if q['over'] == q['crew']]
        f = lambda z, p=0: f'{mean(z):.{p}f} ({min(z):.{p}f}-{max(z):.{p}f})' if z else '-'
        first = f"{a['over']}/{a['crew']} {a['last'] or 0:.0f}s {a['bumps']}b {a['far']}m" if a else ''
        print(f'{name:18}{first:>24}   {f([q["over"] for q in v], 1):>16} | {len(full):2}/{len(v)} | {f([q["last"] for q in full], 0):>14} | {f([q["bumps"] for q in v], 1):>18} | {f([q["far"] for q in v], 1)}')


if __name__ == '__main__':
    d = json.loads(OUT.read_text()) if OUT.exists() else {}
    args = [a for a in sys.argv[1:] if not a.startswith('-')]
    if '--table' not in sys.argv:
        jobs = [(n, s) for s in STARTS for n in (args or S) if str(s) not in d.get(n, {})]
        with ThreadPoolExecutor(2) as pool:
            for k, (n, s, r) in enumerate(pool.map(one, jobs)):
                if r is None:
                    print('NO REPORT', n, s, flush=True)
                    continue
                d.setdefault(n, {})[str(s)] = r
                OUT.write_text(json.dumps(d))
                if k % 20 == 0:
                    print(k, 'of', len(jobs), n, s, r['over'], r['last'], r['bumps'], flush=True)
    table(d)
