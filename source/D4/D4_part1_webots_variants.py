"""Exercise D4_1_small_brain in Webots, every number of the slides again, with tools/run_exercise.py (hidden Webots, a copy of the exercise).

    .venv/bin/python D4/D4_part1_webots_variants.py                all settings, experiment 6 with six numbers, experiment 7 (about 60 runs)
    .venv/bin/python D4/D4_part1_webots_variants.py luck           14 settings with other values of SEED (other pauses, other noise of the sensors): 20 each, only 'both 4 range 4' with 9 and 'calc 20' with 10
    .venv/bin/python D4/D4_part1_webots_variants.py calc           only the settings whose name starts with this word

Result: D4/D4_part1_webots_variants.json. Settings that are already in the file do not run again.
The file notes the program with which it was measured. After a change of the program move the old file away first."""

import hashlib, json, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from run_exercise import Run

NAME, OUT = 'D4_1_small_brain', ROOT / 'D4' / 'D4_part1_webots_variants.json'
S = {'as delivered': {}}
for b in (8, 6, 5, 4, 3, 2):
    S[f'weights {b}'] = dict(WEIGHT_BITS=b)
for b in (8, 5, 4, 3):
    S[f'both {b}'] = dict(WEIGHT_BITS=b, VALUE_BITS=b)
for r in (0.5, 0.25, 2, 4, 8, 16):
    S[f'both 8 range {r}'] = dict(WEIGHT_BITS=8, VALUE_BITS=8, RANGE=r)
for r in (0.5, 0.25, 1.5, 2, 4):
    S[f'both 4 range {r}'] = dict(WEIGHT_BITS=4, VALUE_BITS=4, RANGE=r)
for c in (8, 10, 16, 18, 20, 22, 24, 26, 30):
    S[f'calc {c}'] = dict(CALCULATION_MS=c)
for p in (20, 30, 40, 50, 60, 80):
    S[f'loop {p}'] = dict(LOOP_MS=p)
for e in (1.0, 2.0):
    for p in (50, 80, 100, 120, 150, 200):
        S[f'pause {p} every {e}'] = dict(PAUSE_MS=p, PAUSE_EVERY=e)
for k in range(1, 7):
    S[f'test {k}'] = dict(PAUSE_MS=150, PAUSE_EVERY=2.0, SEED=k)  # experiment 6 of the panel
for k in range(1, 8):
    S[f'own rulers seed {k}'] = dict(WEIGHT_BITS=3, SEED=k)  # experiment 7: a ruler for every neuron
LUCK = {f'luck {p} every {e} seed {k}': dict(PAUSE_MS=p, PAUSE_EVERY=e, SEED=k) for p, e in ((120, 1.0), (150, 2.0), (120, 2.0), (80, 1.0)) for k in range(100, 120)}
LUCK |= {f'luck {n} seed {k}': dict(S[n], SEED=k) for n in ('as delivered', 'weights 5', 'weights 4', 'weights 3', 'both 8 range 16', 'both 8 range 0.25', 'both 4', 'both 4 range 2',
                                                            'both 4 range 4', 'calc 20')
         for k in range(100, {'both 4 range 4': 109, 'calc 20': 110}.get(n, 120))}


def own_rulers(copy):
    p = copy / 'controllers' / 'small_brain' / 'small_brain.py'
    t = p.read_text(encoding='utf-8')
    for a, b in (('[max(abs(w) for row in layer for w in row) for layer in WEIGHTS]', '[[max(abs(w) for w in row) for row in layer] for layer in WEIGHTS]'),
                 ('for w in row] for row in layer]\n', 'for w in row] for row, big in zip(layer, bigs)]\n'),
                 ('for layer, big in zip(WEIGHTS, LARGEST_WEIGHTS)]', 'for layer, bigs in zip(WEIGHTS, LARGEST_WEIGHTS)]')):
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t, encoding='utf-8')


def program():
    folder = ROOT / 'webots_exercises' / NAME
    return hashlib.sha1(b''.join((folder / f).read_bytes() for f in ('controllers/small_brain/small_brain.py', 'controllers/small_brain/tools.py', 'worlds/small_brain.wbt'))).hexdigest()


def one(item):
    name, v = item
    with Run(NAME, {k: str(x) for k, x in v.items()}, prepare=own_rulers if name.startswith('own') else None) as run:
        ok = run.wait('End of the report', 240)
        t = run.output()
    if not ok:
        return name, dict(error=t[-400:])
    o = dict(v)
    m = re.search(r'Calculation: ([\d.]+) ms on average, (\d+) ms at worst, (\d+) answers', t)
    o.update(average=float(m[1]), worst=int(m[2]), answers=int(m[3]))
    m = re.search(r'FELL after ([\d.]+) s', t)
    o['fell'] = float(m[1]) if m else None
    m = re.search(r'Average lean ([\d.]+) degrees, largest lean (\d+) degrees', t)
    o['lean'], o['largest'] = (float(m[1]), int(m[2])) if m else (None, None)
    o['bytes'] = int(re.search(r'bits: (\d+) bytes', t)[1])
    return name, o


if __name__ == '__main__':
    sel = sys.argv[1:]
    todo = {k: v for k, v in (LUCK if 'luck' in sel else S).items() if not sel or 'luck' in sel or any(k.startswith(q) for q in sel)}
    J = json.loads(OUT.read_text()) if OUT.exists() else {}
    if J.setdefault('program', program()) != program():
        sys.exit('The numbers in the file come from another version of the program. Move the file away first.')
    todo = {k: v for k, v in todo.items() if k not in J or 'error' in J[k]}
    with ThreadPoolExecutor(1) as pool:
        for k, r in pool.map(one, todo.items()):
            J[k] = r
            OUT.write_text(json.dumps(J, indent=1))
            print(k, r, flush=True)
