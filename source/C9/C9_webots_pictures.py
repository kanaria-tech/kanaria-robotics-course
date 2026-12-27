"""Pictures of the exercise C9_take_the_gap, taken from a hidden Webots. A COPY of the exercise runs; only the lines that write
the pictures (and, if wanted, another viewpoint) are added.
    .venv/bin/python C9/C9_webots_pictures.py FOLDER first last every [NAME=value ...]     pictures of the steps first, first + every ... last (50 ms each)"""

import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'lib')]
from run_exercise import Run  # noqa: E402

OLD = '        if self.robot.step(STEP) == -1:\n            raise SystemExit\n'


def photos(folder, first, last, every, values, view=None):
    """Writes folder/0000.jpg ... view: (position, orientation, field of view) as text. Returns the output of the program."""
    folder = Path(folder).resolve()
    folder.mkdir(parents=True, exist_ok=True)

    def prepare(copy):
        p = copy / 'controllers/taxi/stage.py'
        t = p.read_text(encoding='utf-8')
        assert t.count(OLD) == 1
        new = OLD + (f'        self.n = getattr(self, "n", 0) + 1\n        if {first} <= self.n <= {last} and (self.n - {first}) % {every} == 0:\n'
                     f'            self.robot.exportImage(r"{folder}/%04d.jpg" % ((self.n - {first}) // {every}), 95)\n')
        p.write_text(t.replace(OLD, new), encoding='utf-8')
        if view:
            w = copy / 'worlds/take_the_gap.wbt'
            s = w.read_text(encoding='utf-8')
            s = re.sub(r'Viewpoint \{.*?\n\}', f'Viewpoint {{\n  fieldOfView {view[2]}\n  orientation {view[1]}\n  position {view[0]}\n}}', s, count=1, flags=re.S)
            w.write_text(s, encoding='utf-8')

    with Run('C9_take_the_gap', dict(values, COUNT='10'), mode='realtime', prepare=prepare) as run:
        run.wait(r'Rides \d+ to \d+:', 240)
        time.sleep(1)
        out = run.output()
    print(len(list(folder.glob('*.jpg'))), 'pictures in', folder)
    return out


if __name__ == '__main__':
    print(photos(sys.argv[1], *map(int, sys.argv[2:5]), dict(a.split('=', 1) for a in sys.argv[5:])))
