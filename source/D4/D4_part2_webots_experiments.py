import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, re, json

sys.path.insert(0, (ROOT + '/C6'))
import C6_shared_webots_batch as batch

P = ROOT + '/webots_exercises/D4_2_sign_reader'
C = 'sign_reader/sign_reader.py'
T = open(f'{P}/controllers/{C}').read()


def v(dbg=False, **k):
    t = T
    for n, x in k.items():
        t, c = re.subn(rf'(?m)^{n} = \S+', lambda m: f'{n} = {x!r}', t)
        assert c == 1, n
    if dbg:
        t = t.replace(
            "cart.answer(answer, bits)", "cart.answer(answer, bits); print(f'{cart.time:.2f} x={cart.gps.getValues()[0]:.2f} {answer} {bits if bits else 0:x}')"
        )
    return t


A = {'dbg': v(True, QUEUE='newest', NETWORK='binary', LOG='nothing')}
A['1 delivered'] = v()
A['2 newest'] = v(QUEUE='newest')
A['3 int8'] = v(QUEUE='newest', NETWORK='int8')
A['3 binary'] = v(QUEUE='newest', NETWORK='binary')
A['4 log text'] = v(QUEUE='newest', NETWORK='binary', LOG='text')
A['5 small'] = v(QUEUE='newest', NETWORK='binary', LOG='text', PICTURE=80)
A['5 small float'] = v(QUEUE='newest', LOG='text', PICTURE=80)
A['q all best'] = v(NETWORK='binary', LOG='text')
A['q all best small'] = v(NETWORK='binary', LOG='text', PICTURE=80)
for s in (0.5, 0.75, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0):
    A[f's{s} 2'] = v(QUEUE='newest', SPEED=s)
    A[f's{s} 3'] = v(QUEUE='newest', NETWORK='binary', SPEED=s)
    A[f's{s} 4'] = v(QUEUE='newest', NETWORK='binary', LOG='text', SPEED=s)
    A[f's{s} 5'] = v(QUEUE='newest', NETWORK='binary', LOG='text', PICTURE=80, SPEED=s)
if __name__ == '__main__':
    sel = sys.argv[1:]
    A = {k: x for k, x in A.items() if any(k.startswith(q) or k == q for q in sel)}
    R = batch.run(P, C, 'sign_reader.wbt', list(A.items()))
    f = ROOT + '/D4/D4_part2_webots_results.json'
    try:
        J = json.load(open(f))
    except Exception:
        J = {}
    J.update(R)
    json.dump(J, open(f, 'w'), indent=1)
