"""Clean pictures of the exercise D6_dinner_for_two, for the slides and the book: the window of Webots with the board, and parts of the
control panel.

    .venv/bin/python D6/D6_panel_pictures.py

Uses the tools of the course (tools/test_panels.py, tools/run_exercise.py): a hidden Webots with a copy of the exercise and a
Chrome without a window. The numbers of all experiments: .venv/bin/python tools/test_panels.py D6_dinner_for_two --all"""

import base64
import os
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(SOURCE / 'tools'), str(SOURCE / 'lib')]
from run_exercise import Run  # noqa: E402
from test_panels import Chrome, address, clean, ready  # noqa: E402

EXERCISE = 'D6_dinner_for_two'
# Program A only, in four scenes: this is in no experiment, and it gives nothing away
VALUES = {'PROGRAMS': '"A"', 'SCENE': '"four"', 'CHECKS': '["words", "frames"]'}


def photo(tab, what, name, pad=0):
    """what: JavaScript that gives a list of elements; the picture is the box around all of them"""
    x, y, w, h = tab.js(f"""(() => {{ const r = ({what}).map(e => e.getBoundingClientRect());
        const x0 = Math.min(...r.map(q => q.left)), y0 = Math.min(...r.map(q => q.top)), x1 = Math.max(...r.map(q => q.right)), y1 = Math.max(...r.map(q => q.bottom));
        return [x0 + scrollX, y0 + scrollY, x1 - x0, y1 - y0]; }})()""")
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True, 'clip': {'x': x - pad, 'y': y - pad, 'width': w + 2 * pad, 'height': h + 2 * pad, 'scale': 2}})
    (SOURCE / 'pictures' / name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h), flush=True)


if 'panel' in sys.argv or len(sys.argv) == 1:
    with Chrome() as chrome, Run(EXERCISE, VALUES, mode='fast') as run:
        tab = chrome.tab(address(run))
        ready(tab)
        tab.size(1240, 2600)
        tab.wait("live.state === 'finished'", 120, 'The end of the first run')
        # FIGURE D6_exercise_panel_predict.png: experiment 5, nothing has run yet
        tab.js("document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_4')")
        time.sleep(1.5)                                    # the page needs a moment until its columns stand still
        photo(tab, "[document.getElementById('experiment_4')]", 'D6_exercise_panel_predict.png', 6)
        clean(tab)

if 'window' in sys.argv or len(sys.argv) == 1:
    # the 3D view as a student sees it after about eight seconds of the first run, with the board (program A)
    import wb
    out = SOURCE / 'pictures' / 'D6_exercise_window.png'
    wb.cam(str(SOURCE / 'webots_exercises' / EXERCISE / 'worlds' / 'dinner_for_two.wbt'), 1, 330, None, single=str(out))
    print(out.name, os.path.getsize(out))
