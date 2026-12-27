"""Pictures of the exercise C8_left_or_right, taken from a hidden Webots. A COPY of the exercise runs; only the lines that write
the pictures are added.
    .venv/bin/python C8/C8_webots_pictures.py FOLDER first last every [NAME=value ...]     pictures of the steps first, first + every ... last (40 ms each)
nowords: without the words in the picture. The belief of every picture is written to FOLDER/state.txt"""

import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools')]
from run_exercise import Run  # noqa: E402

OLD = '            if self.robot.step(self.dt) == -1:\n                raise SystemExit\n'


def photos(folder, first, last, every, values, words=True):
    """Writes folder/0000.jpg ... Returns the output of the program."""
    folder = Path(folder).resolve()
    folder.mkdir(parents=True, exist_ok=True)

    def prepare(copy):
        p = copy / 'controllers/left_or_right/tools.py'
        t = p.read_text(encoding='utf-8')
        assert t.count(OLD) == 1
        new = OLD + (f'            self.n = getattr(self, "n", 0) + 1\n            if {first} <= self.n <= {last} and (self.n - {first}) % {every} == 0:\n'
                     f'                self.robot.exportImage(r"{folder}/%04d.jpg" % ((self.n - {first}) // {every}), 95)\n'
                     f'                open(r"{folder}/state.txt", "a").write(f"{{self.belief}} {{self.looks}} {{self.x}} {{self.y}}\\n")\n')
        if not words:
            t = t.replace('self.robot.setLabel(', '(lambda *a: None)(')
        p.write_text(t.replace(OLD, new), encoding='utf-8')

    with Run('C8_left_or_right', values, mode='realtime', prepare=prepare) as run:
        run.wait('Calculated, without chance', 180)
        time.sleep(1)
        out = run.output()
    print(len(list(folder.glob('*.jpg'))), 'pictures in', folder)
    return out


if __name__ == '__main__':
    print(photos(sys.argv[1], *map(int, sys.argv[2:5]), dict(a.split('=', 1) for a in sys.argv[5:] if '=' in a), 'nowords' not in sys.argv))
