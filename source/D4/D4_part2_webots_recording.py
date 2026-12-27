"""Records the exercise D4_2_sign_reader in a hidden Webots, on a copy. The exercise itself is not changed.

    python3 D4/D4_part2_webots_recording.py    -> /tmp/robotics/recordings/D4_rec3/000.jpg ...  setting C at 1.0 m/s, every 15th step (0.15 s)

The pictures become a GIF in D4_part2_new_pictures.py (part run)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FOLDER = Path('/tmp/robotics/recordings/D4_rec3')
EVERY = 15
LINE = '        self.time = self.steps * self.dt / 1000\n'
sys.path.insert(0, str(HERE.parent / 'tools'))
from run_exercise import Run  # noqa: E402


def prepare(copy):
    p = copy / 'controllers' / 'sign_reader' / 'tools.py'
    text = p.read_text(encoding='utf-8')
    assert text.count(LINE) == 1
    p.write_text(text.replace(LINE, LINE + f'        if (self.steps - 1) % {EVERY} == 0:\n'
                              f'            self.r.exportImage(r"{FOLDER}/%03d.jpg" % (self.steps // {EVERY}), 95)\n'), encoding='utf-8')


FOLDER.mkdir(parents=True, exist_ok=True)
with Run('D4_2_sign_reader', {'QUEUE': '"newest"', 'NETWORK': '"binary"', 'LOG': '"text"'}, prepare=prepare) as run:
    run.wait('End of the report|Traceback', 300)
    print(run.output()[-500:])
print(len(list(FOLDER.glob('*.jpg'))), 'pictures in', FOLDER)
