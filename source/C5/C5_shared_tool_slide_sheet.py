import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from PIL import Image

d, o = sys.argv[1:3]
ims = [Image.open(f'/tmp/robotics/C5/{d}/s-{int(k):02d}.jpg') for k in sys.argv[3:]]
w, h = ims[0].size
n = (len(ims) + 1) // 2
c = Image.new('RGB', (2 * w + 12, n * (h + 12)), (90, 90, 90))
[c.paste(m, ((i % 2) * (w + 12), (i // 2) * (h + 12))) for i, m in enumerate(ims)]
c.save(o, quality=88)
