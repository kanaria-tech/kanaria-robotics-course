import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

# B1_shared_tool_look_at_gif_frames.py out.jpg scale n name...   shows n frames of every gif
import cv2, numpy as np, sys

out, sc, n = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
o = []
for nm in sys.argv[4:]:
    c = cv2.VideoCapture(f'animations/b1_{nm}.gif')
    f = []
    while 1:
        ok, x = c.read()
        if not ok:
            break
        f.append(x)
    r = [cv2.resize(f[int(i * (len(f) - 1) / max(1, n - 1))] if n > 1 else f[0], None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA) for i in range(n)]
    o.append(np.hstack(r))
    print(nm, len(f))
w = max(x.shape[1] for x in o)
cv2.imwrite(out, np.vstack([cv2.copyMakeBorder(x, 0, 6, 0, w - x.shape[1], cv2.BORDER_CONSTANT, value=(90, 90, 90)) for x in o]))
