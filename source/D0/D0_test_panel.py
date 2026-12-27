"""Tests the control panel of the exercise D0_sixteen_pixels in a Chrome without a window. This exercise needs no Webots.
tools/test_panels.py tests what all exercises have. Here are the things that only this exercise has.

    python3 D0/D0_test_panel.py             one experiment, pictures in work/panels/, narrow window, keyboard, names, situations
    python3 D0/D0_test_panel.py --all       in addition press every experiment once and print the results

It works with a copy of the exercise in a temporary folder."""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SOURCE / 'tools'))
import test_panels as T  # noqa: E402

NAME = 'D0_sixteen_pixels'


class Program:
    """start.py with a copy of the exercise, without opening a browser window"""

    def __enter__(self):
        self.folder = Path(tempfile.mkdtemp(prefix='d0_'))
        self.copy = self.folder / NAME
        shutil.copytree(SOURCE / 'webots_exercises' / NAME, self.copy, ignore=shutil.ignore_patterns('__pycache__', 'panel_results.json'))
        env = dict(os.environ, COURSE_PANEL_BROWSER='off', PYTHONUNBUFFERED='1', PYTHONDONTWRITEBYTECODE='1')
        self.p = subprocess.Popen([sys.executable, 'start.py'], cwd=self.copy, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        self.text = ''
        threading.Thread(target=self._read, daemon=True).start()
        for _ in range(100):
            m = re.search(r'Control panel: (\S+)', self.text)
            if m:
                self.url = m[1]
                return self
            time.sleep(0.1)
        raise AssertionError('no address: ' + self.text)

    def _read(self):
        for line in self.p.stdout:
            self.text += line

    def __exit__(self, *_):
        self.p.terminate()
        self.p.wait(5)
        shutil.rmtree(self.folder, ignore_errors=True)


def clean(tab):
    # While Chrome takes a picture the window is 1 point wide for a moment, and the chart of the shared page then asks for a
    # rectangle of the width -2. This does not happen on a screen.
    tab.errors[:] = [e for e in tab.errors if 'attribute width: A negative value' not in e]
    T.clean(tab)


say = lambda *w: print('   ', *w, flush=True)


def press(tab, i, j, seconds=60, words=''):
    before = tab.js('setup.runs.length')
    T.start_experiment(tab, i, j, words)
    tab.wait(f"setup.runs.length > {before} && setup.runs[setup.runs.length - 1].experiment && setup.runs[setup.runs.length - 1].experiment[0] === {i}"
             f" && setup.runs[setup.runs.length - 1].experiment[1] === {j} && live.state === 'finished'", seconds, f'The result of experiment {i + 1}')
    return tab.js('setup.runs[setup.runs.length - 1].results')


def same_as_python(tab, exercise):
    """The page calculates the picture and the answer itself: compare with kitchen.py"""
    sys.path.insert(0, str(SOURCE / 'D0'))
    from D0_exercise_runs import load
    k = sys.modules['kitchen'] = load('kitchen')
    for place, colour, box, shadow in ((200, 'red', False, False), (87, 'blue', True, False), (143, 'white', True, True), (251, 'black', False, True)):
        tab.js(f"courseInside.set({{ place: {place}, colour: '{colour}', box: {str(box).lower()}, boxAt: {20 if place > 120 else 300}, shadow: {str(shadow).lower()} }})")
        mine = k.picture_of(place, k.COLOURS[colour], box=(20 if place > 120 else 300, k.COLOURS['red']) if box else None, shadow=(130, 250) if shadow else None)
        page = tab.js('courseInside.picture()')
        assert max(abs(a - b) for a, b in zip(mine, page)) < 1e-9, (place, colour)
    say('the picture in the page and the picture of kitchen.py are equal')


def same_network(tab):
    """After experiment 1 the card must calculate with the last weights of the training, and say "fits" exactly up to 10 mm"""
    from D0_exercise_runs import run as train
    k = sys.modules['kitchen']
    _, _, last, bias = train({})['net']
    for place, colour in ((200, 'red'), (87, 'red'), (220, 'blue')):
        tab.js(f"courseInside.set({{ place: {place}, colour: '{colour}', box: false, shadow: false }})")
        mine = 160 + 100 * (sum(w * x for w, x in zip(last, k.picture_of(place, k.COLOURS[colour]))) + bias)
        page = tab.js('courseInside.answer()')
        assert abs(mine - page) < 1e-9, (place, colour, mine, page)
    words = tab.js("""(() => {
        const at = p => { courseInside.set({ place: p, colour: 'blue' }); return Math.abs(courseInside.answer() - p); };
        let a = 160, b = 260;                                          // near the middle a blue cup fits, at 260 mm it does not
        while (b - a > 1e-6) { const m = (a + b) / 2; if (at(m) <= 10) a = m; else b = m; }
        return [a - .002, b + .002].map(p => { at(p); return document.querySelector('#inside .said').textContent; }); })()""")
    assert 'fits between' in words[0] and 'finger comes down' in words[1] and '10.0 mm' not in words[1], words
    say('the card calculates with the last weights;', ' | '.join(words))


def failed_training(tab):
    say('a learning rate that is too large:', press(tab, 2, 2))
    words, note = tab.js("document.querySelector('#inside .said').textContent"), tab.js("document.getElementById('inside').innerText")
    assert 'training has failed' in words and 'fits' not in words and 'NaN' not in note and 'Infinity' not in note, words
    say('the card says:', words)


def main():
    T.PICTURES.mkdir(parents=True, exist_ok=True)
    with T.Chrome() as chrome, Program() as run:
        tab = chrome.tab(run.url)
        T.ready(tab)
        tab.wait("document.getElementById('inside')", 10, 'The card Inside the network')
        say('panel:', tab.js('setup.title'), '|', tab.js('setup.parameters.length'), 'parameters,', tab.js('setup.experiments.length'), 'experiments')
        tab.wait("live.state === 'finished'", 60)
        assert 'Webots' not in tab.js('document.body.innerText'), 'the page still speaks of Webots'
        tab.js("document.querySelector('input[name=speed][value=fast]').click()")
        say('experiment 2, second button:', press(tab, 1, 1, words='test ü “quotes”, <b>'))
        same_as_python(tab, run.copy)
        tab.js("courseInside.set({ place: 200, colour: 'red', box: false, shadow: false })")
        tab.pictures(NAME)
        T.usable(tab)
        say('narrow window, Tab key, names for screen readers, CSV file: in order')
        clean(tab)

        second = chrome.tab(run.url)
        T.ready(second)
        second.wait("document.getElementById('inside')", 5, 'The card on a page that was opened later')
        say('a second page, opened later, shows the same')
        for bad in ('9', '"0.3"', 'true', '[1]', 'null'):
            tab.js("send({ t: 'run', values: { RATE: %s }, experiment: null, prediction: '' })" % bad)
            tab.wait("note.startsWith('Not started. RATE must')", 5, f'The answer to {bad}')
            tab.js("note = ''")
        say('wrong values are refused')
        program = run.copy / 'controllers' / 'sixteen_pixels' / 'my_step.py'
        good = program.read_text()
        program.write_text(good.replace('return weight  ', 'return weight - rate * slope  '))
        first = press(tab, 0, 0)
        same_network(tab)
        failed_training(tab)
        own = press(tab, 7, 0)
        assert first == own, (first, own)
        say('with the right line in my_step.py experiment 8 gives exactly the result of experiment 1')
        program.write_text(good.replace('return weight  ', 'return weight + rate * slope  '))
        say('with the wrong sign:', press(tab, 7, 0))
        program.write_text(good.replace('return weight  ', 'return weight - rate * slop  '))
        T.start_experiment(tab, 7, 0, '')
        tab.wait("live.state === 'error' && document.getElementById('messages').textContent.includes('slop')", 20)
        say('mistake while running ->', tab.js("document.querySelector('.message pre').textContent").replace('\n', ' | '))
        program.write_text(good.replace('return weight  ', 'return weight - - ) '))
        T.start_experiment(tab, 7, 0, '')
        tab.wait("document.getElementById('messages').textContent.includes('Python cannot read the program')", 10)
        say('spelling mistake -> not started,', tab.js("document.querySelector('.message pre').textContent").replace('\n', ' | '))
        program.write_text(good)
        say('corrected:', press(tab, 7, 0))
        clean(tab)
        clean(second)
        if '--all' in sys.argv:
            for i, j, label in tab.js('setup.experiments.map((e, i) => e.runs.map((r, j) => [i, j, r.label])).flat()'):
                say(f'{i + 1}.{j + 1}  {label}:', press(tab, i, j))
    print('In order.')


if __name__ == '__main__':
    main()
