"""Pictures of the chapter E8: takes the finished pictures of the deck, stills of the animations and two parts of the control panel.

    .venv/bin/python E8/E8_book_figures.py        ->  ../book/fig/E8/"""

import sys
from pathlib import Path

from PIL import Image, ImageSequence

HERE = Path(__file__).resolve().parent.parent
OUT = HERE.parent / 'book' / 'fig' / 'E8'
OUT.mkdir(parents=True, exist_ok=True)
SAME = ['opening_bookworm', 'opening_exploded', 'topic1_versions', 'topic1_guess', 'topic1_plan', 'topic1_order', 'topic2_weight', 'topic2_ramp', 'topic2_battery', 'topic2_sixty', 'topic2_reserve', 'topic2_volts', 'topic2_turns',
        'topic2_tracks', 'topic3_steps', 'topic3_wiring', 'topic3_check', 'topic4_tree', 'topic4_plug', 'topic4_drift', 'topic4_string', 'topic4_back', 'topic5_curve', 'G1_motor', 'G2_power', 'G3_methods', 'G4_loop',
        'G5_earth', 'G6_chain', 'G10_job']
for n in SAME:
    im = Image.open(HERE / 'pictures' / f'E8_{n}.png')
    if im.mode == 'RGBA':
        base = Image.new('RGB', im.size, (255, 255, 255))
        base.paste(im, mask=im.split()[3])
        im = base
    im.convert('RGB').save(OUT / f'{n}.png', optimize=True)
Image.open(HERE / 'pictures' / 'E8_title_picture.jpg').convert('RGB').save(OUT / 'hero.jpg', quality=88)
for n in ('topic4_push',):
    Image.open(HERE / 'pictures' / f'E8_{n}.jpg').convert('RGB').save(OUT / f'{n}.jpg', quality=90)
for gif, frame, name in (('topic2_restart', -1, 'topic2_restart.jpg'), ('topic3_wheels_up', 0, 'topic3_wheels_up.jpg'), ('topic4_left', 0, 'topic4_left.png')):
    fr = [f.convert('RGB') for f in ImageSequence.Iterator(Image.open(HERE / 'animations' / f'E8_{gif}.gif'))]
    fr[frame].save(OUT / name, quality=90)
# the control panel: E8/E8_panel_picture.py makes the two pictures first
for name in ('panel_experiments', 'panel_run'):
    Image.open(HERE.parent / 'work' / 'tmp' / 'E8' / f'{name}.png').convert('RGB').save(OUT / f'exercise_{name}.png', optimize=True)
print(len(list(OUT.iterdir())), 'files in', OUT)
