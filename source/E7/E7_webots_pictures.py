"""Pictures of the exercise E7_help_at_the_elbow, taken from a hidden Webots. A COPY of the exercise runs; only the line that writes the
pictures is added.

    .venv/bin/python E7/E7_webots_pictures.py shot OUT.jpg 6.0 LATE=0.4            one picture at 6.0 s
    .venv/bin/python E7/E7_webots_pictures.py frames FOLDER 3.8 6.8 0.04           pictures from 3.8 s to 6.8 s every 0.04 s
The pictures of the deck:  shot pictures/E7_exercise_world.jpg 4.6      shot pictures/E7_exercise_twelve.jpg 4.6 PEOPLE=12"""

import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools')]
from PIL import Image
from run_exercise import Run

OLD = '        self.steps += 1\n'


def photos(times, folder, values):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)

    def prepare(copy):
        p = copy / 'controllers/sleeve/tools.py'
        t = p.read_text(encoding='utf-8')
        assert t.count(OLD) == 1
        wanted = {round(x / 0.004): f'{i:04d}' for i, x in enumerate(times)}
        p.write_text(t.replace(OLD, OLD + f'        if self.steps in {wanted!r}:\n            for pair in self.pairs:\n                for e in pair:\n                    e.show()\n            self.robot.exportImage(f"{folder}/{{ {wanted!r}[self.steps] }}.jpg".replace("/ ", "/").replace(" .jpg", ".jpg"), 95)\n'), encoding='utf-8')

    with Run('E7_help_at_the_elbow', values, mode='realtime', prepare=prepare) as run:
        t0, last = time.time(), f'{len(times) - 1:04d}.jpg'
        while not (folder / last).exists() and time.time() - t0 < 240:
            time.sleep(0.5)
        time.sleep(1)
        out = run.output()
    print(len(list(folder.glob('*.jpg'))), 'pictures', out[-300:] if 'rror' in out else '')


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'shot':
        d = Path(tempfile.mkdtemp())
        photos([float(sys.argv[3])], d, dict(a.split('=', 1) for a in sys.argv[4:]))
        im = Image.open(next(d.glob('*.jpg')))
        im.save(sys.argv[2], quality=93)
        print(im.size)
    if what == 'frames':
        a, b, step = map(float, sys.argv[3:6])
        n = round((b - a) / step) + 1
        photos([round(a + i * step, 3) for i in range(n)], sys.argv[2], dict(x.split('=', 1) for x in sys.argv[6:]))
