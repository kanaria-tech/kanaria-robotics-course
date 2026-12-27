"""Renders the small pictures for the cup finder and writes them to the folder for temporary files.
Use: python3 C2/C2_part2_synthetic_images_make.py            all sets, about 2 minutes
Every set has its own start number, so no test picture is ever a training picture."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C2_part2_synthetic_images import *
import time

OUT = '/tmp/robotics/C2/'
SETS = [  # name, kind, number of pictures, start number, kinds of variety switched off
    ('clean', 'clean', 6000, 1, ()),
    ('random', 'random', 6000, 2, ()),
    ('real_train', 'real', 800, 3, ()),
    ('test_clean', 'clean', 800, 101, ()),
    ('test_random', 'random', 800, 102, ()),
    ('test_real', 'real', 800, 103, ()),
    ('test_room2', 'room2', 800, 104, ()),
] + [('no_' + k, 'random', 6000, 2, (k,)) for k in ('surfaces', 'light', 'things', 'camera', 'sensor')]

if __name__ == '__main__':
    s = Scene(64, 64, 2)
    for name, kind, n, seed, off in SETS:
        r = np.random.default_rng(seed)
        X = np.zeros((n, 64, 64, 3), np.uint8)
        Y = np.zeros((n, 2), np.float32)
        t = time.time()
        for i in range(n):
            X[i], Y[i] = s.sample(r, kind, off=off)
        print(name, n, 'pictures,', round((time.time() - t) / n * 1000, 1), 'ms per picture', flush=True)
        np.savez(OUT + f'cup_{name}.npz', X=X, Y=Y)
