"""Clean pictures of the control panel of the exercise E7_help_at_the_elbow, for the slides and the book.

    .venv/bin/python E7/E7_panel_pictures.py

Uses the tools of the course (tools/test_panels.py, tools/run_exercise.py): a hidden Webots with a copy of the exercise and a
Chrome without a window. The numbers of all experiments: .venv/bin/python tools/test_panels.py E7_help_at_the_elbow --all"""

import base64
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SOURCE / 'tools'))
from run_exercise import Run  # noqa: E402
from test_panels import Chrome, address, clean, ready  # noqa: E402

EXERCISE = 'E7_help_at_the_elbow'


def photo(tab, what, name, pad=0):
    """what: JavaScript that gives a list of elements; the picture is the box around all of them"""
    x, y, w, h = tab.js(f"""(() => {{ const r = ({what}).map(e => e.getBoundingClientRect());
        const x0 = Math.min(...r.map(q => q.left)), y0 = Math.min(...r.map(q => q.top)), x1 = Math.max(...r.map(q => q.right)), y1 = Math.max(...r.map(q => q.bottom));
        return [x0 + scrollX, y0 + scrollY, x1 - x0, y1 - y0]; }})()""")
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True, 'clip': {'x': x - pad, 'y': y - pad, 'width': w + 2 * pad, 'height': h + 2 * pad, 'scale': 1.4}})
    (SOURCE / 'pictures' / name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h))


chart = lambda n: f"[document.querySelectorAll('.chart')[{n}]]"

with Chrome() as chrome, Run(EXERCISE) as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.size(1240, 2600)
    tab.wait("setup.runs.length === 1 && live.state === 'finished'", 200, 'The first run, with the values in the program')
    i, answer = 2, 1                                       # experiment 3: the help comes too late. The chosen answer is a wrong one: the picture gives nothing away
    tab.js(f"document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_{i}')")
    tab.js(f"(() => {{ const a = document.querySelectorAll('input[name=\"answer_{i}\"]')[{answer}]; if (a && !a.checked) a.click(); }})()")
    # FIGURE E7_exercise_panel.png: a prediction is chosen, nothing has run yet
    photo(tab, f"[document.getElementById('experiment_{i}')]", 'E7_exercise_panel.png', 8)
    before = tab.js('setup.runs.length')
    tab.js(f"document.getElementById('go_{i}_2').click()")
    tab.wait(f"setup.runs.length > {before} && live.state === 'finished'", 200, 'The result of experiment 3')
    # FIGURE E7_exercise_panel_run.png: the first chart of the panel after a run with late help, in grey the run before it
    photo(tab, chart(0), 'E7_exercise_panel_run.png', 10)
    clean(tab)
