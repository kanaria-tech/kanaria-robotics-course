"""pic.py: make a print figure from an animation or picture of a deck.
  pic.py sheet A2_1 s08_a                      -> /tmp/robotics/book_A2_1/s08_a_sheet.jpg : 12 numbered frames of the animation, to choose from
  pic.py frame A2_1 s08_a 34 [--crop x0,y0,x1,y1] [--out name]     -> fig/A2_1/s08_a_f34.png  (crop as fractions 0..1)
  pic.py strip A2_1 s08_a 0,20,40,60 --cols 2 [--crop ...] [--abc] [--out name] -> fig/A2_1/s08_a_strip.png, frames side by side
  pic.py crop  A2_1 s08_b.png --crop ... [--out name]
Writes JPEG (quality 92) instead of PNG when the picture is photo-like (3D render). Prints the final file name."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, os
from PIL import Image, ImageDraw, ImageFont

B = ROOT + '/Book/fig/'
a = sys.argv[1:]
opt = {}
pos = []
i = 0
while i < len(a):
    if a[i].startswith('--'):
        if a[i] == '--abc':
            opt['abc'] = True
            i += 1
        else:
            opt[a[i][2:]] = a[i + 1]
            i += 2
    else:
        pos.append(a[i])
        i += 1
cmd, tag, name = pos[:3]
F = B + tag + '/'
fr = lambda g, k: (g.seek(min(int(k), g.n_frames - 1)), g.convert('RGB').copy())[1]


def crop(im):
    if 'crop' not in opt:
        return im
    x0, y0, x1, y1 = map(float, opt['crop'].split(','))
    w, h = im.size
    return im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))


def save(im, base):
    im = im.convert('RGB')
    n = im.getcolors(200000)
    photo = n is None
    base = opt.get('out', base).rsplit('.', 1)[0]
    q = F + base + ('.jpg' if photo else '.png')
    im.save(q, quality=92, subsampling=0) if photo else im.save(q)
    print(q, im.size)


font = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
if cmd == 'sheet':
    g = Image.open(F + name + '.gif')
    n = g.n_frames
    ks = sorted({round(j * (n - 1) / 11) for j in range(12)})
    T = 420
    ims = [fr(g, k).resize((T, int(T * g.size[1] / g.size[0]))) for k in ks]
    h = ims[0].size[1]
    s = Image.new('RGB', (4 * T, (h + 6) * ((len(ims) + 3) // 4)), 'white')
    for j, (k, im) in enumerate(zip(ks, ims)):
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 52, 26), fill='black')
        d.text((5, 3), str(k), font=font(18), fill='yellow')
        s.paste(im, (j % 4 * T, j // 4 * (h + 6)))
    os.makedirs('/tmp/robotics/book_' + tag, exist_ok=True)
    q = f'/tmp/robotics/book_{tag}/{name}_sheet.jpg'
    s.save(q, quality=85)
    print(q, 'frames', n, 'size', g.size)
elif cmd == 'frame':
    save(crop(fr(Image.open(F + name + '.gif'), pos[3])), f'{name}_f{pos[3]}')
elif cmd == 'crop':
    save(crop(Image.open(F + name)), name.rsplit('.', 1)[0] + '_c')
elif cmd == 'strip':
    g = Image.open(F + name + '.gif')
    ims = [crop(fr(g, k)) for k in pos[3].split(',')]
    c = int(opt.get('cols', 2))
    w, h = ims[0].size
    gap = max(10, w // 60)
    r = (len(ims) + c - 1) // c
    s = Image.new('RGB', (c * w + (c - 1) * gap, r * h + (r - 1) * gap), 'white')
    for j, im in enumerate(ims):
        if opt.get('abc'):
            d = ImageDraw.Draw(im)
            z = max(22, w // 26)
            d.rectangle((0, 0, z * 1.5, z * 1.5), fill='white')
            d.text((z * 0.35, z * 0.12), 'abcdefghij'[j], font=font(z), fill='#17212B')
        s.paste(im, (j % c * (w + gap), j // c * (h + gap)))
    if s.size[0] > 2600:
        s = s.resize((2600, int(s.size[1] * 2600 / s.size[0])), Image.LANCZOS)
    save(s, name + '_strip')
