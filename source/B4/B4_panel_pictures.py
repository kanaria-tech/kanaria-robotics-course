"""Clean pictures of the control panel of the exercise B4_through_the_door, for the book: B4_exercise_panel_experiments.png, B4_exercise_panel_run.png.
A copy of the exercise runs in a hidden Webots and the page in a headless Chrome. The run has a closer of 45 N, which is none of the experiments,
and the picture is taken while the door opens. So it does not show a result that students should predict.

    .venv/bin/python B4/B4_panel_pictures.py
"""
import os
import sys
import tempfile
import time

import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run  # noqa: E402
from test_panels import Chrome, address, clean, ready  # noqa: E402

WIDTH, SCALE = 470, 3  # a narrow page, so that its text can be read
page = os.path.join(tempfile.mkdtemp(), 'panel.png')

with Chrome() as chrome, Run('B4_through_the_door', mode='realtime') as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.js("document.getElementById('experiment_0').open = true")
    tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 2700, 'deviceScaleFactor': SCALE, 'mobile': False})
    tab.js("(() => { controls.CLOSER.set(45); document.getElementById('run').click(); })()")
    tab.wait("[...document.querySelectorAll('section, .card')].some(e => e.textContent.includes('CLOSER = 45')) && live.now.angle > 20", 150, 'The door opens')
    boxes = tab.js("""[...document.querySelectorAll('section, .card')].map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h2');
        return [h ? h.textContent : '', r.x, r.y, r.width, r.height]; })""")
    tab.picture(page, whole=False)
    clean(tab)
im = cv2.imread(page)
for name, title in (('experiments', 'Experiments'), ('run', 'This run')):
    b = next(q for q in boxes if q[0].strip() == title)
    x, y, w, h = (int(round(v * SCALE)) for v in b[1:])
    cv2.imwrite(f'{ROOT}/pictures/B4_exercise_panel_{name}.png', im[y : y + h, x : x + w])
    print(name, w, h)
