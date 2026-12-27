"""Clean pictures of the control panel of the exercise C7_full_bowl, for the slides and the book.

    .venv/bin/python C7/C7_panel_pictures.py

Uses the tools of the course (tools/test_panels.py, tools/run_exercise.py): a hidden Webots with a copy of the exercise and a
Chrome without a window. The numbers of all experiments: .venv/bin/python tools/test_panels.py C7_full_bowl --all"""

import base64
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SOURCE / 'tools'))
from PIL import Image  # noqa: E402
from run_exercise import Run  # noqa: E402
from test_panels import Chrome, address, clean, ready  # noqa: E402

EXERCISE = 'C7_full_bowl'


def photo(tab, what, name, pad=0, side=None):
    """what: JavaScript that gives a list of elements; the picture is the box around all of them,
    with pad pixels above and below and side pixels (or also pad) at the left and right"""
    side = pad if side is None else side
    box = tab.js(f"""(() => {{ const r = ({what}).map(e => e.getBoundingClientRect());
        const x0 = Math.min(...r.map(q => q.left)), y0 = Math.min(...r.map(q => q.top)), x1 = Math.max(...r.map(q => q.right)), y1 = Math.max(...r.map(q => q.bottom));
        return [x0 + scrollX, y0 + scrollY, x1 - x0, y1 - y0]; }})()""")
    x, y, w, h = box
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True, 'clip': {'x': x - side, 'y': y - pad, 'width': w + 2 * side, 'height': h + 2 * pad, 'scale': 1.4}})
    (SOURCE / 'pictures' / name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h))


card = lambda heading: f"[[...document.querySelectorAll('h2')].find(h => h.textContent.trim().startsWith('{heading}')).closest('section, article, .card, details') || document.body]"


def press(tab, i, j, answer):
    before = tab.js('setup.runs.length')
    tab.js(f"document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_{i}')")
    tab.js(f"(() => {{ const a = document.querySelectorAll('input[name=\"answer_{i}\"]')[{answer}]; if (a && !a.checked) a.click(); }})()")
    if (i, j) == (1, 1):  # FIGURE C7_exercise_panel_predict.png: a prediction is chosen, nothing has run yet
        photo(tab, f"[document.getElementById('experiment_{i}')]", 'C7_exercise_panel_predict.png', -2, 8)
    tab.js(f"document.getElementById('go_{i}_{j}').click()")
    tab.wait(f'setup.runs.length > {before} && setup.runs[setup.runs.length - 1].experiment && setup.runs[setup.runs.length - 1].experiment[0] === {i}'
             f" && setup.runs[setup.runs.length - 1].experiment[1] === {j} && live.state === 'finished'", 150, f'The result of experiment {i + 1}')
    print(f'{i + 1}.{j + 1}', tab.js('resultWords(setup.runs[setup.runs.length - 1])'), flush=True)


def own(tab, **v):
    """a run with own values"""
    import json

    before = tab.js('setup.runs.length')
    tab.js(f"(() => {{ const v = {json.dumps(v)}; for (const n in v) controls[n].set(v[n]); document.getElementById('run').click(); }})()")
    tab.wait(f"setup.runs.length > {before} && live.state === 'finished'", 150, 'The run with own values')
    print(v, tab.js('resultWords(setup.runs[setup.runs.length - 1])'), flush=True)


chart = lambda n: f"[document.querySelectorAll('.chart')[{n}]]"

with Chrome() as chrome, Run(EXERCISE) as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.size(1240, 2600)
    tab.wait("setup.runs.length === 1 && live.state === 'finished'", 150, 'The first run, with the values in the program')
    press(tab, 1, 1, 0)
    press(tab, 1, 0, 0)
    # FIGURE C7_exercise_panel.png: the map with the plans of the run "almost free"; grey: "as delivered"
    tab.js("document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = false)")
    photo(tab, chart(0), 'C7_exercise_panel.png', 8)
    clean(tab)
