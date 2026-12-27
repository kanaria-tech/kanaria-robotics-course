"""C5_shared_tool_look_at_gif_frames.py out.jpg gif k1,k2.. [gif ks ...] : frames as a contact sheet"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, cv2, numpy as np
from PIL import Image

o = sys.argv[1]
rows = []
for f, ks in zip(sys.argv[2::2], sys.argv[3::2]):
    im = Image.open(f if '/' in f else (ROOT + '/animations/') + f)
    r = []
    for k in ks.split(','):
        im.seek(min(int(k), im.n_frames - 1))
        a = np.array(im.convert('RGB'))
        r.append(cv2.resize(a, (620, int(a.shape[0] * 620 / a.shape[1])), interpolation=cv2.INTER_AREA)[..., ::-1])
    rows.append(np.hstack([np.pad(x, ((4, 4), (4, 4), (0, 0)), constant_values=120) for x in r]))
W = max(r.shape[1] for r in rows)
cv2.imwrite(o, np.vstack([np.pad(r, ((0, 0), (0, W - r.shape[1]), (0, 0))) for r in rows]), [1, 85])
