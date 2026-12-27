"""Figures of the book chapter E7: the opening picture, still pictures of the slides, single frames of the animations.

    .venv/bin/python E7/E7_book_figures.py            after the animations and the pictures

The list of the figures is read from the chapter. Output: ../book/fig/E7/"""

import os
import re
import shutil

from PIL import Image, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(os.path.dirname(ROOT), 'book')
OUT = BOOK + '/fig/E7/'
os.makedirs(OUT, exist_ok=True)
FRAMES = {'opening_three_arms': 31, 'topic3_first_lift': 23, 'topic4_pivot': 9, 'topic5_groups': -1}  # the other animations: frame 0

text = open(BOOK + '/chapters/E7.tex', encoding='utf-8').read()
names = [n for m in re.finditer(r'\\fig(?:\[[^\]]*\])?\{([^}]*)\}|\\figtwo(?:\[[^\]]*\])?\{([^}]*)\}\{([^}]*)\}|includegraphics\[[^\]]*\]\{([^}]*)\}', text) for n in m.groups() if n]
shutil.copy(ROOT + '/pictures/E7_title_picture.jpg', OUT + 'hero.jpg')
for n in names:
    b, ext = n.rsplit('.', 1)
    if ext == 'jpg':
        shutil.copy(f'{ROOT}/pictures/E7_{n}', OUT + n)
        continue
    still, moving = f'{ROOT}/pictures/E7_{n}', f'{ROOT}/animations/E7_{b}.gif'
    im = Image.open(still if os.path.exists(still) else moving)
    if im.format == 'GIF':
        im.seek(FRAMES.get(b, 0) % im.n_frames)
    im = im.convert('RGB')
    box = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > 6 else 0).getbbox()  # without the white border
    im = im.crop((max(0, box[0] - 8), max(0, box[1] - 8), min(im.width, box[2] + 8), min(im.height, box[3] + 8)))
    im.quantize(200, dither=Image.Dither.NONE).save(OUT + n, optimize=True)
print(len(names) + 1, 'files in book/fig/E7')
