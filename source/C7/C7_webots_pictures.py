"""Pictures of the exercise C7_full_bowl, taken from a hidden Webots. A COPY of the exercise runs; only the lines that write the pictures are added.

    .venv/bin/python C7/C7_webots_pictures.py shot OUT.jpg 6.0 TROLLEY='"crosses"'      one picture at 6.0 s
    .venv/bin/python C7/C7_webots_pictures.py frames FOLDER 3.8 6.8 0.04 TROLLEY='"crosses"'      pictures from 3.8 s to 6.8 s every 0.04 s
The picture of the deck: shot pictures/C7_exercise_world.jpg 4.3"""

import re
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools')]
from PIL import Image
from run_exercise import Run

OLD = '            self.t = round(self.t + self.ms / 1000, 3)\n'


def photos(times, folder, values):
    """Writes folder/0000.jpg ... for these simulated times. Returns the output of the program."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)

    def prepare(copy):
        p = copy / 'controllers/waiter/tools.py'
        t = p.read_text(encoding='utf-8')
        assert t.count(OLD) == 1
        wanted = {round(x, 3): f'{i:04d}' for i, x in enumerate(times)}
        p.write_text(t.replace(OLD, OLD + f'            if self.t in {wanted!r}:\n                self.robot.exportImage(f"{folder}/{{ {wanted!r}[self.t] }}.jpg".replace(" ", ""), 95)\n'), encoding='utf-8')

    with Run('C7_full_bowl', values, mode='realtime', prepare=prepare) as run:
        run.wait('RESULT', 180)
        time.sleep(1)
        out = run.output()
    print(len(list(folder.glob('*.jpg'))), 'pictures;', re.findall(r'RESULT.*', out))
    return out


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'shot':
        d = Path(tempfile.mkdtemp())
        photos([float(sys.argv[3])], d, dict(a.split('=', 1) for a in sys.argv[4:]))
        im = Image.open(d / '0000.jpg')
        im.save(sys.argv[2], quality=93)
        print(im.size)
    if what == 'frames':
        a, b, step = map(float, sys.argv[3:6])
        n = round((b - a) / step) + 1
        photos([round(a + i * step, 3) for i in range(n)], sys.argv[2], dict(x.split('=', 1) for x in sys.argv[6:]))
