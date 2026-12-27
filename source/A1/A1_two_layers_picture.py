"""Picture "a main slide and its Go deeper slide" for the slide "Two layers" (made from the finished deck).

First build and render the deck:   node A1/A1_deck.js ; tools/render.sh decks/A1_What_a_Robot_Is.pptx
Then:                              .venv/bin/python A1/A1_two_layers_picture.py        and build the deck again
"""

import os, subprocess, tempfile

from PIL import Image, ImageDraw, ImageFilter
from pptx import Presentation

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DECK = 'A1_What_a_Robot_Is'
PDF = f'{ROOT}/../work/render/{DECK}/{DECK}.pdf'

# FIGURE A1_opening_two_layers.png
#        A1, "Two layers: one for everybody, one for the curious" | opening | book: Figure layers
texts = [[x.text_frame.text for x in s.shapes if x.has_text_frame] for s in Presentation(f'{ROOT}/decks/{DECK}.pptx').slides]
main = next(i for i, t in enumerate(texts, 1) if 'A robot senses, decides and acts' in t)
deep = next(i for i, t in enumerate(texts, 1) if any(x.startswith('The official definition says') for x in t))

W, H = 1240, 800
page = Image.new('RGB', (W, H), 'white')


def slide(no, width):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdftoppm', '-png', '-r', '150', '-f', str(no), '-l', str(no), PDF, d + '/s'], check=True)
        im = Image.open(d + '/' + os.listdir(d)[0]).convert('RGB')
    return im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)


def put(im, x, y):
    """the slide with a soft shadow and a thin edge"""
    sh = Image.new('L', (W, H), 0)
    ImageDraw.Draw(sh).rectangle([x + 4, y + 8, x + im.width + 4, y + im.height + 8], fill=110)
    page.paste((23, 33, 43), (0, 0), sh.filter(ImageFilter.GaussianBlur(12)))
    page.paste(im, (x, y))
    ImageDraw.Draw(page).rectangle([x, y, x + im.width, y + im.height], outline=(201, 210, 218), width=2)


a, b = slide(main, 690), slide(deep, 690)
put(b, 530, 404)
put(a, 16, 12)
# ring around the button on the main slide, arrow to the deep slide
d = ImageDraw.Draw(page)
k = 690 / 13.333
x0, y0, x1, y1 = 16 + 7.75 * k, 12 + 6.93 * k, 16 + 11.15 * k, 12 + 7.42 * k
d.rounded_rectangle([x0 - 6, y0 - 5, x1 + 6, y1 + 5], 14, outline=(91, 81, 184), width=6)
d.line([(465, y1 + 5), (465, 600), (505, 600)], fill=(91, 81, 184), width=9, joint='curve')
d.polygon([(497, 578), (497, 622), (532, 600)], fill=(91, 81, 184))
page.save(f'{ROOT}/pictures/A1_opening_two_layers.png', optimize=True)
print('main slide', main, '| deep slide', deep)
