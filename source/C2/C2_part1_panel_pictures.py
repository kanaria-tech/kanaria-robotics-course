"""Clean pictures of the control panel of the exercise C2_1_your_simulator, for the slides and the book.

    .venv/bin/python C2/C2_part1_panel_pictures.py

    pictures/C2_part1_exercise_panel.png       experiment 3 is open, before its run
    pictures/C2_part1_exercise_panel_run.png   experiment 1 during the first fall, before the first contact: the picture
                                               must not show a result, because the students guess it on the next slide

A hidden Webots with a copy of the exercise and a Chrome without a window (tools/run_exercise.py, tools/test_panels.py)."""
import base64
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SOURCE / 'tools'))
from run_exercise import Run  # noqa: E402
from test_panels import Chrome, address, clean, ready  # noqa: E402

CONTACT = 0.45                                                 # seconds: the first contact of the balls with the floor


def card(heading):
    return f"[...document.querySelectorAll('h2')].find(h => h.textContent.trim() === '{heading}').closest('section, .card')"


def photo(tab, element, name, until=None):
    """element: what is photographed. until: the picture ends above this element."""
    x, y, w, h = tab.js(f"(() => {{ const r = ({element}).getBoundingClientRect(); return [r.x + scrollX, r.y + scrollY, r.width, r.height]; }})()")
    if until:
        h = tab.js(f"({until}).getBoundingClientRect().y + scrollY") - y
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True, 'clip': {'x': x, 'y': y, 'width': w, 'height': h, 'scale': 3}})
    (SOURCE / 'pictures' / name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h))


with Chrome() as chrome, Run('C2_1_your_simulator', mode='realtime') as run:
    tab = chrome.tab(address(run))
    ready(tab)
    tab.size(470, 6000)                                        # so high that there is no scroll bar
    tab.wait("setup.runs.length === 1 && live.state === 'finished'", 150, 'The first run, with the values in the program')
    tab.js("document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_2')")
    tab.js("document.querySelectorAll('input[name=\"answer_2\"]')[0].click()")
    photo(tab, card('Experiments'), 'C2_part1_exercise_panel.png', until="document.getElementById('experiment_4')")
    tab.js("send({ t: 'clear' })")                            # in the copy: without the earlier run, whose curve would show the result
    tab.wait('setup.runs.length === 0', 30, 'The table is empty')
    # the page stops listening in the middle of the first fall
    tab.js("(() => { const listen = receive; receive = m => { if (!(live.state === 'running' && live.time >= 0.2)) listen(m); }; })()")
    tab.js("document.getElementById('go_0_0').click()")
    tab.wait("live.state === 'running' && live.time >= 0.2", 60, 'The first fall')
    seconds = tab.js('live.time')
    assert seconds < CONTACT, f'too late, {seconds} s: the picture would show the first jump'
    photo(tab, card('This run'), 'C2_part1_exercise_panel_run.png')
    print('taken', seconds, 's after the start')
    clean(tab)
