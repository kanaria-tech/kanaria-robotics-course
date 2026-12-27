"""Pictures for the chapter: copies of the pictures of the slides, and still pictures from the animations.
.venv/bin/python C7/C7_book_pictures.py        writes book/fig/C7"""
import shutil
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent.parent
OUT = HERE.parent / 'book/fig/C7'
OUT.mkdir(parents=True, exist_ok=True)
SLIDES_ONLY = ('opener', 'title_picture', 'exercise_panel_predict')

for p in sorted((HERE / 'pictures').glob('C7_*')):
    if not any(w in p.name for w in SLIDES_ONLY):
        shutil.copy(p, OUT / p.name[3:])
Image.open(HERE / 'pictures/C7_title_picture.jpg').convert('RGB').save(OUT / 'hero.jpg', quality=90)


def frame(name, n):
    im = Image.open(HERE / f'animations/C7_{name}.gif')
    im.seek(min(n, im.n_frames - 1))
    return im.convert('RGB')


# FIGURE topic2_soup_swings.png, topic3_improve.png, topic5_slippery.png: the last moment
for n in ('topic2_soup_swings', 'topic3_improve', 'topic5_slippery'):
    frame(n, 0).save(OUT / f'{n}.png')
# FIGURE topic6_two_ways.png: at 5.3 s
frame('topic6_two_ways', 66).save(OUT / 'topic6_two_ways.png')
# FIGURE topic4_mind.png: at 2.0, 4.1 and 5.0 s
three = [frame('topic4_mind', n) for n in (41, 60, 69)]
w, h, gap = *three[0].size, 40
im = Image.new('RGB', (3 * w + 2 * gap, h), 'white')
for i, t in enumerate(three):
    im.paste(t, (i * (w + gap), 0))
im.resize((im.width // 2, im.height // 2), Image.LANCZOS).save(OUT / 'topic4_mind.png')
print(len(list(OUT.iterdir())), 'pictures in', OUT)
