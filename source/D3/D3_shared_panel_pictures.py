"""Clean pictures of the control panels of the two exercises of D3 for slides and chapters.
Runs a copy of the exercise in a hidden Webots and the page in a headless Chrome. In source/:

    .venv/bin/python D3/D3_shared_panel_pictures.py D3_1        pictures/D3_part1_exercise_panel_first.png and _run.png
    .venv/bin/python D3/D3_shared_panel_pictures.py D3_2        the same for part 2

first: the first experiment, down to its buttons. run: the card "This run" at the end of the run, without the grey curves of older runs."""
# FIGURE D3_part1_exercise_panel_first.png: the first experiment on the control panel, part 1
# FIGURE D3_part2_exercise_panel_first.png: the first experiment on the control panel, part 2
import os
import sys
import tempfile
import time

import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run
from test_panels import Chrome, address, clean, ready

# exercise, first words of the pictures, experiment and button (counted from 0) of the picture "run", number of the answer
# The picture stands beside the first guess, so it must not show an answer: for D3_2 the usual test, whose result the companies have told already.
WHAT = {'D3_1': ('D3_1_birthday_cake', 'D3_part1', 0, 2, 0), 'D3_2': ('D3_2_honest_test', 'D3_part2', 0, 0, 3)}
WIDTH, SCALE = (620, 470), 3  # width of the page for the pictures first and run: narrow, so that the text can be read on a slide
exercise, name, e, b, answer = WHAT[sys.argv[1]]
OUT = ROOT + '/pictures/' + name + '_exercise_panel_%s.png'
folder = tempfile.mkdtemp()

with Chrome() as chrome, Run(exercise) as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.js("document.getElementById('experiment_0').open = true")
    tab.js(f"document.querySelectorAll('input[name=\"answer_0\"]')[{answer}].click()")
    tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH[0], 'height': 2600, 'deviceScaleFactor': SCALE, 'mobile': False})
    time.sleep(0.5)
    boxes = "[...document.querySelectorAll('section, .card')].map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h2'); return [h ? h.textContent : '', r.x, r.y, r.width, r.height]; })"
    before, place = folder + '/before.png', tab.js(boxes)
    buttons = tab.js("Math.max(...[...document.querySelectorAll('[id^=\"go_0_\"]')].map(e => e.getBoundingClientRect().bottom))")
    tab.picture(before, whole=False)
    tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH[1], 'height': 2600, 'deviceScaleFactor': SCALE, 'mobile': False})
    tab.js(f"document.getElementById('experiment_{e}').open = true")
    tab.js(f"document.getElementById('go_{e}_{b}').click()")
    tab.wait(f"live.state === 'finished' && setup.runs.some(r => r.experiment && r.experiment[0] === {e})", 400)
    tab.js("(byHand = true, picked = [], results(), draw(), 0)")  # without the grey curve of the first run: it would show an answer, too
    time.sleep(1)
    after, place2 = folder + '/after.png', tab.js(boxes)
    tab.picture(after, whole=False)
    clean(tab)
for page, title, out, q in ((before, 'Experiments', 'first', place), (after, 'This run', 'run', place2)):
    im = cv2.imread(page)
    _, x, y, w, h = next(r for r in q if r[0].strip() == title)
    if out == 'first':
        h = buttons + 16 - y
    x, y, w, h = (int(round(v * SCALE)) for v in (x, y, w, h))
    cv2.imwrite(OUT % out, im[y:y + h, x:x + w])
    print(OUT % out, w, h)
