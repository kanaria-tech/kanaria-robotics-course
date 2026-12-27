"""Clean pictures of the control panels of the two exercises of lecture C3, taken while an experiment is running (no result is shown).
Runs a copy of the exercise in a hidden Webots and the page in a headless Chrome. For the deck and for the chapter.

    .venv/bin/python C3/C3_shared_panel_pictures.py C3_1      or C3_2
"""
# FIGURE C3_part1_exercise_panel_first.png
#        The control panel of the exercise | only this one: python3 C3/C3_shared_panel_pictures.py C3_1
# FIGURE C3_part2_exercise_panel_first.png
#        The control panel of the exercise | only this one: python3 C3/C3_shared_panel_pictures.py C3_2
import os
import sys
import tempfile
import time

import cv2
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run
from test_panels import Chrome, address, clean, ready

WIDTH, SCALE = 470, 3  # a narrow page, so that its text can be read on a slide
# deck: exercise, number of the experiment, number of its run, its answer that is chosen, simulated seconds at the moment of the picture
PICTURES = {'C3_1': ('C3_1_find_the_dock', 1, 1, 2, 5), 'C3_2': ('C3_2_how_sure', 1, 1, 2, 35)}


def take(deck):
    exercise, number, run_number, answer, moment = PICTURES[deck]
    out = f'{ROOT}/pictures/{deck[:2]}_part{deck[3]}_exercise_panel_%s.png'
    i, j = number - 1, run_number - 1
    with Chrome() as chrome, Run(exercise, mode='realtime') as run:
        tab = chrome.tab(address(run))
        ready(tab)
        tab.js(f"document.getElementById('experiment_{i}').open = true")
        tab.js(f"document.querySelectorAll('input[name=\"answer_{i}\"]')[{answer - 1}].click()")
        tab.js(f"document.getElementById('go_{i}_{j}').click()")
        tab.wait("live.state === 'running' && live.time < 3", 60)
        tab.wait(f"live.state === 'running' && live.time > {moment}", 240)
        tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 3000, 'deviceScaleFactor': SCALE, 'mobile': False})
        time.sleep(0.5)
        boxes = tab.js("""[...document.querySelectorAll('section, .card')].map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h2');
            return [h ? h.textContent : '', r.x, r.y, r.width, r.height]; })""")
        end = tab.js("(() => { const e = [...document.querySelectorAll('.experiment')].find(q => q.open).nextElementSibling; return e.getBoundingClientRect().bottom; })()")
        page = os.path.join(tempfile.gettempdir(), f'{deck}_panel_page.png')
        tab.picture(page, whole=False)
        clean(tab)
    im = cv2.imread(page)
    os.remove(page)
    for name, title in (('experiments', 'Experiments'), ('run', 'This run')):
        x, y, w, h = [int(round(v * SCALE)) for v in next(b for b in boxes if b[0].strip() == title)[1:]]
        cv2.imwrite(out % name, im[y:y + h, x:x + w])
        # the chapter: the same picture with 256 colours, a quarter of the size
        Image.open(out % name).convert('RGB').quantize(256).save(f'{ROOT}/../book/fig/{deck}/exercise_panel_{name}.png', optimize=True)
        print(out % name, w, h)
        if name == 'experiments':  # the upper part, down to the experiment behind the open one, for the slide
            cv2.imwrite(out % 'first', im[y:int(round(end * SCALE)), x:x + w])


if __name__ == '__main__':
    for d in sys.argv[1:] or PICTURES:
        take(d)
