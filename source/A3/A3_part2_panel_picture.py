"""Clean pictures of the control panel of the exercise A3_2_ten_centimetres, taken while experiment 1 is running (the table of results is still empty).
Runs a copy of the exercise in a hidden Webots and the page in a headless Chrome.

    .venv/bin/python A3/A3_part2_panel_picture.py

FIGURE A3_part2_exercise_panel_first.png        A3, part 2, slide "The control panel: seven numbers"
FIGURE A3_part2_exercise_panel_experiments.png  book, chapter A3_2
FIGURE A3_part2_exercise_panel_run.png          book, chapter A3_2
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

OUT = ROOT + '/pictures/A3_part2_exercise_panel_%s.png'
WIDTH, SCALE = 470, 3  # a narrow page, so that its text can be read on a slide

with Chrome() as chrome, Run('A3_2_ten_centimetres', mode='realtime') as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.js("document.getElementById('experiment_0').open = true")
    tab.js("document.getElementById('go_0_0').click()")
    tab.wait("live.state === 'running' && live.time > 27 && live.time < 33", 60)
    tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 2600, 'deviceScaleFactor': SCALE, 'mobile': False})
    time.sleep(0.5)
    boxes = tab.js("""[...document.querySelectorAll('section, .card')].map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h2');
        return [h ? h.textContent : '', r.x, r.y, r.width, r.height]; })""")
    end = tab.js("(() => { const r = document.getElementById('experiment_0').getBoundingClientRect(); return r.y + r.height; })()")
    page = os.path.join(tempfile.mkdtemp(), 'page.png')
    tab.picture(page, whole=False)
    clean(tab)
im = cv2.imread(page)
for name, title in (('experiments', 'Experiments'), ('run', 'This run')):
    _, x, y, w, h = next(q for q in boxes if q[0].strip() == title)
    q = [int(round(v * SCALE)) for v in (x, y, w, h)]
    cv2.imwrite(OUT % name, im[q[1] : q[1] + q[3], q[0] : q[0] + q[2]])
    if name == 'experiments':  # the upper part, with experiment 1 open, for the slide
        cv2.imwrite(OUT % 'first', im[q[1] : int(round((end + 46) * SCALE)), q[0] : q[0] + q[2]])
    print(OUT % name)
