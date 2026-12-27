"""Pictures of the two exercises of C5: the control panel in the browser, and films from Webots.
A COPY of the exercise runs in a hidden Webots, the page in a Chrome without a window (tools/run_exercise.py, tools/test_panels.py).

    .venv/bin/python C5/C5_shared_exercise_pictures.py panel1       pictures/C5_part1_exercise_panel_first.png and _run.png
    .venv/bin/python C5/C5_shared_exercise_pictures.py panel2       pictures/C5_part2_exercise_panel_first.png and _run.png
    .venv/bin/python C5/C5_shared_exercise_pictures.py film1        animations/C5_part1_simulation_labyrinth.gif
    .venv/bin/python C5/C5_shared_exercise_pictures.py film2        animations/C5_part2_simulation_lanes.gif
"""
import base64
import os
import sys
import tempfile
import time
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/tools']
import start  # noqa: E402, F401
from run_exercise import Run  # noqa: E402
from test_panels import Chrome, address, clean, ready  # noqa: E402

SCALE, WIDTH = 2.5, 520          # a narrow page, so that its text can be read on a slide


# ---------------------------------------------------------------- the control panel
def photo(tab, elements, name, below=None):
    """elements: JavaScript that gives a list of elements, the picture is the box around them. below: JavaScript of an element
    at whose lower edge the picture ends."""
    tab.size(WIDTH, 900)
    tab.size(WIDTH, int(tab.js('document.documentElement.scrollHeight')) + 50)       # tall enough: no scroll bar in the picture
    time.sleep(0.4)
    x, y, w, h = tab.js(f"""(() => {{ const r = ({elements}).map(e => e.getBoundingClientRect()), low = {below or 'null'};
        const x0 = Math.min(...r.map(q => q.left)), y0 = Math.min(...r.map(q => q.top)), x1 = Math.max(...r.map(q => q.right));
        const y1 = low ? low.getBoundingClientRect().bottom + 1 : Math.max(...r.map(q => q.bottom));
        return [x0 + scrollX, y0 + scrollY, x1 - x0, y1 - y0]; }})()""")
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True, 'clip': {'x': x, 'y': y, 'width': w, 'height': h, 'scale': SCALE}})
    Path(ROOT + '/pictures/' + name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h))


card = lambda heading: f"[[...document.querySelectorAll('h2')].find(h => h.textContent.trim() === '{heading}').closest('section, .card')]"


def panel(exercise, i, j, answer, out, seconds=120, values=None):
    """Presses run j of experiment i. Takes the open experiment before the start, and the card "This run" after it.
    values: then no button is pressed, and the card shows the first run with these values. For a picture that gives no result away."""
    with Chrome() as chrome, Run(exercise, values) as run:
        tab = chrome.tab(address(run))
        ready(tab)
        tab.js(f"document.getElementById('experiment_{i}').open = true")
        tab.js(f"(() => {{ const a = document.querySelectorAll('input[name=\"answer_{i}\"]')[{answer}]; if (a) a.click(); }})()")
        photo(tab, card('Experiments'), out + '_first.png', f"document.getElementById('experiment_{i + 1}')")
        if values:
            tab.wait("setup.runs.length > 0 && live.state === 'finished'", seconds, 'The result')
        else:
            before = tab.js('setup.runs.length')
            tab.js(f"document.getElementById('go_{i}_{j}').click()")
            tab.wait(f"setup.runs.length > {before} && setup.runs[setup.runs.length - 1].experiment && live.state === 'finished'", seconds, 'The result')
        tab.js('picked = []; draw()')                  # without the grey curve of the first run
        photo(tab, card('This run'), out + '_run.png')
        print(tab.js('resultWords(setup.runs[setup.runs.length - 1])'))
        clean(tab)


# ---------------------------------------------------------------- films
def film(exercise, values, out, every, until, tool, width=1160, fps=11):
    """One picture every so many steps, from a run in real time. tool: the file with the only robot.step(self.dt).
    The film begins with its last picture, so that a printed page shows the result."""
    import cv2
    from canvas2d import GIF, write_gif
    folder = Path(tempfile.mkdtemp())
    old = '        if self.robot.step(self.dt) == -1:\n            sys.exit()\n'
    end = '        while self.robot.step(self.dt) != -1:\n'         # the loop after the work: one more picture before it

    def prepare(copy):
        p = copy / 'controllers' / tool
        text = p.read_text(encoding='utf-8')
        assert text.count(old) == 1, text.count(old)
        new = old + f'        self.film = getattr(self, "film", -1) + 1\n        if self.film % {every} == 0:\n            self.robot.exportImage(r"{folder}/%05d.jpg" % self.film, 95)\n'
        last = f'        self.robot.step(self.dt)\n        self.robot.exportImage(r"{folder}/99999.jpg", 95)\n'
        p.write_text(text.replace(old, new).replace(end, last + end), encoding='utf-8')

    with Run(exercise, values, mode='realtime', prepare=prepare) as run:
        done = run.wait(until, 300)
        print(done[0] if done else 'NOT FINISHED: ' + run.output())
        time.sleep(3)
    files = sorted(folder.glob('*.jpg'))
    frames = [cv2.imread(str(f))[:, :, ::-1] for f in files]
    print(len(frames), 'pictures', frames[0].shape, folder)
    h, w = frames[0].shape[:2]
    frames = [cv2.resize(f, (width, int(h * width / w) // 2 * 2), interpolation=cv2.INTER_AREA) for f in frames]
    write_gif(frames, GIF + out, fps, 96, dither='none', hold_last=12)
    print(out, len(frames), round(os.path.getsize(GIF + out) / 1e6, 2), 'MB')


if __name__ == '__main__':
    for what in sys.argv[1:]:
        if what == 'panel1':
            # values that are in none of the six experiments: the picture stands right after the first guess
            panel('C5_1_through_the_labyrinth', 0, 0, 2, 'C5_part1_exercise_panel', values={'MARGIN': '0.22', 'DIAGONAL': 'False', 'FEAR': '5.0'})
        if what == 'panel2':
            # values that are in none of the six experiments. Lanes would show the answer to experiment 2 or 3, so: a short run by chance
            panel('C5_2_clean_the_room', 0, 0, 0, 'C5_part2_exercise_panel', values={'SECONDS': '60', 'LUCK': '11'})
        if what == 'film1':
            film('C5_1_through_the_labyrinth', {'MARGIN': '0.20', 'HEURISTIC': '"octile"', 'SURPRISE': 'True'}, 'C5_part1_simulation_labyrinth.gif', 14, r'Arrived\.', 'way/tools.py')
        if what == 'film2':
            film('C5_2_clean_the_room', {'PLAN': '"nearest"', 'DIRECTION': '0', 'EDGES': 'True'}, 'C5_part2_simulation_lanes.gif', 50, r'Clean: ', 'clean/tools.py')
