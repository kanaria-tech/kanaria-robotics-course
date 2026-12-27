"""Tests the control panel of the exercise D5_first_year_at_work in a Chrome without a window. This exercise needs no Webots.
tools/test_panels.py tests what all exercises have. Here are the things that only this exercise has.

    python3 D5/D5_test_panel.py             one experiment, pictures in work/panels/, narrow window, keyboard, names, situations
    python3 D5/D5_test_panel.py --all       in addition press every experiment once and print the results

It works with a copy of the exercise in a temporary folder."""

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

NAME = 'D5_first_year_at_work'


class Program:
    """start.py with a copy of the exercise, without opening a browser window"""

    def __enter__(self):
        self.folder = Path(tempfile.mkdtemp(prefix='d5_'))
        self.copy = self.folder / NAME
        shutil.copytree(SOURCE / 'webots_exercises' / NAME, self.copy, ignore=shutil.ignore_patterns('__pycache__', 'panel_results.json'))
        env = dict(os.environ, COURSE_PANEL_BROWSER='off', PYTHONUNBUFFERED='1', PYTHONDONTWRITEBYTECODE='1')
        self.p = subprocess.Popen([sys.executable, 'start.py'], cwd=self.copy, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        self.text = ''
        threading.Thread(target=self._read, daemon=True).start()
        for _ in range(150):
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


def press(tab, i, j, seconds=90, words=''):
    before = tab.js('setup.runs.length')
    T.start_experiment(tab, i, j, words)
    tab.wait(f"setup.runs.length > {before} && setup.runs[setup.runs.length - 1].experiment && setup.runs[setup.runs.length - 1].experiment[0] === {i}"
             f" && setup.runs[setup.runs.length - 1].experiment[1] === {j} && live.state === 'finished'", seconds, f'The result of experiment {i + 1}')
    return tab.js('setup.runs[setup.runs.length - 1].results')


def main():
    T.PICTURES.mkdir(parents=True, exist_ok=True)
    with T.Chrome() as chrome, Program() as run:
        tab = chrome.tab(run.url)
        T.ready(tab)
        tab.wait("document.getElementById('counter')", 20, 'The card At the counter')
        say('panel:', tab.js('setup.title'), '|', tab.js('setup.parameters.length'), 'parameters,', tab.js('setup.experiments.length'), 'experiments')
        tab.wait("live.state === 'finished'", 90)
        assert 'Webots' not in tab.js('document.body.innerText'), 'the page still speaks of Webots'
        tab.js("document.querySelector('input[name=speed][value=fast]').click()")
        say('experiment 4, second button:', press(tab, 3, 1, words='test ü “quotes”, <b>'))
        tab.pictures(NAME)
        T.usable(tab)
        say('narrow window, Tab key, names for screen readers, CSV file: in order')
        clean(tab)

        second = chrome.tab(run.url)
        T.ready(second)
        second.wait("document.getElementById('counter')", 5, 'The card on a page that was opened later')
        say('a second page, opened later, shows the same')
        for bad in ('99', '"0.3"', 'true', '[1]', 'null'):
            tab.js("send({ t: 'run', values: { LIMIT: %s }, experiment: null, prediction: '' })" % bad)
            tab.wait("note.startsWith('Not started. LIMIT must')", 5, f'The answer to {bad}')
            tab.js("note = ''")
        say('wrong values are refused')
        last = tab.js('setup.experiments.length') - 1
        program = run.copy / 'controllers' / 'first_year' / 'my_alarm.py'
        good = program.read_text()
        say('own alarm as delivered:', press(tab, last, 0))
        program.write_text(good[:good.index('    return missed[-1]')] + '    total = 0\n    for cups in missed:\n        total = max(0, total + min(cups, 6) - 4)\n    return total > 4\n')
        say('own alarm, sum of small signs:', press(tab, last, 0))
        program.write_text(good.replace('return missed[-1] >', 'return mised[-1] >'))
        T.start_experiment(tab, last, 0, '')
        tab.wait("live.state === 'error' && document.getElementById('messages').textContent.includes('mised')", 20)
        say('mistake while running ->', tab.js("document.querySelector('.message pre').textContent").replace('\n', ' | '))
        program.write_text(good.replace('return missed[-1] >', 'return missed[-1 >'))
        T.start_experiment(tab, last, 0, '')
        tab.wait("document.getElementById('messages').textContent.includes('Python cannot read the program')", 10)
        say('spelling mistake -> not started,', tab.js("document.querySelector('.message pre').textContent").replace('\n', ' | '))
        program.write_text(good)
        say('corrected:', press(tab, last, 0))
        clean(tab)
        clean(second)
        if '--all' in sys.argv:
            for i, j, label in tab.js('setup.experiments.map((e, i) => e.runs.map((r, j) => [i, j, r.label])).flat()'):
                say(f'{i + 1}.{j + 1}  {label}:', press(tab, i, j))
            clean(tab)
    print('In order.')


if __name__ == '__main__':
    main()
