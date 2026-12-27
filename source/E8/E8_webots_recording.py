"""Records the exercise in a hidden Webots, picture by picture.

    python3 E8/E8_webots_recording.py name every NAME=value ...
    -> /tmp/robotics/recordings/E8_<name>/000.jpg ...   (every = one picture for so many time steps of 4 ms)

The pictures become GIFs in E8_webots_recording_to_gif.py. The exercise itself is not changed."""

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
from run_exercise import Run  # noqa: E402

from E8_make_webots_world import view as orientation  # noqa: E402

# (place of the camera, point that it looks at, field of view, does it follow the robot?)
VIEWS = {
    'side': ((0.35, -1.15, 0.55), (0.10, 0.05, 0.06), 0.62, True),
    'ramp': ((3.1, -2.1, 0.95), (3.75, 0.05, 0.12), 0.75, False),
    'long': ((2.9, -4.6, 2.6), (2.95, 0.05, 0.10), 0.92, False),
    'close': ((0.46, -0.66, 0.36), (-0.01, 0.0, 0.085), 0.55, False),
    'behind': ((1.55, -0.62, 0.66), (2.72, 0.36, 0.07), 0.70, False),
    'left': ((1.75, -1.75, 1.05), (1.60, 0.14, 0.03), 0.80, False),
    'table': ((4.7, -1.5, 1.0), (5.9, 0.0, 0.30), 0.75, False),
}


def record(name, values, every=10, view=None, seconds=300, last=None):
    folder = Path('/tmp/robotics/recordings') / ('E8_' + name)
    folder.mkdir(parents=True, exist_ok=True)

    def prepare(copy):
        f = copy / 'controllers/bookworm/tools.py'
        t = f.read_text(encoding='utf-8')
        t = t.replace('        self.count += 1\n', '        self.count += 1\n'
                      f'        if self.count % {every} == 0:\n'
                      f'            self.s.exportImage(r"{folder}/%04d.jpg" % (self.count // {every}), 95)\n', 1)
        if last:
            t = t.replace('        return not self._finished()\n', f'        return not self._finished() and self.time < {last}\n')
        f.write_text(t, encoding='utf-8')
        if not view:
            return
        eye, target, field, follow = VIEWS[view]
        w = copy / 'worlds/library.wbt'
        s = re.sub(r'Viewpoint \{.*?\n\}', lambda m: f'Viewpoint {{\n  fieldOfView {field}\n  orientation {orientation(eye, target)}\n  position {eye[0]} {eye[1]} {eye[2]}\n'
                   + ('  follow "Bookworm"\n  followType "Tracking Shot"\n' if follow else '') + '}', w.read_text(), count=1, flags=re.S)
        w.write_text(s)

    with Run('E8_build_before_you_buy', values, prepare=prepare) as run:
        run.wait('Result|Traceback', seconds)
        print(run.output()[-900:])
    print(len(list(folder.glob('*.jpg'))), 'pictures in', folder)


if __name__ == '__main__':
    a = sys.argv[1:]
    v = dict(x.split('=', 1) for x in a[2:])
    v = {k: x if k in ('VIEW', 'LAST') or re.fullmatch(r'-?[0-9.]+', x) else repr(x) for k, x in v.items()}
    record(a[0], v, int(a[1]), v.pop('VIEW', None), last=float(v.pop('LAST', 0)) or None)
