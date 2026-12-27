"""Clean pictures of the control panel of the exercise B3_find_the_hole: B3_exercise_panel.png (slide), B3_exercise_panel_map.png (book).
A copy of the exercise runs in a hidden Webots and the page in a headless Chrome. The run uses lines of 1.2 mm, which is none of the experiments,
so the pictures do not show a result that students should predict.

    .venv/bin/python B3/B3_panel_pictures.py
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

WIDTH, SCALE = 930, 2
page = os.path.join(tempfile.mkdtemp(), 'panel.png')

with Chrome() as chrome, Run('B3_find_the_hole') as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.js("(() => { controls.PATTERN.set(1); controls.LINE_DISTANCE.set(1.2); document.getElementById('run').click(); })()")
    tab.wait("setup.runs.length === 1 && live.state === 'finished'", 150, 'The run with own numbers')
    tab.js("document.getElementById('experiment_0').open = true")
    tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 2300, 'deviceScaleFactor': SCALE, 'mobile': False})
    time.sleep(1.0)
    boxes = tab.js("""[...document.querySelectorAll('section, .card')].map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h2');
        return [h ? h.textContent : '', r.x, r.y, r.width, r.height]; })""")
    heads = tab.js("""['The search from above', 'How deep is the pin?'].map(t => { const e = [...document.querySelectorAll('h2, h3, h4, p, div, span, figcaption')]
        .filter(e => e.textContent.trim().startsWith(t)).pop(); return e.getBoundingClientRect().y; })""")
    tab.picture(page, whole=False)
    clean(tab)
im = cv2.imread(page)
box = {b[0].strip(): [int(round(v * SCALE)) for v in b[1:]] for b in boxes}
x, y, w, h = box['This run']
first, last = (int(round(v * SCALE)) for v in heads)
cv2.imwrite(ROOT + '/pictures/B3_exercise_panel.png', im[y - 16 : last - 14, : x + w + 16])  # the top of the panel, down to the end of the map
cv2.imwrite(ROOT + '/pictures/B3_exercise_panel_map.png', im[first - 14 : last - 14, x + 4 : x + w - 4])
print(box, first, last)
