"""Clean pictures of the exercise C0_good_biscuits, for the slides and the book: the window of Webots and the control panel.

    .venv/bin/python C0/C0_panel_pictures.py

Uses the tools of the course (tools/test_panels.py, tools/run_exercise.py): a hidden Webots with a copy of the exercise and a Chrome without a window.
All values on the pictures are own values, no experiment, so no picture gives a result away.
The numbers of all experiments: .venv/bin/python tools/test_panels.py C0_good_biscuits --all"""
import base64
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SOURCE / 'tools'))
from PIL import Image  # noqa: E402
from run_exercise import Run  # noqa: E402
from test_panels import Chrome, address, clean, ready  # noqa: E402

EXERCISE, PICTURES, RAW = 'C0_good_biscuits', SOURCE / 'pictures', SOURCE / 'recordings/C0/window.png'
OWN = {'THRESHOLD': 90, 'CLEAN': 1, 'IGNORE': 50, 'SMALLEST': 2300, 'SHIFT': 7}


def photo(tab, what, name, pad=0, scale=1.4):
    """what: JavaScript that gives a list of elements; the picture is the box around all of them"""
    x, y, w, h = tab.js(f"""(() => {{ const r = ({what}).map(e => e.getBoundingClientRect());
        const x0 = Math.min(...r.map(q => q.left)), y0 = Math.min(...r.map(q => q.top)), x1 = Math.max(...r.map(q => q.right)), y1 = Math.max(...r.map(q => q.bottom));
        return [x0 + scrollX, y0 + scrollY, x1 - x0, y1 - y0]; }})()""")
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True, 'clip': {'x': x - pad, 'y': y - pad, 'width': w + 2 * pad, 'height': h + 2 * pad, 'scale': scale}})
    (PICTURES / name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h))


def prepare(copy):
    """In the second run the program takes a photo of its own window when a biscuit with a bite is under the camera."""
    p = copy / 'controllers/inspector/inspector.py'
    s = p.read_text(encoding='utf-8')
    s = s.replace('\n    factory.sort(decide(things), picture, values, threshold, raw, white, things)',
                  f'\n    factory.sort(decide(things), picture, values, threshold, raw, white, things)\n    if SHIFT == 7 and factory.places[factory.now]["kind"] == "bite" and factory.now > 20 and not hasattr(factory, "photo"):\n        factory.photo = 1\n        factory.step()\n        factory.r.exportImage({str(RAW)!r}, 100)')
    p.write_text(s, encoding='utf-8')


chart = lambda n: f"[document.querySelectorAll('.chart')[{n}]]"
card = lambda heading: f"[[...document.querySelectorAll('h2')].find(h => h.textContent.trim().startsWith('{heading}')).closest('section, article, .card, details') || document.body]"

with Chrome() as chrome, Run(EXERCISE, prepare=prepare) as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.size(1240, 2600)
    # FIGURE C0_exercise_panel_predict.png: no answer is chosen yet
    tab.js("document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_1')")
    photo(tab, "[document.getElementById('experiment_1')]", 'C0_exercise_panel_predict.png', -2)
    tab.wait("setup.runs.length === 1 && live.state === 'finished'", 150, 'The first run, with the values in the program')
    import json
    tab.js(f"(() => {{ const v = {json.dumps(OWN)}; for (const n in v) controls[n].set(v[n]); document.getElementById('run').click(); }})()")
    tab.wait("setup.runs.length > 1 && live.state === 'finished'", 150, 'The run with own values')
    print(tab.js('resultWords(setup.runs[setup.runs.length - 1])'), run.output()[-300:])
    photo(tab, chart(0), 'C0_exercise_panel_histogram.png', 10)
    photo(tab, chart(1), 'C0_exercise_panel_map.png', 10)
    clean(tab)

im = Image.open(RAW).convert('RGB')
print('window', im.size)
im.save(PICTURES / 'C0_exercise_window.png')
