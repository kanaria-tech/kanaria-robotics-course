import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import cv2, numpy as np, sys


def fr(n, ks):
    c = cv2.VideoCapture(f'{ROOT}/animations/{n}.gif')
    F = []
    while True:
        ok, f = c.read()
        if not ok:
            break
        F.append(f)
    return [cv2.resize(F[min(len(F) - 1, int(k * len(F)))], (780, int(780 * F[0].shape[0] / F[0].shape[1])), interpolation=cv2.INTER_AREA) for k in ks]


ks = [float(x) for x in sys.argv[2].split(',')]
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(fr(n, ks)) for n in sys.argv[3:]]))
