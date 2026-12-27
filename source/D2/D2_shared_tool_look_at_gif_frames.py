import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import cv2, numpy as np, sys

G = ROOT + '/'
o = []
n = 4
for a in sys.argv[1:]:
    p = G + ('animations/d2_' + a + '.gif')
    c = cv2.VideoCapture(p)
    f = []
    while True:
        k, x = c.read()
        if not k:
            break
        f.append(x)
    w = 420
    r = [cv2.resize(f[int(i * (len(f) - 1) / (n - 1))], (w, int(w * f[0].shape[0] / f[0].shape[1])), interpolation=cv2.INTER_AREA) for i in range(n)]
    o.append(np.hstack(r))
cv2.imwrite('/tmp/robotics/D2/s.jpg', np.vstack(o), [1, 88])
