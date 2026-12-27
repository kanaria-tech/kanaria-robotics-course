"""Pictures of the control panel of the exercise C8_left_or_right, for the slides and the book.

    .venv/bin/python C8/C8_panel_pictures.py

A Chrome without a window opens the page of the exercise in a hidden Webots, presses like a student and photographs single cards."""
import base64
import json
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(SOURCE / 'tools')]
import test_panels as T  # noqa: E402

NAME = 'C8_left_or_right'


def photo(tab, what, name, pad=0):
    """what: JavaScript that gives a list of elements; the picture is the box around all of them"""
    x, y, w, h = tab.js(f"""(() => {{ const r = ({what}).map(e => e.getBoundingClientRect());
        const x0 = Math.min(...r.map(q => q.left)), y0 = Math.min(...r.map(q => q.top)), x1 = Math.max(...r.map(q => q.right)), y1 = Math.max(...r.map(q => q.bottom));
        return [x0 + scrollX, y0 + scrollY, x1 - x0, y1 - y0]; }})()""")
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True, 'clip': {'x': x - pad, 'y': y - pad, 'width': w + 2 * pad, 'height': h + 2 * pad, 'scale': 2}})
    (SOURCE / 'pictures' / name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h), flush=True)


card = lambda heading: f"[[...document.querySelectorAll('h2')].find(h => h.textContent.trim().startsWith('{heading}')).closest('section, article, .card, details') || document.body]"

with T.Chrome() as chrome, T.Run(NAME) as run:
    tab = chrome.tab(T.address(run))
    T.ready(tab)
    tab.size(1240, 2600)
    time.sleep(0.5)
    print([h for h in tab.js("[...document.querySelectorAll('h2')].map(h => h.textContent.trim())")])
    tab.js("document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_2')")
    photo(tab, "[document.getElementById('experiment_2')]", 'C8_exercise_panel_predict.png', -2)
    # own values that are no experiment, so that the picture gives no result away
    own = {'SURE': 0.97, 'EYE': 0.78, 'LUCK': 8}
    tab.wait("live.state === 'finished'", 240, 'The first run, with the values of the program')      # it stays in the picture as thin grey lines
    before = tab.js("setup.runs.length")
    tab.js("(() => { const v = %s; for (const n in v) controls[n].set(v[n]); document.getElementById('run').click(); })()" % json.dumps(own))
    tab.wait(f"setup.runs.length > {before} && live.state === 'finished'", 240, 'The run with own numbers')
    time.sleep(0.8)
    photo(tab, card('This run'), 'C8_exercise_panel_run.png', 4)
    photo(tab, card('Results'), 'C8_exercise_panel_results.png', 4)
    print(tab.js("resultWords(setup.runs[setup.runs.length - 1])"))

# the two drawings of the card "This run", large enough to be read on a slide
from PIL import Image  # noqa: E402

im = Image.open(SOURCE / 'pictures' / 'C8_exercise_panel_run.png').convert('RGB')
k = im.width / 650
im.crop((int(20 * k), int(146 * k), im.width - int(4 * k), int(596 * k))).save(SOURCE / 'pictures' / 'C8_exercise_panel_map.png')
im.crop((int(20 * k), int(606 * k), im.width - int(4 * k), int(896 * k))).save(SOURCE / 'pictures' / 'C8_exercise_panel_curve.png')
