import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from scene3d import *
from PIL import Image

"""C4_shared_tool_look_at_frames.py out.jpg cols name:frac,frac name.png ..."""
out, cols = sys.argv[1], int(sys.argv[2])
I = []
w, h = 1880 // cols, int(1880 // cols * 0.56)


def put(a):
    s = min(w / a.shape[1], h / a.shape[0])
    a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    o = np.full((h + 4, w + 4, 3), 90, np.uint8)
    o[: a.shape[0], : a.shape[1]] = a
    I.append(o)


for t in sys.argv[3:]:
    if '.' in t.split(':')[0]:
        put(cv2.imread(AS + t))
        continue
    n, fs = t.split(':')
    g = Image.open(GIF + full_name(n + '.gif'))
    for f in fs.split(','):
        g.seek(int(float(f) * (g.n_frames - 1)))
        put(np.asarray(g.convert('RGB'))[..., ::-1])
while len(I) % cols:
    I.append(I[0] * 0)
cv2.imwrite(out, np.vstack([np.hstack(I[k : k + cols]) for k in range(0, len(I), cols)]))
