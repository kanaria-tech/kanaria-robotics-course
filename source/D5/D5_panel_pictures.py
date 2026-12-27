"""Clean pictures of the control panel of the exercise D5_first_year_at_work, for the slides and the book.

    .venv/bin/python D5/D5_panel_pictures.py

A Chrome without a window opens the page of the exercise, chooses values like a student and photographs single cards.
The numbers of all experiments: python3 D5/D5_test_panel.py --all"""

import base64
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(SOURCE / 'tools'), str(SOURCE / 'D5')]
import test_panels as T  # noqa: E402
from D5_test_panel import Program  # noqa: E402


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
    tab.size(1240, 2600)
    tab.wait("document.getElementById('counter')", 20, 'The card At the counter')
    tab.wait("live.state === 'finished'", 90, 'the first run')
    n = tab.js('setup.runs.length')
    # CHANGE = less light, LEARN = after an alarm (their places in the lists): own values that are no experiment, so that the picture gives no result away
    tab.js("(() => { const v = { CHANGE: 3, LEARN: 3, SEED: 7 }; for (const n in v) controls[n].set(v[n]); document.getElementById('run').click(); })()")
    tab.wait(f"setup.runs.length > {n} && live.state === 'finished'", 90, 'The run with own numbers')
    time.sleep(0.8)
    tab.js("document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_1')")
    photo(tab, "[document.getElementById('experiment_1')]", 'D5_exercise_panel_predict.png', -2)
    photo(tab, card('At the counter'), 'D5_exercise_panel_counter.png', 4)
    photo(tab, card('Results'), 'D5_exercise_panel_results.png', 4)
    photo(tab, "[document.body]", 'D5_exercise_panel_all.png', 0)

# the upper part of the card "At the counter": cups of the week and the year, large enough to be read on a slide
from PIL import Image  # noqa: E402

im = Image.open(SOURCE / 'pictures' / 'D5_exercise_panel_counter.png')
k = im.width / 658
im.crop((int(10 * k), int(86 * k), im.width - int(10 * k), int(500 * k))).save(SOURCE / 'pictures' / 'D5_exercise_panel_year.png')
print('D5_exercise_panel_year.png')
