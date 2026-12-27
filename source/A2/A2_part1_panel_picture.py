"""Clean pictures of the control panel of the exercise A2_1_drawing_arm, taken while experiment 1 is running (no result is shown).
Runs a copy of the exercise in a hidden Webots and the page in a headless Chrome.

    .venv/bin/python A2/A2_part1_panel_picture.py

FIGURE A2_part1_exercise_panel_first.png        A2, part 1, slide "The control panel: five numbers"
FIGURE A2_part1_exercise_panel_experiments.png  book, chapter A2_1
FIGURE A2_part1_exercise_panel_run.png          book, chapter A2_1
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

OUT = ROOT + '/pictures/A2_part1_exercise_panel_%s.png'
WIDTH, SCALE = 470, 3  # a narrow page, so that its text can be read on a slide

with Chrome() as chrome, Run('A2_1_drawing_arm', mode='realtime') as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.js("document.getElementById('experiment_0').open = true")
    tab.js("document.getElementById('go_0_0').click()")
    # on the way to the start point: plan and map are there, but no distance yet, because the student guesses it before the first run
    tab.wait("live.state === 'running' && live.time > 0.3 && live.time < 1.0", 60)
    tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 2600, 'deviceScaleFactor': SCALE, 'mobile': False})
    time.sleep(0.5)
    boxes = tab.js("""[...document.querySelectorAll('section, .card')].map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h2');
        return [h ? h.textContent : '', r.x, r.y, r.width, r.height]; })""")
    end = tab.js("(() => { const r = document.getElementById('experiment_0').getBoundingClientRect(); return r.y + r.height; })()")
    plot = tab.js("(() => { const e = [...document.querySelectorAll('h3, h4, .title, div, p')].filter(e => e.textContent.trim().startsWith('Distance between plan and pen')).pop(); return e.getBoundingClientRect().y; })()")
    page = os.path.join(tempfile.mkdtemp(), 'page.png')
    tab.picture(page, whole=False)
    clean(tab)
im = cv2.imread(page)
for name, title in (('experiments', 'Experiments'), ('run', 'This run')):
    _, x, y, w, h = next(q for q in boxes if q[0].strip() == title)
    if name == 'run':  # only the map: the empty plot below it would show the size of the distance, and the student has to guess it
        h = plot - 12 - y
    q = [int(round(v * SCALE)) for v in (x, y, w, h)]
    cv2.imwrite(OUT % name, im[q[1] : q[1] + q[3], q[0] : q[0] + q[2]])
    if name == 'experiments':  # the upper part, with experiment 1 open, for the slide
        cv2.imwrite(OUT % 'first', im[q[1] : int(round((end + 46) * SCALE)), q[0] : q[0] + q[2]])
    print(OUT % name)
