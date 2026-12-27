"""Two parts of the control panel for the chapter: the experiments with a normal answer in the field, and a run.
The run has a list of parts that is in none of the nine experiments, and the picture is taken in the middle of it: it stands beside
the first guess ("Does the cheapest list work?") and must not answer it, and no later question either.

Run in source/:  .venv/bin/python E8/E8_panel_picture.py      -> ../work/tmp/E8/panel_experiments.png, panel_run.png, used by E8_book_figures.py
"""
import json
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
import test_panels as T                                            # noqa: E402

VALUES = {'MOTOR': '"middle"', 'WHEEL': '120', 'BATTERY': '"lead"', 'COMPUTER': '"linux"', 'GUIDE': '"tape"', 'TASK': '"whole"', 'SPEED': '0.25'}
OUT = HERE.parent.parent / 'work' / 'tmp' / 'E8'
WIDTH = 1240

with T.Chrome() as chrome, T.Run('E8_build_before_you_buy', VALUES, mode='realtime') as run:
    tab = chrome.tab(T.address(run))
    T.ready(tab)
    # experiment 2 is open, an answer is chosen, and nothing is pressed
    tab.js("document.getElementById('experiment_1').open = true")
    tab.js("""(() => { document.querySelector('input[name="answer_1"]').click(); const t = document.getElementById('own_1');
        t.value = %s; t.dispatchEvent(new Event('input')); })()""" % json.dumps('Perhaps the motors are too weak'))
    tab.size(WIDTH, 900)
    tab.size(WIDTH, int(tab.js('document.documentElement.scrollHeight')))
    tab.wait("live.state === 'running' && live.time > 12 && live.time < 20", 60, 'The middle of the first run')
    cards = tab.js("""[...document.querySelectorAll('section, .card')].map(e => { const r = e.getBoundingClientRect(); const h = e.querySelector('h2');
        return [h ? h.textContent.trim() : '', r.x, r.y, r.width, r.height]; })""")
    page = OUT / 'panel_wide.png'
    tab.picture(page)
    T.clean(tab)
im = Image.open(page).convert('RGB')
k = im.width / WIDTH
for title, name in (('Experiments', 'panel_experiments'), ('This run', 'panel_run')):
    x, y, w, h = next(c[1:] for c in cards if c[0] == title)
    im.crop(tuple(int(round(v * k)) for v in (x, y, x + w, y + h))).save(OUT / f'{name}.png')
    print(OUT / f'{name}.png', round(w), 'x', round(h))
