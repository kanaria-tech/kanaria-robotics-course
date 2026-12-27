"""Clean pictures of the control panel of the exercise D0_sixteen_pixels, for the slides and the book.

    .venv/bin/python D0/D0_panel_pictures.py

A Chrome without a window opens the page of the exercise. It presses experiments like a student and photographs single cards.
The numbers of all experiments: python3 D0/D0_test_panel.py --all"""

import base64
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(SOURCE / 'tools'), str(SOURCE / 'D0')]
import test_panels as T  # noqa: E402
from D0_test_panel import Program, press  # noqa: E402


def photo(tab, what, name, pad=0):
    """what: JavaScript that gives a list of elements; the picture is the box around all of them"""
    x, y, w, h = tab.js(f"""(() => {{ const r = ({what}).map(e => e.getBoundingClientRect());
        const x0 = Math.min(...r.map(q => q.left)), y0 = Math.min(...r.map(q => q.top)), x1 = Math.max(...r.map(q => q.right)), y1 = Math.max(...r.map(q => q.bottom));
        return [x0 + scrollX, y0 + scrollY, x1 - x0, y1 - y0]; }})()""")
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True, 'clip': {'x': x - pad, 'y': y - pad, 'width': w + 2 * pad, 'height': h + 2 * pad, 'scale': 2}})
    (SOURCE / 'pictures' / name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h))


card = lambda heading: f"[[...document.querySelectorAll('h2')].find(h => h.textContent.trim().startsWith('{heading}')).closest('section, article, .card, details') || document.body]"

with T.Chrome() as chrome, Program() as run:
    tab = chrome.tab(run.url)
    T.ready(tab)
    tab.size(1240, 2400)
    time.sleep(0.5)
    tab.js("document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_0')")
    tab.js("(() => { const a = document.querySelectorAll('input[name=\"answer_0\"]')[1]; if (a && !a.checked) a.click(); })()")
    photo(tab, "[document.getElementById('experiment_0')]", 'D0_exercise_panel_predict.png', -2)
    # own values that are no experiment, so that the picture gives no result away
    tab.js("(() => { const v = { EXAMPLES: 100, ROUNDS: 40, SEED: 7 }; for (const n in v) controls[n].set(v[n]); document.getElementById('run').click(); })()")
    tab.wait("setup.runs.length === 1 && live.state === 'finished'", 60, 'The run with own numbers')
    time.sleep(0.8)
    photo(tab, card('This run'), 'D0_exercise_panel_run.png', 4)
    photo(tab, card('Inside the network'), 'D0_exercise_panel_inside.png', 4)
    photo(tab, card('Results'), 'D0_exercise_panel_results.png', 4)

# the upper part of the card "Inside the network", large enough to be read on a slide
from PIL import Image  # noqa: E402

im = Image.open(SOURCE / 'pictures' / 'D0_exercise_panel_inside.png')
k = im.width / 658
im.crop((int(12 * k), int(87 * k), im.width - int(12 * k), int(557 * k))).save(SOURCE / 'pictures' / 'D0_exercise_panel_cup.png')
print('D0_exercise_panel_cup.png')
