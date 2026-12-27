"""Records the exercise in a hidden Webots, frame by frame.

    python3 B4/B4_webots_recording.py name every NAME=value ...
    -> /tmp/robotics/recordings/B4_<name>/000.jpg ...   (every = one picture for so many time steps of 4 ms)

The pictures become GIFs in B4_webots_recording_to_gif.py. The exercise itself is not changed."""

import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
from run_exercise import Run  # noqa: E402

from B4_make_webots_world import view as orientation  # noqa: E402



# view: (place of the camera, point that it looks at, field of view), or None for the view of the exercise
def record(name, values, every=20, view=None, after=0.0, seconds=300):
    folder = Path('/tmp/robotics/recordings') / ('B4_' + name)
    if folder.exists():                       # pictures of an earlier, longer recording must not stay behind
        folder.rename(Path(tempfile.mkdtemp(dir='/tmp/robotics')) / folder.name)
    folder.mkdir(parents=True)

    def prepare(copy):
        f = copy / 'controllers/door/tools.py'
        t = f.read_text(encoding='utf-8')
        t = t.replace('        self.time += self.dt / 1000\n', '        self.time += self.dt / 1000\n'
                      f'        self.count = getattr(self, "count", -1) + 1\n'
                      f'        if self.count % {every} == 0:\n'
                      f'            self.s.exportImage(r"{folder}/%03d.jpg" % (self.count // {every}), 95)\n', 1)
        t = t.replace('def report(robot):', f'def report(robot):\n    end = robot.time + {after}\n    while robot.time < end and robot.s.step(robot.dt) != -1:\n'
                      f'        robot.time += robot.dt / 1000\n        robot.count += 1\n        if robot.count % {every} == 0:\n'
                      f'            robot.s.exportImage(r"{folder}/%03d.jpg" % (robot.count // {every}), 95)\n    print("TAKEN FROM", robot.t0, flush=True)', 1)
        f.write_text(t, encoding='utf-8')
        if not view:
            return
        w = copy / 'worlds/through_the_door.wbt'
        s = re.sub(r'Viewpoint \{.*?\n\}', lambda m: f'Viewpoint {{\n  fieldOfView {view[2]}\n  orientation {orientation(view[0], view[1])}\n  position {view[0][0]} {view[0][1]} {view[0][2]}\n}}', w.read_text(), count=1, flags=re.S)
        w.write_text(s)

    with Run('B4_through_the_door', values, prepare=prepare) as run:
        run.wait('Result|Traceback', seconds)
        print(run.output()[-600:])
    print(len(list(folder.glob('*.jpg'))), 'pictures in', folder)


if __name__ == '__main__':
    a = sys.argv[1:]
    record(a[0], dict(x.split('=', 1) for x in a[2:]), int(a[1]))
