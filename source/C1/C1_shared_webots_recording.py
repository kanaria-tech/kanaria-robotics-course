"""Records the two exercises of C1 in a hidden Webots, on copies. The exercises themselves are not changed.

    python3 C1/C1_shared_webots_recording.py ex1    -> /tmp/robotics/recordings/C1_rec1/000.jpg ...  the mail robot as delivered, every 6th step
    python3 C1/C1_shared_webots_recording.py maps   -> C1/webots_pictures/map_ok.png, map_bad.png  the map on the board at the end, three times as large
    python3 C1/C1_shared_webots_recording.py ex2    -> /tmp/robotics/recordings/C1_rec2/000.jpg ...  the bad radio, experiment 5, every 8th step

The pictures become GIFs and PNGs in C1_shared_pictures_and_recordings.py (parts ex1, maps, ex2)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECORDINGS = Path('/tmp/robotics/recordings')
sys.path.insert(0, str(HERE.parent / 'tools'))
from run_exercise import Run  # noqa: E402


def change(copy, file, old, new):
    p = copy / 'controllers' / file
    text = p.read_text(encoding='utf-8')
    assert text.count(old) == 1, f'{file}: {old!r} found {text.count(old)} times'
    p.write_text(text.replace(old, new), encoding='utf-8')


def frames(exercise, values, file, line, robot, until, folder, every):
    folder.mkdir(parents=True, exist_ok=True)

    def prepare(copy):
        change(copy, file, line, f'{line}            self.count = getattr(self, "count", -1) + 1\n            if self.count % {every} == 0:\n'
               f'                {robot}.exportImage(r"{folder}/%03d.jpg" % (self.count // {every}), 95)\n')

    with Run(exercise, values, prepare=prepare) as run:
        run.wait(until + '|Traceback', 200)
        print(run.output()[-700:])
    print(len(list(folder.glob('*.jpg'))), 'pictures in', folder)


def board(values, picture):
    """The board is small in the exercise (600 x 165). The copy draws its map three times as large; the nodes are not needed here."""
    def prepare(copy):
        world = copy / 'worlds' / 'mail_robot.wbt'
        text = world.read_text(encoding='utf-8')
        assert text.count('width 600 height 165') == 1
        world.write_text(text.replace('width 600 height 165', 'width 1800 height 495'), encoding='utf-8')
        tools = 'mail/tools.py'
        change(copy, tools, 'return int(440 + x * 24), int(self.h - 24 - y * 24)', 'return int(3 * (440 + x * 24)), int(self.h - 3 * (24 + y * 24))')
        change(copy, tools, 'if 412 < u < self.w - 2 and 2 < v < self.h - 2:', 'if 1236 < u < self.w - 6 and 6 < v < self.h - 6:')
        change(copy, tools, 'self.d.fillRectangle(u, v, 2, 2)', 'self.d.fillRectangle(u, v, 5, 5)')
        change(copy, tools, 'self.d.fillRectangle(*self.px(x, y), 3, 3)', 'self.d.fillRectangle(*self.px(x, y), 8, 8)')
        change(copy, tools, '        """Prints the result and returns it for the table of the control panel."""\n', f'        self.board.d.imageSave(None, r"{picture}")\n')

    with Run('C1_1_mail_robot', values, prepare=prepare) as run:
        run.wait('Messages: |Traceback', 200)
        print(run.output()[-400:], picture)


if __name__ == '__main__':
    parts = sys.argv[1:] or sys.exit(__doc__)
    if 'ex1' in parts:
        frames('C1_1_mail_robot', {}, 'mail/tools.py', '            self.board.graph(t, self.x, self.y)\n', 'self.robot', 'Messages: ', RECORDINGS / 'C1_rec1', 6)
    if 'maps' in parts:
        board({}, HERE / 'webots_pictures' / 'map_ok.png')
        board({'USE_STAMP': 'False'}, HERE / 'webots_pictures' / 'map_bad.png')
    if 'ex2' in parts:
        frames('C1_2_bad_radio', {'LOSS': '0.4', 'START': '("reliable", 1)', 'SCAN': '("reliable", 1)', 'COMMAND': '("reliable", 1)'},
               'remote/tools.py', '            self.show(t, x, y, theta, v, None if stamp is None else 1000 * (t - stamp), middle)\n', 'self.robot', 'Radio: ', RECORDINGS / 'C1_rec2', 8)
