"""Clean pictures of the control panels of the two exercises of C1, for the slides and the book.

    .venv/bin/python C1/C1_panel_pictures.py 1      -> pictures/C1_part1_exercise_panel.png       experiment 2, before the run
                                                       pictures/C1_part1_exercise_panel_run.png   the map and the curve after experiment 2
    .venv/bin/python C1/C1_panel_pictures.py 2      -> pictures/C1_part2_exercise_panel.png, C1_part2_exercise_panel_run.png   experiment 4, before the run;
                                                       the map and the curve of a run with own values

A hidden Webots with a copy of the exercise and a Chrome without a window (tools/run_exercise.py, tools/test_panels.py)."""
import base64
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SOURCE / 'tools'))
from run_exercise import Run  # noqa: E402
from test_panels import Chrome, address, clean, ready  # noqa: E402


def photo(tab, element, name, until=None):
    """element: what is photographed. until: the picture ends above this element."""
    x, y, w, h = tab.js(f"(() => {{ const r = ({element}).getBoundingClientRect(); return [r.x + scrollX, r.y + scrollY, r.width, r.height]; }})()")
    if until:
        h = tab.js(f"({until}).getBoundingClientRect().y + scrollY") - y
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True,
                                            'clip': {'x': x, 'y': y, 'width': w, 'height': h, 'scale': 3}})
    (SOURCE / 'pictures' / name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h))


def card(heading):
    return f"[...document.querySelectorAll('h2')].find(h => h.textContent.trim() === '{heading}').closest('section, .card')"


# own: values that are in no experiment. Then the picture of the run stands before the results in the book and gives none of them away
for part, exercise, i, j, answer, own in (('1', 'C1_1_mail_robot', 1, 0, 1, ''), ('2', 'C1_2_bad_radio', 3, 0, 0, 'LOSS.set(0.3) CAMERA.set(15) START.set(1)')):
    if part not in sys.argv[1:]:
        continue
    with Chrome() as chrome, Run(exercise) as run:
        tab = chrome.tab(address(run))
        ready(tab)
        tab.size(470, 6000)          # so high that there is no scroll bar
        tab.wait("setup.runs.length === 1 && live.state === 'finished'", 150, 'The first run, with the values in the program')
        tab.js(f"document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_{i}')")
        tab.js(f"document.querySelectorAll('input[name=\"answer_{i}\"]')[{answer}].click()")
        photo(tab, card('Experiments'), f'C1_part{part}_exercise_panel.png', until=f"document.getElementById('experiment_{i + 2}')")
        if own:
            tab.js(''.join(f'controls.{o};' for o in own.split()) + "document.getElementById('run').click()")
            tab.wait("setup.runs.length === 2 && live.state === 'finished'", 150, 'The run with own values')
            tab.js('picked = []; draw()')       # without the grey curve of the first run
        else:
            tab.js(f"document.getElementById('go_{i}_{j}').click()")
            tab.wait(f"setup.runs.length === 2 && setup.runs[1].experiment[0] === {i} && live.state === 'finished'", 150, f'The result of experiment {i + 1}')
        time.sleep(1)
        photo(tab, card('This run'), f'C1_part{part}_exercise_panel_run.png')
        clean(tab)
