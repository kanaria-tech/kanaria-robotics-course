"""Records the exercise "Home in time" in a hidden Webots, frame by frame. The exercise itself is not changed.

    python3 A5/A5_part2_webots_recording.py folder
    -> folder/000.jpg ...   (one picture for 14 time steps, 0.28 s of the simulation)

The pictures become a GIF in A5_part2_webots_recording_to_gif.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
from run_exercise import Run  # noqa: E402

folder, every = Path(sys.argv[1]).resolve(), 14
folder.mkdir(parents=True, exist_ok=True)
picture = f'self.s.exportImage(r"{folder}/%03d.jpg" % self.picture, 98)'


def prepare(copy):
    f = copy / 'controllers/courier/tools.py'
    t = f.read_text(encoding='utf-8')
    for old, new in (
        ('        self.go(going_home, ', f'        self.count = getattr(self, "count", -1) + 1\n        self.picture = self.count // {every}\n'
         f'        if self.count % {every} == 0:\n            {picture}\n        self.go(going_home, '),
        ('    def wait(self):\n', f'    def wait(self):\n        self.s.step(self.ms)\n        self.picture += 1\n        {picture}\n        self.s.step(self.ms)\n        print("RECORDED", flush=True)\n'),
    ):
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    f.write_text(t, encoding='utf-8')


with Run('A5_2_home_in_time', {}, prepare=prepare) as run:
    run.wait('RECORDED|Traceback', 200)
    print(run.output()[-300:])
print(len(list(folder.glob('*.jpg'))), 'pictures in', folder)
