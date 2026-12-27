import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, re

sys.path.insert(0, (ROOT + '/C6'))
import C6_shared_webots_batch as batch

B = ROOT + '/webots_exercises/E5_which_weed'
src = open(B + '/controllers/weeder/weeder.py').read()


def st(**k):
    s = src
    for n, v in k.items():
        s, c = re.subn(rf'(?m)^{n} = \S+', lambda m: f'{n} = {v!r}', s)
        assert c == 1
    return s


A = dict(LEAD=0.15)
C = dict(LEAD=0.15, CUT=0.87)
V = {
    '0 delivered': st(),
    '1 lead': st(**A),
    '2 cut .3': st(LEAD=0.15, CUT=0.3),
    '2 cut .7': st(LEAD=0.15, CUT=0.7),
    '2 cut .87': st(**C),
    '2 cut .95': st(LEAD=0.15, CUT=0.95),
    '3 speed .25': st(**C, SPEED=0.25),
    '3 speed 1': st(**C, SPEED=1.0),
    '3 speed 2': st(**C, SPEED=2.0),
    '4 nozzle 30': st(**C, NOZZLE=30),
    '4 nozzle 5': st(**C, NOZZLE=5),
    '5 rows': st(**C, ROWS=True),
    '5 rows nozzle 5': st(**C, ROWS=True, NOZZLE=5),
    '6 kill 2 cut .87': st(**C, KILL=2),
    '6 kill 2 cut .5': st(LEAD=0.15, KILL=2),
    '6 kill 2 cut .17': st(LEAD=0.15, CUT=0.17, KILL=2),
}
Y = {'7 young': st(**C), '7 young rows': st(**C, ROWS=True)}
if __name__ == '__main__':
    w, v = ('young_bed.wbt', Y) if sys.argv[1] == 'y' else ('bed.wbt', V)
    if len(sys.argv) > 2:
        v = {k: x for k, x in v.items() if any(k.startswith(a) for a in sys.argv[2:])}
    batch.run(B, 'weeder/weeder.py', w, list(v.items()))
