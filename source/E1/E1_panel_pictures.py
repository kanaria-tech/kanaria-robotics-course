"""Pictures of the control panel for the slides and the chapter: a copy of the exercise in a hidden Webots, the page in a headless Chrome.

    .venv/bin/python E1/E1_panel_pictures.py            both exercises of E1 -> pictures/E1_part1_exercise_panel_first.png, ..._run.png
    .venv/bin/python E1/E1_panel_pictures.py part2      only one of them

E2_panel_pictures.py and E3_panel_pictures.py use take(), too."""
import sys
import time
from pathlib import Path

import cv2

SOURCE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SOURCE / 'tools'))
from run_exercise import Run  # noqa: E402
from test_panels import Chrome, address, clean, ready  # noqa: E402

WIDTH, SCALE = 470, 3  # a narrow page, so that its text can be read on a slide


def take(exercise, name, experiment, run, until, answer=0, fast=False, seconds=200, values=None):
    """Opens the experiment and chooses an answer: picture "first", the card with the experiments down to the end of the open one.
    Presses the button and waits until the JavaScript condition is true: picture "run", the card "This run".
    values: then no button is pressed, and the card shows the first run with these values. For a picture that gives no result away."""
    with Chrome() as chrome, Run(exercise, values, mode='fast' if fast else 'realtime') as webots:
        tab = chrome.tab(address(webots))
        ready(tab)
        tab.js(f"document.getElementById('experiment_{experiment}').open = true")
        tab.js(f"document.querySelectorAll('input[name=\"answer_{experiment}\"]')[{answer}].click()")
        tab.call('Emulation.setDeviceMetricsOverride', {'width': WIDTH, 'height': 3400, 'deviceScaleFactor': SCALE, 'mobile': False})
        card(tab, name, 'first', 'Experiments', f"document.getElementById('experiment_{experiment}').getBoundingClientRect().bottom")
        if not values:
            tab.js(f"document.getElementById('go_{experiment}_{run}').click()")
        tab.wait(until, seconds)
        card(tab, name, 'run', 'This run')
        clean(tab)


def card(tab, name, word, title, end=None):
    """One card of the page as a picture. end: where it stops, in JavaScript (else the whole card)."""
    time.sleep(0.6)
    cards = tab.js("""[...document.querySelectorAll('section, .card')].map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h2');
        return [h ? h.textContent.trim() : '', r.x, r.y, r.width, r.height]; })""")
    _, x, y, w, h = next(c for c in cards if c[0] == title)
    h = tab.js(end) - y if end else h
    page = SOURCE.parent / 'work' / 'tmp' / f'{name}_page.png'
    tab.picture(str(page), whole=False)
    im = cv2.imread(str(page))
    q = [int(round(v * SCALE)) for v in (x, y, w, h)]
    out = SOURCE / 'pictures' / f'{name}_exercise_panel_{word}.png'
    cv2.imwrite(str(out), im[q[1]:q[1] + q[3], q[0]:q[0] + q[2]])
    print(out.name, q[2], 'x', q[3])


if __name__ == '__main__':
    if 'part2' not in sys.argv:
        # early in the run, so that the picture does not answer the question of the experiment
        take('E1_1_flock_with_bad_radio', 'E1_part1', 0, 0, "live.state === 'running' && live.time > 9 && live.time < 14")
    if 'part1' not in sys.argv:
        # values that are in none of the eight experiments: the picture stands right after the first guess. Two robots wait at the end
        take('E1_2_small_warehouse', 'E1_part2', 0, 0, "live.state === 'finished' && setup.runs.length > 0", answer=1, fast=True,
             values={'ROBOTS': '10', 'PATHS': '"booked"', 'ONE_WAY': 'True'})
