"""Frames of the exercise D6_dinner_for_two from a hidden Webots, without the board, for the pictures and animations of the lecture.

    .venv/bin/python D6/D6_webots_pictures.py            all recordings, one after the other (about 4 minutes)
    .venv/bin/python D6/D6_webots_pictures.py A H        only these

Each recording goes to D6/intermediate/webots_<name>/NNN.jpg. The other scripts of D6 read them there."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D6']
import start  # noqa: F401
import re

import wb
from webots_viewpoint import vp

WORLD = ROOT + '/webots_exercises/D6_dinner_for_two/worlds/dinner_for_two.wbt'
FRONT = vp((0.0, -1.62, 1.02), (0.0, 0.02, 0.125), 0.92)
#        program, scene, number of frames, every n-th step (16 ms), viewpoint
JOBS = {
    'A': ('A', 'usual', 120, 6, FRONT), 'B': ('B', 'usual', 60, 6, FRONT), 'C': ('C', 'usual', 60, 6, FRONT),
    'E': ('E', 'four', 120, 6, FRONT), 'H': ('H', 'usual', 120, 6, FRONT), 'I': ('I', 'usual', 120, 6, FRONT),
    'cat': ('A', 'toy cat', 50, 6, FRONT), 'hand': ('K', 'cardboard hand', 100, 6, FRONT), 'K': ('K', 'toy cat', 110, 6, FRONT),
}


def record(name):
    program, scene, frames, every, view = JOBS[name]
    out = f'{ROOT}/D6/intermediate/webots_{name}'
    os.makedirs(out, exist_ok=True)

    def prepare(copy):
        w = copy / 'worlds' / 'dinner_for_two.wbt'
        src = w.read_text(encoding='utf-8')
        src = re.sub(r'Viewpoint \{.*?\n\}', lambda m: 'Viewpoint {\n%s\n}' % view.replace(';', '\n'), src, count=1, flags=re.S)
        src = src.replace('width 960 height 290', 'width 2 height 2')
        w.write_text(src + '\nRobot { name "shotcam" controller "shotcam" supervisor TRUE }\n', encoding='utf-8')
        (copy / 'controllers/shotcam').mkdir()
        (copy / 'controllers/shotcam/shotcam.py').write_text(wb.CAMERA % (frames, every, repr(out + '/%03d.jpg') + ' % i', 95), encoding='utf-8')

    with wb.Run(WORLD, {'PROGRAMS': f'"{program}"', 'SCENE': f'"{scene}"'}, mode='realtime', prepare=prepare) as r:
        print(name, r.wait('SHOTCAM has finished', 300), len(os.listdir(out)), 'files', flush=True)


if __name__ == '__main__':
    for n in sys.argv[1:] or JOBS:
        record(n)
