"""Records the exercise E2_after_you twice in a hidden Webots and puts both films side by side.

    .venv/bin/python E2/E2_webots_recording.py      -> animations/E2_simulation_two_carts.gif   (about two minutes)

Left: POLITE = 0. Right: POLITE = 10 and EXCUSE_ME = True. The exercise itself is not changed."""
import os
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'lib'), str(ROOT / 'E2')]
os.environ.setdefault('DYLD_FALLBACK_LIBRARY_PATH', '/opt/homebrew/lib')
from run_exercise import Run  # noqa: E402

EVERY = 14                                                    # one picture for 14 steps of 32 ms
RUNS = [('POLITE = 0', 'act', {'POLITE': '0'}), ('POLITE = 10, EXCUSE_ME = True', 'sense', {'POLITE': '10', 'EXCUSE_ME': 'True'})]


def record(values, folder):
    def prepare(copy):
        f = copy / 'controllers/library_cart/tools.py'
        t = f.read_text(encoding='utf-8')
        a = '        self.n += 1\n'
        assert t.count(a) == 1
        t = t.replace('text, 0.36, 0.03, 0.12,', 'text, 0.29, 0.18, 0.18,')     # larger, below the map, and inside the cut
        f.write_text(t.replace(a, a + f'        if self.n % {EVERY} == 0:\n            self.robot.exportImage(r"{folder}/%03d.jpg" % (self.n // {EVERY}), 95)\n'), encoding='utf-8')

    with Run('E2_after_you', values, prepare=prepare) as run:
        run.wait('Arrived after|NOT ARRIVED|Traceback', 300)
        print(run.output()[-160:])
    return [Image.open(f).convert('RGB') for f in sorted(Path(folder).glob('*.jpg'))]


def main():
    from E2_drawing_helpers import ACT, SENSE, WHITE, Cv, from_arr, write_gif
    films = [record(v, tempfile.mkdtemp(prefix='E2_film_')) for _, _, v in RUNS]
    print([len(f) for f in films], films[0][0].size)
    w, h, gap = 444, 274, 12
    frames = []
    for i in range(max(map(len, films))):
        a = Cv(2 * w + gap, h + 38, WHITE).arr()
        for j, film in enumerate(films):
            im = film[min(i, len(film) - 1)]
            top = 0.16 * im.height                            # without the map in the corner
            left, wide = 0.11 * im.width, (im.height - top) * w / h
            a[38:38 + h, j * (w + gap):j * (w + gap) + w] = np.asarray(im.resize((w, h), Image.LANCZOS, box=(left, top, left + wide, im.height)))
        c = from_arr(a)
        for j, (text, colour, _) in enumerate(RUNS):
            c.text(j * (w + gap) + 3, 27, text, 24, {'act': ACT, 'sense': SENSE}[colour], True)
        frames.append(c.arr())
    k = 53                                                    # the first picture: 23.7 s, the right cart asked at 22.0 s and the two make room
    write_gif(frames[k:] + frames[:k], str(ROOT / 'animations/E2_simulation_two_carts.gif'), 5, 72, 'none', hold_last=4)


if __name__ == '__main__':
    main()
