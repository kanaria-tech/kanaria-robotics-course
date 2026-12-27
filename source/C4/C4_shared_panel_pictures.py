"""Clean pictures of the control panels of the two exercises of lecture C4: the experiments (the first one is open), and "This run"
at the end of another experiment, when the map of the robot is on the page.
Runs a copy of the exercise in a hidden Webots and the page in a headless Chrome. For the deck and for the chapter.

    .venv/bin/python C4/C4_shared_panel_pictures.py C4_1      or C4_2
"""
# FIGURE C4_part1_exercise_panel_first.png
#        The control panel of the exercise | only this one: python3 C4/C4_shared_panel_pictures.py C4_1
# FIGURE C4_part2_exercise_panel_first.png
#        The control panel of the exercise | only this one: python3 C4/C4_shared_panel_pictures.py C4_2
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
# deck: exercise, number of the experiment for the picture "This run", number of its run
PICTURES = {'C4_1': ('C4_1_museum_at_night', 3, 1), 'C4_2': ('C4_2_long_corridor', 4, 1)}


def boxes(tab):
    """Title, left, top, width, height of every part of the page."""
    return tab.js("""[...document.querySelectorAll('section, .card')].map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h2');
        return [h ? h.textContent : '', r.x, r.y, r.width, r.height]; })""")


def photo(tab, deck, title, name, end=None):
    """One part of the page: for the deck, and with 256 colours (a quarter of the size) for the chapter."""
    tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 3000, 'deviceScaleFactor': SCALE, 'mobile': False})
    time.sleep(0.8)
    x, y, w, h = [int(round(v * SCALE)) for v in next(b for b in boxes(tab) if b[0].strip() == title)[1:]]
    if end:
        end = int(round(tab.js(end) * SCALE))
    page = os.path.join(tempfile.gettempdir(), f'{deck}_panel_page.png')
    tab.picture(page, whole=False)
    im = cv2.imread(page)
    os.remove(page)
    out = f'{ROOT}/pictures/{deck[:2]}_part{deck[3]}_exercise_panel_%s.png'
    cv2.imwrite(out % name, im[y:y + h, x:x + w])
    Image.open(out % name).convert('RGB').quantize(256).save(f'{ROOT}/../book/fig/{deck}/exercise_panel_{name}.png', optimize=True)
    print(out % name, w, h)
    if end:  # the upper part, down to the experiment behind the open one, for the slide
        cv2.imwrite(out % 'first', im[y:end, x:x + w])


def take(deck):
    exercise, number, run_number = PICTURES[deck]
    i, j = number - 1, run_number - 1
    with Chrome() as chrome, Run(exercise, mode='fast') as run:
        tab = chrome.tab(address(run))
        ready(tab)
        tab.js("document.getElementById('experiment_0').open = true")
        tab.js("document.querySelectorAll('input[name=\"answer_0\"]')[1].click()")
        photo(tab, deck, 'Experiments', 'experiments',
              "[...document.querySelectorAll('.experiment')].find(q => q.open).nextElementSibling.getBoundingClientRect().bottom")
        for words in 'Clear the table', 'Yes, delete':  # the run at the start would be a grey curve in the picture
            button = f"[...document.querySelectorAll('button')].find(b => b.textContent === '{words}')"
            tab.wait(f"!!{button}", 240)
            tab.js(button + '.click()')
        time.sleep(1)
        tab.js(f"document.getElementById('experiment_{i}').open = true")
        tab.js(f"document.getElementById('go_{i}_{j}').click()")
        tab.wait("live.state === 'running'", 60)
        tab.wait("live.state !== 'running'", 240)
        photo(tab, deck, 'This run', 'run')
        clean(tab)


if __name__ == '__main__':
    for d in sys.argv[1:] or PICTURES:
        take(d)
