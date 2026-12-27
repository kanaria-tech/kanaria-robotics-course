"""Records the exercise B2_1_around_the_post with the planner in a hidden Webots, frame by frame.

    .venv/bin/python B2/B2_part1_webots_recording.py
    -> /tmp/robotics/recordings/B2_1_planner/000.jpg and map_000.png ...   (one picture for 11 time steps of 16 ms)

The pictures become the GIF of slide 65 in B2_part1_title_picture_opener_and_recording.py, part ex1. The exercise itself is not changed."""

import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
from run_exercise import Run  # noqa: E402

EVERY = 11
folder = Path('/tmp/robotics/recordings/B2_1_planner')
if folder.exists():  # pictures of an earlier recording must not stay behind
    folder.rename(Path(tempfile.mkdtemp(dir='/tmp/robotics')) / folder.name)
folder.mkdir(parents=True)


def prepare(copy):
    f = copy / 'controllers/pick/tools.py'
    t = f.read_text(encoding='utf-8')
    a = '        self.panel.show(shoulder=q[0]'
    assert t.count(a) == 1
    t = t.replace(a, f'''        self.count = getattr(self, "count", -1) + 1
        self.lag = max(getattr(self, "lag", 0), *(abs(m.getTargetPosition() - s.getValue()) for m, s in zip(self.motors[:2], self.sensors[:2])))
        if self.count % {EVERY} == 0:
            self.robot.exportImage(r"{folder}/%03d.jpg" % (self.count // {EVERY}), 95)
            self.map.d.imageSave(None, r"{folder}/map_%03d.png" % (self.count // {EVERY}))
''' + a)
    t = t.replace('        print(f"Delivered:', '        print(f"Largest distance between command and joint: {degrees(self.lag):.5f} degrees")\n        print(f"Delivered:')
    f.write_text(t, encoding='utf-8')
    # the display stays closed in the window, because it would hide the arm. Its picture is saved for itself
    (copy / 'worlds/.around_the_post.wbproj').write_text('Webots Project File version R2027a\nrenderingDevicePerspectives: scara:map;0;1;0;0\n')


with Run('B2_1_around_the_post', {'ROUTE': '"planner"'}, prepare=prepare) as run:
    run.wait('Time per part|Traceback', 300)
    print(run.output()[-600:])
print(len(list(folder.glob('0*.jpg'))), 'pictures in', folder)
