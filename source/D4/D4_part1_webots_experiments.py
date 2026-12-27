import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, re, json

sys.path.insert(0, (ROOT + '/C6'))
import C6_shared_webots_batch as batch

P = ROOT + '/webots_exercises/D4_1_small_brain'
C = 'small_brain/small_brain.py'
T = open(f'{P}/controllers/{C}').read()


def v(**k):
    t = T
    for n, x in k.items():
        t, c = re.subn(rf'(?m)^{n} = [^ #]+', f'{n} = {x}', t)
        assert c == 1, n
    return t


A = {'as delivered': v()}
for b in (8, 6, 5, 4, 3, 2):
    A[f'weights {b}'] = v(WEIGHT_BITS=b)
for b in (8, 5, 4, 3):
    A[f'both {b}'] = v(WEIGHT_BITS=b, VALUE_BITS=b)
for r in (0.5, 0.25, 8, 16):
    A[f'both 8 range {r}'] = v(WEIGHT_BITS=8, VALUE_BITS=8, RANGE=r)
for r in (0.5, 2, 4):
    A[f'both 4 range {r}'] = v(WEIGHT_BITS=4, VALUE_BITS=4, RANGE=r)
for c in (8, 15, 20, 25, 30):
    A[f'calc {c}'] = v(CALCULATION_MS=c)
for p in (20, 30, 40, 50, 60, 80):
    A[f'loop {p}'] = v(LOOP_MS=p)
for e in ('1.0', '2.0'):
    for p in (50, 80, 100, 120, 150, 200):
        A[f'pause {p} every {e}'] = v(PAUSE_MS=p, PAUSE_EVERY=e)
sel = sys.argv[1:]
A = {k: x for k, x in A.items() if not sel or any(k.startswith(q) for q in sel)}
R = batch.run(P, C, 'small_brain.wbt', list(A.items()))
f = ROOT + '/D4/D4_part1_webots_results.json'
try:
    J = json.load(open(f))
except Exception:
    J = {}
J.update(R)
json.dump(J, open(f, 'w'), indent=1)
