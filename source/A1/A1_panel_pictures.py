"""Clean pictures of the control panel of the exercise A1_first_loop, for the slides and the book.

    python3 A1/A1_panel_pictures.py

Uses the tools of the course (tools/test_panels.py, tools/run_exercise.py): a hidden Webots with a copy of the exercise and a
Chrome without a window. It starts one run with own numbers, presses the experiments 1 to 4 like a student and photographs single cards of the page.
The numbers of all six experiments: python3 tools/test_panels.py A1_first_loop --all"""

import base64
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SOURCE / 'tools'))
from run_exercise import Run  # noqa: E402
from test_panels import Chrome, address, clean, ready  # noqa: E402

EXERCISE = 'A1_first_loop'


def photo(tab, what, name, pad=0):
    """what: JavaScript that gives a list of elements; the picture is the box around all of them"""
    box = tab.js(f"""(() => {{ const r = ({what}).map(e => e.getBoundingClientRect());
        const x0 = Math.min(...r.map(q => q.left)), y0 = Math.min(...r.map(q => q.top)), x1 = Math.max(...r.map(q => q.right)), y1 = Math.max(...r.map(q => q.bottom));
        return [x0 + scrollX, y0 + scrollY, x1 - x0, y1 - y0]; }})()""")
    x, y, w, h = box
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True, 'clip': {'x': x - pad, 'y': y - pad, 'width': w + 2 * pad, 'height': h + 2 * pad, 'scale': 1.4}})
    (SOURCE / 'pictures' / name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h))


card = lambda heading: f"[[...document.querySelectorAll('h2')].find(h => h.textContent.trim().startsWith('{heading}')).closest('section, article, .card, details') || document.body]"


def press(tab, i, j, answer):
    before = tab.js('setup.runs.length')
    tab.js(f"document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_{i}')")
    tab.js(f"(() => {{ const a = document.querySelectorAll('input[name=\"answer_{i}\"]')[{answer}]; if (a && !a.checked) a.click(); }})()")
    if (i, j) == (1, 0):  # FIGURE A1_exercise_panel_predict.png: a prediction is chosen, nothing has run yet
        photo(tab, f"[document.getElementById('experiment_{i}')]", 'A1_exercise_panel_predict.png', -2)
    tab.js(f"document.getElementById('go_{i}_{j}').click()")
    tab.wait(f'setup.runs.length > {before} && setup.runs[setup.runs.length - 1].experiment && setup.runs[setup.runs.length - 1].experiment[0] === {i}'
             f" && setup.runs[setup.runs.length - 1].experiment[1] === {j} && live.state === 'finished'", 150, f'The result of experiment {i + 1}')
    print(f'{i + 1}.{j + 1}', tab.js('resultWords(setup.runs[setup.runs.length - 1])'), flush=True)


with Chrome() as chrome, Run(EXERCISE) as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.size(1240, 2400)
    time.sleep(0.5)
    # FIGURE A1_exercise_panel_run.png: "This run" after a run with own numbers, which is not one of the six experiments.
    # So the slide "How every exercise works" does not show a result that the students should predict.
    tab.js("(() => { const v = { STOP_AT: 0.8, CRUISE: 3, SECONDS: 40 }; for (const n in v) controls[n].set(v[n]); document.getElementById('run').click(); })()")
    tab.wait("setup.runs.length === 1 && live.state === 'finished'", 150, 'The run with own numbers')
    photo(tab, card('This run'), 'A1_exercise_panel_run.png', 6)
    tab.js("document.getElementById('back').click()")
    time.sleep(1.5)
    for i, j, a in ((0, 0, 1), (1, 0, 0), (2, 0, 0), (2, 1, 0), (3, 0, 1)):
        press(tab, i, j, a)
    # FIGURE A1_exercise_panel_results.png: the table with the experiments 1 to 4 (3 has two runs). Only to check the page: it is
    # not in the slides or the book, because it gives the results away
    photo(tab, card('Results'), 'A1_exercise_panel_results.png', 6)
    clean(tab)
