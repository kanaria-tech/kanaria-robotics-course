"""reward 'top' with pessimistic start values: never learns"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from D2_shared_drawing_helpers import *
from practice import practise

T = Table(-20.0)
practise(T, 1000, 0.1, 0.95, 'top', 1.2, 5)
L = life(np.array(T.q), 200)
print('fgtop max height deg', np.degrees(np.abs(L[:, 0] + PI / 2)).max())
