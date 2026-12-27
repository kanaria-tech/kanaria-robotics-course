"""Cuts the pictures that B3_webots_pictures.py took and makes the film of the search.

    .venv/bin/python B3/B3_webots_recording_to_gif.py FOLDER      FOLDER has a.jpg, stiff.jpg, hand.jpg, tip.jpg and spiral/0000.jpg ...

The commands that made the pictures (SPIRAL is PATTERN='"spiral"', V is view=0,-0.3,0.100,-0.16284,0.16284,0.97312,1.59804,0.40):
    shot FOLDER/a.jpg 1.2 SPIRAL                                                          -> B3_exercise_scene.jpg
    shot FOLDER/stiff.jpg 3.2 SPIRAL TILT=4.0 V                                           -> B3_exercise_wrist_stiff.jpg
    shot FOLDER/hand.jpg 2.6 SPIRAL TILT=4.0 WRIST='"soft, turns at the hand"' V          -> B3_exercise_wrist_hand.jpg
    shot FOLDER/tip.jpg 2.79 SPIRAL TILT=4.0 WRIST='"soft, turns at the tip"' V           -> B3_exercise_wrist_tip.jpg
    frames FOLDER/spiral 0.36 7.0 0.06 SPIRAL                                             -> B3_exercise_spiral.gif (two pins, real speed)"""
import glob
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT + '/lib')
from gif import write_gif  # noqa: E402

D = sys.argv[1]


def cut(name, shape):
    """the middle of the picture, with this width divided by height"""
    im = Image.open(name).convert('RGB')
    w = round(im.height * shape)
    return im.crop(((im.width - w) // 2, 0, (im.width - w) // 2 + w, im.height))


# FIGURE B3_exercise_scene.jpg
cut(D + '/a.jpg', 1240 / 760).save(ROOT + '/pictures/B3_exercise_scene.jpg', quality=93)
# FIGURE B3_exercise_wrist_stiff.jpg, B3_exercise_wrist_hand.jpg, B3_exercise_wrist_tip.jpg
for n in ('stiff', 'hand', 'tip'):
    cut(f'{D}/{n}.jpg', 900 / 620).save(f'{ROOT}/pictures/B3_exercise_wrist_{n}.jpg', quality=93)
# FIGURE B3_exercise_spiral.gif
f = sorted(glob.glob(D + '/spiral/*.jpg'))[1:79]  # 0.42 to 5.04 s: the second pin has just reached the bottom
fr = [np.array(cut(x, 1240 / 760).resize((980, 600), Image.LANCZOS)) for x in f]
write_gif(fr, ROOT + '/animations/B3_exercise_spiral.gif', 1 / 0.06, 128, dither='none', hold_last=12)
print(len(fr), 'frames', os.path.getsize(ROOT + '/animations/B3_exercise_spiral.gif') / 1e6, 'MB')
