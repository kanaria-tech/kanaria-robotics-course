"""One picture of the exercise D3_1_birthday_cake, taken from hidden Webots.

    .venv/bin/python D3/D3_part1_webots_picture.py       pictures/D3_part1_end_cake.jpg

It runs a COPY of the exercise. The copy differs only in the lines that write the picture and in the place of the viewer."""

import sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools')]
from PIL import Image
from run_exercise import Run

shot = Path(tempfile.mkdtemp()) / 'cake.jpg'


def prepare(copy):
    w = copy / 'worlds/birthday_cake.wbt'
    s = w.read_text()
    assert 'fieldOfView 0.62' in s and 'position 1.1 -0.86 0.86' in s
    w.write_text(s.replace('fieldOfView 0.62', 'fieldOfView 0.60').replace('position 1.1 -0.86 0.86', 'position 0.96 -0.72 0.665').replace('width 760 height 300', 'width 4 height 4'))
    p = copy / 'controllers/candles/tools.py'
    t = p.read_text()
    old = '        if self.robot.step(self.dt) == -1:\n            sys.exit()\n'
    assert old in t
    p.write_text(t.replace(old, old + f'        self.n = getattr(self, "n", 0) + 1\n        if self.n == 66:\n            self.robot.exportImage("{shot}", 95)\n            print("PICTURE", flush=True)\n'))


with Run('D3_1_birthday_cake', {'BINS': '256'}, mode='realtime', prepare=prepare) as run:
    print(run.wait('PICTURE', 60))
    import time

    time.sleep(2)
im = Image.open(shot).convert('RGB').crop((270, 150, 1164, 662)).point(lambda v: min(255, round(255 * (v / 255) ** 0.72)))
im.save(ROOT / 'pictures/D3_part1_end_cake.jpg', quality=92)
print(im.size)
