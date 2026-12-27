import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from E5_webots_experiments import *

X = "\nprint('DEAD', ' '.join(t['n'] for t in bed.truth if t.get('dead')))\nprint('SPOTS', ' '.join('%.3f,%.3f,%.3f,%.3f' % s for s in bed.spots), flush=True)\n"
f = lambda v: {k: x.replace("bed.report()", "bed.report()" + X) for k, x in v.items()}
if sys.argv[1] == 'b':
    batch.run(B, 'weeder/weeder.py', 'bed.wbt', list(f({k: V[k] for k in ('0 delivered', '1 lead', '2 cut .87', '5 rows')}).items()))
else:
    batch.run(B, 'weeder/weeder.py', 'young_bed.wbt', list(f(Y).items()))
