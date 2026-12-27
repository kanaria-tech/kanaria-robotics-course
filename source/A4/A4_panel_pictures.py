"""Clean pictures of the control panels of the two exercises of lecture A4, taken while experiment 1 is running (no result is shown).
Runs a copy of the exercise in a hidden Webots and the page in a headless Chrome.

    .venv/bin/python A4/A4_panel_pictures.py part1
    .venv/bin/python A4/A4_panel_pictures.py part2

-> pictures/A4_part1_exercise_panel_first.png (slide), _experiments.png and _run.png (book)
"""
# FIGURE A4_part1_exercise_panel_first.png: the first experiment on the control panel, part 1
# FIGURE A4_part2_exercise_panel_first.png: the first experiment on the control panel, part 2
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
#        exercise, between these seconds of the simulation, height of the part for the slide (points of the page)
PARTS = {'part1': ('A4_1_climb_the_ramp', 4.0, 5.0, 500), 'part2': ('A4_2_gentle_grip', 11.0, 12.0, 530)}

for part in sys.argv[1:] or PARTS:
    exercise, begin, end, cut = PARTS[part]
    out = f'{ROOT}/pictures/A4_{part}_exercise_panel_%s.png'
    with tempfile.TemporaryDirectory() as folder, Chrome() as chrome, Run(exercise, mode='realtime') as run:
        tab = chrome.tab(address(run))
        ready(tab)
        tab.js("document.getElementById('experiment_0').open = true")
        tab.js("document.querySelectorAll('input[name=\"answer_0\"]')[0].click()")
        tab.js("document.getElementById('go_0_0').click()")
        tab.wait(f"live.state === 'running' && live.time > {begin} && live.time < {end}", 60)
        tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 2800, 'deviceScaleFactor': SCALE, 'mobile': False})
        time.sleep(0.3)
        boxes = tab.js("""[...document.querySelectorAll('section, .card')].map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h2');
            return [h ? h.textContent : '', r.x, r.y, r.width, r.height]; })""")
        page = folder + '/page.png'
        tab.picture(page, whole=False)
        clean(tab)
        im = cv2.imread(page)
    for name, title in (('experiments', 'Experiments'), ('run', 'This run')):
        b = [q for q in boxes if q[0].strip() == title]
        print(part, title, b, im.shape)
        _, x, y, w, h = b[0]
        x0, y0, x1, y1 = [int(round(v * SCALE)) for v in (x, y, x + w, y + h)]
        cv2.imwrite(out % name, im[y0:y1, x0:x1])
        if name == 'experiments':  # the upper part, with experiment 1 open, for the slide
            cv2.imwrite(out % 'first', im[y0:min(y1, int(y0 + cut * SCALE)), x0:x1])
