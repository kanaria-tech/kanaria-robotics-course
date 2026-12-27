#!/usr/bin/env python3
"""contact.py <name of the rendered deck> : overview pages, 18 slides each -> work/render/<deck>/overview-NN.jpg. Run render.sh first."""
import glob, os, sys
from PIL import Image, ImageDraw
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../work/render', sys.argv[1])
for f in glob.glob(O + '/overview-*.jpg'): os.remove(f)
fs = sorted(glob.glob(O + '/s-*.png')); W, H, N = 660, 371, 18
for g in range(0, len(fs), N):
    page = Image.new('RGB', (3 * W + 20, 6 * (H + 10)), (90, 90, 90))
    for k, f in enumerate(fs[g:g + N]):
        page.paste(Image.open(f).convert('RGB').resize((W, H), Image.LANCZOS), ((k % 3) * (W + 10), (k // 3) * (H + 10)))
    page.save(O + '/overview-%02d.jpg' % (g // N + 1), quality=88)
print(len(fs), 'slides', os.path.normpath(O))
