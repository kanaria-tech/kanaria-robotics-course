"""Clean pictures of the control panels of the two exercises of D2 for slides and chapters.
Runs a copy of the exercise in a hidden Webots and the page in a headless Chrome. In source/:

    .venv/bin/python D2/D2_shared_panel_pictures.py D2_1        pictures/D2_part1_exercise_panel_experiments.png, _run.png, _map.png
    .venv/bin/python D2/D2_shared_panel_pictures.py D2_2        the same for part 2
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

# exercise, first words of the pictures, experiment and button (counted from 0). No answer is chosen: the reader should predict first.
# Values: then no button is pressed, and the card shows the first run with these values. D2_2 has values that are in none of the
# six experiments, because the pictures stand beside the first guess and must not answer it
WHAT = {'D2_1': ('D2_1_too_weak', 'D2_part1', 0, 0, None),
        'D2_2': ('D2_2_stay_on_the_road', 'D2_part2', 0, 0, {'KICK': '60', 'TRIALS': '6', 'SEED': '7'})}
WIDTH, SCALE = 470, 3  # a narrow page, so that its text can be read on a slide
exercise, name, e, b, values = WHAT[sys.argv[1]]
OUT = ROOT + '/pictures/' + name + '_exercise_panel_%s.png'
folder = tempfile.mkdtemp()

with Chrome() as chrome, Run(exercise, values) as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.js(f"document.getElementById('experiment_{e}').open = true")
    tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 2600, 'deviceScaleFactor': SCALE, 'mobile': False})
    time.sleep(0.5)
    boxes = "[...document.querySelectorAll('section, .card')].map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h2'); return [h ? h.textContent : '', r.x, r.y, r.width, r.height]; })"
    before, place = folder + '/before.png', tab.js(boxes)
    tab.picture(before, whole=False)
    if values:
        tab.wait("live.state === 'finished' && setup.runs.length > 0", 240)
        print(tab.js('resultWords(setup.runs[setup.runs.length - 1])'))
    else:
        tab.js(f"document.getElementById('go_{e}_{b}').click()")
        tab.wait(f"live.state === 'finished' && setup.runs.some(r => r.experiment && r.experiment[0] === {e})", 240)
    time.sleep(1)
    end = tab.js("document.querySelector('.chart').getBoundingClientRect().bottom")          # of the map
    after, place2 = folder + '/after.png', tab.js(boxes)
    tab.picture(after, whole=False)
    clean(tab)
for page, title, out, q in ((before, 'Experiments', 'experiments', place), (after, 'This run', 'run', place2)):
    im = cv2.imread(page)
    _, x, y, w, h = next(r for r in q if r[0].strip() == title)
    x, y, w, h = (int(round(v * SCALE)) for v in (x, y, w, h))
    cv2.imwrite(OUT % out, im[y:y + h, x:x + w])
    if out == 'run':      # the same without the curves below the map
        cv2.imwrite(OUT % 'map', im[y:int((end + 14) * SCALE), x:x + w])
    print(OUT % out, w, h)
