"""Clean pictures of the control panel of the exercise E4_one_small_wish. "first": the list with experiment 2 open, no result is shown.
"run": experiment 5 at its end. Runs a copy of the exercise in a hidden Webots and the page in a headless Chrome.

    .venv/bin/python E4/E4_panel_pictures.py      -> pictures/E4_exercise_panel_first.png, E4_exercise_panel_run.png
"""
import os
import sys
import tempfile
import time

import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run
from test_panels import Chrome, address, clean, ready, start_experiment

WIDTH, SCALE = 470, 3  # a narrow page, so that its text can be read on a slide


def card(tab, title, name, until=None):
    """Cuts one card out of the page. until: the last element that is still in the picture."""
    q = tab.js("""(() => { const c = [...document.querySelectorAll('section, .card')].find(e => (e.querySelector('h2') || {}).textContent.trim() === '%s');
        const r = c.getBoundingClientRect(), u = %s; return [r.x, r.y, r.width, (u ? u.getBoundingClientRect().bottom : r.bottom) - r.y]; })()""" % (title, until or 'null'))
    page = os.path.join(tempfile.mkdtemp(prefix='panel_'), 'page.png')
    tab.picture(page, whole=False)
    x, y, w, h = (int(round(v * SCALE)) for v in q)
    im = cv2.imread(page)[y : y + h, x : x + w]
    out = ROOT + f'/pictures/E4_exercise_panel_{name}.png'
    cv2.imwrite(out, im)
    print(out, im.shape)


with Chrome() as chrome, Run('E4_one_small_wish') as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.js("document.getElementById('experiment_1').open = true")
    tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 2600, 'deviceScaleFactor': SCALE, 'mobile': False})
    time.sleep(0.5)
    card(tab, 'Experiments', 'first', "document.getElementById('experiment_4')")
    start_experiment(tab, 4, 0, 'All six')
    tab.wait('setup.runs.some(r => r.experiment && r.experiment[0] === 4)', 150, 'The result of experiment 5')
    time.sleep(0.5)
    card(tab, 'This run', 'run')
    clean(tab)
