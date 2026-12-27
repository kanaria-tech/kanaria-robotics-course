"""Clean pictures of the control panel of the exercise B1_1_follow_the_path. No picture gives away a result.
"first": the upper part of the list with experiment 1 open, no answer is chosen. "experiments": the whole list.
"run": the map and the curve of the first run, before the robot reaches the first bend.
Runs a copy of the exercise in a hidden Webots and the page in a headless Chrome.

    .venv/bin/python B1/B1_part1_panel_picture.py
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

OUT = ROOT + '/pictures/B1_part1_exercise_panel_%s.png'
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


with Chrome() as chrome, Run('B1_1_follow_the_path', mode='realtime') as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.js("document.getElementById('experiment_0').open = true")
    tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 2600, 'deviceScaleFactor': SCALE, 'mobile': False})
    tab.wait("live.state === 'running' && live.time > 5.2 && live.time < 6.0", 40)  # the first bend begins at 6.5 s
    card(tab, 'This run', OUT % 'run')
    card(tab, 'Experiments', OUT % 'first', "document.getElementById('experiment_3')")
    card(tab, 'Experiments', OUT % 'experiments')
    clean(tab)
