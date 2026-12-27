"""The exercise "Only good biscuits" without Webots: the same program parts, with the recorded pictures of the camera.

from C0_offline import play, picture, places          play(shift, LOOK_AT='red minus blue', ...) -> what the report of the exercise says
"""
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'webots_exercises/C0_good_biscuits/controllers/inspector'))
import bakery  # noqa: E402
import vision  # noqa: E402

DELIVERED = dict(LIGHT='morning', EXPOSURE=4.0, LOOK_AT='brightness', THRESHOLD=100, CLEAN=0, IGNORE=0, SMALLEST=2000, DARKEST=0)
GOOD = dict(DELIVERED, LOOK_AT='red minus blue', THRESHOLD=0, IGNORE=100, SMALLEST=2500, DARKEST=100)
places = lru_cache(None)(bakery.shift)


@lru_cache(None)
def recorded(light, name='shifts'):
    return np.load(ROOT / f'recordings/C0/{name}.npz')[light]


def picture(shift, place, light='morning', exposure=4.0):
    """The same picture that the program gets in Webots: numbers of the camera, exposure and noise."""
    if not (1 <= shift <= len(recorded(light)) // 60 and 0 <= place < 60):
        raise ValueError(f"no recorded picture for shift {shift}, place {place}: there are the shifts 1 to {len(recorded(light)) // 60}")
    p = recorded(light)[60 * (shift - 1) + place]
    return vision.Picture(np.dstack([p[..., ::-1], np.full(p.shape[:2], 255, np.uint8)]).tobytes(), exposure, 1000 * shift + place)


def delivered(things, SMALLEST, DARKEST):
    if not things:
        return True
    if len(things) > 1:
        return False
    return things[0].area >= SMALLEST and things[0].light >= DARKEST


def see(pic, s):
    values = vision.numbers(pic, s['LOOK_AT'])
    threshold = vision.automatic(values) if s['THRESHOLD'] is None else s['THRESHOLD']
    raw = vision.above(values, threshold)
    white = vision.clean(raw, s['CLEAN'])
    return values, threshold, raw, white, [t for t in vision.find_things(white, pic) if t.area >= s['IGNORE']]


def play(shift, decide=delivered, **change):
    """decide gets the things, SMALLEST and DARKEST (the function of the exercise gets only the things: play(1, lambda t, *_: my_rule(t)))."""
    if set(change) - set(DELIVERED):
        raise ValueError(f"unknown setting: {sorted(set(change) - set(DELIVERED))}")
    s = dict(DELIVERED, **change)
    thrown, passed, which, thrown_kinds = 0, 0, Counter(), Counter()
    for i, p in enumerate(places(shift)):
        keep = decide(see(picture(shift, i, s['LIGHT'], s['EXPOSURE']), s)[4], s['SMALLEST'], s['DARKEST'])
        if p['good'] and not keep:
            thrown += p['count']
            thrown_kinds[p['kind']] += p['count']
        if not p['good'] and keep:
            passed += 1
            which[p['kind']] += 1
    return dict(thrown=thrown, passed=passed, which=dict(which), thrown_kinds=dict(thrown_kinds), cost=thrown + 10 * passed)
