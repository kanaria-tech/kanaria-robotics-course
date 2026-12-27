"""Clean pictures of the control panels of the two exercises of B2. "first": the list with experiment 1 open, no result is shown.
"run": the first run, with the values in the program, at its end. Runs a copy of the exercise in a hidden Webots and the page in a headless Chrome.

    .venv/bin/python B2/B2_shared_panel_pictures.py [part1] [part2]
"""
import os
import sys
import tempfile
import time

import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run
from test_panels import Chrome, address, clean, ready

WIDTH, SCALE = 470, 3  # a narrow page, so that its text can be read on a slide


def card(tab, title, out, until=None):
    """Cuts one card out of the page. until: the last element that is still in the picture."""
    q = tab.js("""(() => { const c = [...document.querySelectorAll('section, .card')].find(e => (e.querySelector('h2') || {}).textContent.trim() === '%s');
        const r = c.getBoundingClientRect(), u = %s; return [r.x, r.y, r.width, (u ? u.getBoundingClientRect().bottom : r.bottom) - r.y]; })()""" % (title, until or 'null'))
    page = os.path.join(tempfile.mkdtemp(prefix='panel_'), 'page.png')
    tab.picture(page, whole=False)
    x, y, w, h = (int(round(v * SCALE)) for v in q)
    im = cv2.imread(page)[y : y + h, x : x + w]
    cv2.imwrite(out, im)
    print(out, im.shape)


for part, exercise in (('part1', 'B2_1_around_the_post'), ('part2', 'B2_2_wipe_the_glass')):
    if sys.argv[1:] and part not in sys.argv[1:]:
        continue
    out = ROOT + '/pictures/B2_%s_exercise_panel_%%s.png' % part
    with Chrome() as chrome, Run(exercise) as run:
        tab = chrome.tab(address(run))
        ready(tab)
        tab.js("document.getElementById('experiment_0').open = true")
        tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 2600, 'deviceScaleFactor': SCALE, 'mobile': False})
        time.sleep(0.5)
        card(tab, 'Experiments', out % 'first', "document.getElementById('experiment_3')")
        tab.wait("live.state === 'finished' && setup.runs.length > 0", 90)
        time.sleep(0.5)
        card(tab, 'This run', out % 'run')
        clean(tab)
