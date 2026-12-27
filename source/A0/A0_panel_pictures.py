"""Clean pictures of the control panel of the exercise A0_pencil_arm, for the slides and the book.

    python3 A0/A0_panel_pictures.py             all pictures
    python3 A0/A0_panel_pictures.py paper       only A0_exercise_panel_paper.png

Uses A0_test_panel.py: a copy of the exercise, and a Chrome without a window."""

import base64
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from A0_test_panel import SOURCE, Program, T, clean, own, press, said  # noqa: E402


def photo(tab, what, name, pad=0):
    """what: JavaScript that gives a list of elements; the picture is the box around all of them"""
    x, y, w, h = tab.js(f"""(() => {{ const r = ({what}).map(e => e.getBoundingClientRect());
        const x0 = Math.min(...r.map(q => q.left)), y0 = Math.min(...r.map(q => q.top)), x1 = Math.max(...r.map(q => q.right)), y1 = Math.max(...r.map(q => q.bottom));
        return [x0 + scrollX, y0 + scrollY, x1 - x0, y1 - y0]; }})()""")
    time.sleep(0.4)
    r = tab.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': True, 'clip': {'x': x - pad, 'y': y - pad, 'width': w + 2 * pad, 'height': h + 2 * pad, 'scale': 1.6}})
    (SOURCE / 'pictures' / name).write_bytes(base64.b64decode(r['data']))
    print(name, round(w), 'x', round(h))


card = lambda heading: f"[[...document.querySelectorAll('h2')].find(h => h.textContent.trim().startsWith('{heading}')).closest('section, article, .card, details') || document.body]"
show = lambda i: f"document.querySelectorAll('details[id^=experiment_]').forEach(d => d.open = d.id === 'experiment_{i}')"

with T.Chrome() as chrome, Program() as run:
    tab = chrome.tab(run.url)
    T.ready(tab)
    tab.size(1240, 4600)
    tab.wait("live.state === 'finished'", 60)
    tab.js("document.querySelector('input[name=speed][value=fast]').click()")
    tab.js(show(0))
    tab.js("document.querySelectorAll('input[name=\"answer_0\"]')[1].click()")
    tab.js('coursePaper.mark([25, 24])')
    time.sleep(0.6)
    if 'paper' not in sys.argv[1:]:
        # FIGURE A0_exercise_panel_predict.png: experiment 1 with a prediction, nothing has run yet
        photo(tab, "[document.getElementById('experiment_0')]", 'A0_exercise_panel_predict.png', 8)
    # The arm stands at own angles that are in no experiment: the students guess where the first run ends, so the picture must not show it.
    print(own(tab, ANGLES=[90, -45]))
    tab.js("picked = []; draw()")
    tab.js('coursePaper.mark([25, 24])')
    time.sleep(0.6)
    # FIGURE A0_exercise_panel_paper.png: the paper with the marked guess for experiment 1, before its run
    photo(tab, "[document.getElementById('paper')]", 'A0_exercise_panel_paper.png', 6)
    if 'paper' in sys.argv[1:]:
        clean(tab)
        sys.exit()
    print(press(tab, 0, 0), said(tab))
    # FIGURE A0_exercise_panel_paper_after.png: the same after the run
    photo(tab, "[document.getElementById('paper')]", 'A0_exercise_panel_paper_after.png', 6)
    for i, j in ((3, 0), (4, 0), (4, 2), (4, 1)):
        print(press(tab, i, j), said(tab))
        if (i, j) == (3, 0):
            # FIGURE A0_exercise_panel_cloud.png: 200 dots of experiment 4
            photo(tab, "[document.getElementById('paper')]", 'A0_exercise_panel_cloud.png', 6)
    # the runs with the small and the very large step stand in grey behind the run with the middle step
    tab.js("[...document.querySelectorAll('table input[type=checkbox]')].slice(1, 3).forEach(c => c.checked || c.click())")
    time.sleep(0.8)
    # FIGURE A0_exercise_panel_loop.png: the curves of experiment 5
    photo(tab, card('This run'), 'A0_exercise_panel_loop.png', 6)
    clean(tab)
