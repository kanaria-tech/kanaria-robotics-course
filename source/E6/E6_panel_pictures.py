"""Clean pictures of the control panel of the exercise E6_who_said_drive, for the slides and the book.

    .venv/bin/python E6/E6_panel_pictures.py

Uses the tools of the course (tools/test_panels.py, tools/run_exercise.py): a hidden Webots with a copy of the exercise and a
Chrome without a window. The numbers of all experiments: .venv/bin/python tools/test_panels.py E6_who_said_drive --all"""

import base64
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SOURCE / 'tools'))
from run_exercise import Run  # noqa: E402
from test_panels import Chrome, address, clean, ready  # noqa: E402

EXERCISE = 'E6_who_said_drive'
# Values that are in none of the nine experiments, and the picture of the map is taken in the middle of the run: it stands near the
# first guess ("Does the tea arrive?") and must not answer it
VALUES = {'NAMES': 'True', 'SEAL': '"key"', 'COUNTER': 'True', 'LIMIT': '0.4', 'WATCHDOG': '0.3', 'GUARD': 'True', 'DAY': '12'}


def photo(tab, what, name, pad=0):
    """what: JavaScript that gives a list of elements; the picture is the box around all of them"""
    x, y, w, h = tab.js(f"""(() => {{ const r = ({what}).map(e => e.getBoundingClientRect());
        const x0 = Math.min(...r.map(q => q.left)), y0 = Math.min(...r.map(q => q.top)), x1 = Math.max(...r.map(q => q.right)), y1 = Math.max(...r.map(q => q.bottom));
        return [x0 + scrollX, y0 + scrollY, x1 - x0, y1 - y0]; }})()""")
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True, 'clip': {'x': x - pad, 'y': y - pad, 'width': w + 2 * pad, 'height': h + 2 * pad, 'scale': 1.4}})
    (SOURCE / 'pictures' / name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h), flush=True)


with Chrome() as chrome, Run(EXERCISE, VALUES, mode='realtime') as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.size(1240, 2600)
    tab.wait("live.state === 'running' && live.time > 26 && live.time < 34", 120, 'The middle of the first run')
    # FIGURE E6_exercise_panel_map.png: the way of the cart in the middle of a run
    photo(tab, "[document.querySelectorAll('.chart')[0]]", 'E6_exercise_panel_map.png', 10)
    # FIGURE E6_exercise_panel_predict.png: experiment 4, a prediction is chosen, nothing has run yet
    tab.js("document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_3')")
    tab.js("(() => { const a = document.querySelectorAll('input[name=\"answer_3\"]')[0]; if (a && !a.checked) a.click(); })()")
    photo(tab, "[document.getElementById('experiment_3')]", 'E6_exercise_panel_predict.png', 6)
    clean(tab)
