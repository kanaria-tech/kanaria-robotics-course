"""Photos of the exercise "Only good biscuits" from a hidden Webots, for slides and chapter.    .venv/bin/python C0/C0_webots_pictures.py [name ...]
A COPY of the exercise runs. A second camera is added to it, which takes the photos without the pictures at the top of the window.
-> recordings/C0/photo_<name>.jpg.  The same script takes the frames of the animation of the belt (name "film")."""
import math
import sys
import time
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools')]
from run_exercise import Run  # noqa: E402

OUT = ROOT / 'recordings/C0'
# name: (values, step of the belt, position, point in the middle, field of view)
WIDE = ([0.30, -1.95, 1.35], [0.30, 0.02, 0.02], 0.72)
SHOTS = {
    'scene': ({'LOOK_AT': '"red minus blue"', 'THRESHOLD': 0, 'IGNORE': 100, 'SMALLEST': 2500, 'DARKEST': 100}, 25 * 44 + 7, *WIDE),     # not the delivered program: the picture must not show the result of the first run
    'sun': ({'LIGHT': '"sun"'}, 25 * 38 + 3, [0.05, -0.95, 0.80], [0.02, 0.02, 0.02], 0.80),
    'hood': ({'LIGHT': '"hood"'}, 25 * 38 + 3, [0.05, -1.05, 0.80], [0.02, 0.02, 0.10], 0.80),
    'punch': ({}, 25 * 17 + 34 + 5, [0.62, -0.62, 0.42], [0.27, 0.00, 0.04], 0.75),
    'tray': ({}, 25 * 59 + 72 + 21, [0.86, -0.62, 0.60], [0.855, -0.02, -0.05], 0.72),
    'bin': ({}, 25 * 59 + 72 + 21, [0.28, -0.86, 0.60], [0.28, -0.30, -0.08], 0.80),
    'faces': ({}, 25 * 51 + 3, [0.33, -0.40, 0.17], [-0.02, 0.0, 0.0], 0.70),
    'hero': ({}, 25 * 17 + 34 + 2, [0.66, -0.34, 0.20], [0.16, 0.05, 0.03], 0.78),
}
CODE = '''
from math import pi
_photo, _wanted, _old = None, {wanted!r}, Factory.step
def _step(self):
    global _photo
    _old(self)
    if _photo is None:
        _photo = self.r.getDevice("photo")
    for name, at, position, turn, fov in _wanted:
        if self.count == at - 1:
            _photo.enable(self.dt)
        if self.count == at and name not in _done:
            _done.add(name)
            _photo.setFov(fov)
            node = self.r.getFromDef("PHOTO")
            node.getField("translation").setSFVec3f(position)
            node.getField("rotation").setSFRotation(turn)
            for _ in range(3):
                _old(self)
            _photo.saveImage({out!r} + "/photo_" + name + ".jpg", 95)
            print("PHOTO", name, flush=True)
            if len(_done) == len(_wanted):
                print("ALL PHOTOS", flush=True)
_done = set()
Factory.step = _step
'''


def look(position, point):
    f = np.array(point, float) - position
    f /= np.linalg.norm(f)
    left = np.cross([0, 0, 1], f)
    left /= np.linalg.norm(left)
    v = Rotation.from_matrix(np.column_stack([f, left, np.cross(f, left)])).as_rotvec()
    a = np.linalg.norm(v)
    return [*(v / a).tolist(), float(a)]


def photos(values, shots, size=(1600, 1000), shadows=True, code=None):
    """shots: (name, step of the belt, position, point, field of view), all with the same values of the program."""
    wanted = [(n, at, [p[0], p[1], p[2] - 0.408], look(p, q), fov) for n, at, p, q, fov in shots]

    def prepare(copy):
        w = copy / 'worlds/good_biscuits.wbt'
        t = w.read_text()
        t = t.replace('    Display { name "board"', f'    DEF PHOTO Camera {{ name "photo" width {size[0]} height {size[1]} fieldOfView 0.8 near 0.01 antiAliasing TRUE zoom CameraZoom {{ minFieldOfView 0.2 maxFieldOfView 1.4 }} }}\n    Display {{ name "board"')
        if shadows:
            t = t.replace('intensity 1.25 castShadows FALSE', 'intensity 1.25 castShadows TRUE')
        w.write_text(t)
        p = copy / 'controllers/inspector/inspector.py'
        s = p.read_text(encoding='utf-8')
        p.write_text(s.replace('\nfactory = Factory(', (code or CODE.format(wanted=wanted, out=str(OUT))) + '\nfactory = Factory('), encoding='utf-8')

    OUT.mkdir(parents=True, exist_ok=True)
    with Run('C0_good_biscuits', values, prepare=prepare) as run:
        ok = run.wait('ALL PHOTOS|Traceback', 120)
        time.sleep(0.3)
        print(run.output()[-600:])
    return ok


FILM = '''
_photo, _old = None, Factory.step
def _step(self):
    global _photo
    _old(self)
    if self.count == {a} - 2 and _photo is None:
        _photo = self.r.getDevice("photo")
        _photo.enable(self.dt)
        _photo.setFov({fov})
        node = self.r.getFromDef("PHOTO")
        node.getField("translation").setSFVec3f({position})
        node.getField("rotation").setSFRotation({turn})
    if {a} <= self.count <= {b} and (self.count - {a}) % {every} == 0 and self.count not in _done:
        _done.add(self.count)
        _photo.saveImage({out!r} + "/film_%03d.jpg" % ((self.count - {a}) // {every}), 95)
    if self.count == {b} + 2:
        print("ALL PHOTOS", flush=True)
_done = set()
Factory.step = _step
'''


def film(values, a, b, every, position, point, fov, size=(1000, 620)):
    """The frames of one short film, steps a to b of the belt."""
    text = FILM.format(a=a, b=b, every=every, fov=fov, position=[position[0], position[1], position[2] - 0.408], turn=look(position, point), out=str(OUT))
    photos(values, [], size, code=text)


if __name__ == '__main__':
    if sys.argv[1:] == ['film']:
        film({}, 25 * 17 + 20,        # the program as delivered: a good biscuit with crumbs gets the glove, a burnt one does not
             25 * 22 + 34 + 16, 2, [0.70, -0.52, 0.34], [0.20, 0.0, 0.03], 0.85)
        sys.exit()
    names = sys.argv[1:] or list(SHOTS)
    groups = {}
    for n in names:
        groups.setdefault(tuple(SHOTS[n][0].items()), []).append((n, *SHOTS[n][1:]))
    for values, shots in groups.items():
        photos(dict(values), shots)
