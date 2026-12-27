"""Pictures of the exercise E6_who_said_drive from Webots.   .venv/bin/python E6/E6_webots_pictures.py
    pictures/E6_exercise_world.jpg     the care home at the start; without the board, which would cover a part of the room"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, HERE + '/../tools']
from run_exercise import Run

OUT = os.path.abspath(HERE + '/../pictures') + '/'
WANT = {4.6: OUT + 'E6_exercise_world.jpg'}


def prepare(copy):
    p = copy / 'controllers/tea_cart/tools.py'
    t = p.read_text(encoding='utf-8')
    a = '        self.time = self.robot.getTime() - self.start\n'
    assert t.count(a) == 1
    t = t.replace(a, a + f'        if round(self.time, 2) in {WANT!r}:\n            self.robot.exportImage({WANT!r}[round(self.time, 2)], 95)\n')
    t += '\n\nclass Board:\n    def __init__(self, cart):\n        pass\n\n    def plot(self, record):\n        pass\n'
    p.write_text(t, encoding='utf-8')
    w = copy / 'worlds/who_said_drive.wbt'
    t, n = re.subn(r'\n *Display \{ name "board"[^\n]*\}', '', w.read_text(encoding='utf-8'))
    assert n == 1
    w.write_text(t, encoding='utf-8')


with Run('E6_who_said_drive', {'DAY': 1}, mode='realtime', prepare=prepare) as run:
    run.wait('Never', 14)
    print(run.output()[-300:])

from PIL import Image  # noqa: E402

im = Image.open(OUT + 'E6_exercise_world.jpg')
if im.height > 600:  # less of the empty sky
    im.crop((0, 120, im.width, im.height)).save(OUT + 'E6_exercise_world.jpg', quality=93)
