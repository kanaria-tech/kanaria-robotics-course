"""Tests the control panel of the exercise A0_pencil_arm in a Chrome without a window. This exercise needs no Webots.
tools/test_panels.py tests what all exercises have. Here are the things that only this exercise has.

    python3 A0/A0_test_panel.py             one experiment, pictures in work/panels/, narrow window, keyboard, names, the guess, extreme values, my_pencil.py
    python3 A0/A0_test_panel.py --all       in addition press every experiment once and compare the results with the README

It works with a copy of the exercise in a temporary folder. The Python that starts it also runs the exercise."""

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

NAME = 'A0_pencil_arm'


class Program:
    """start.py with a copy of the exercise, without opening a browser window"""

    def __enter__(self):
        self.folder = Path(tempfile.mkdtemp(prefix='a0_'))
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


clean = T.clean
say = lambda *w: print('   ', *w, flush=True)


def newest(tab, before, seconds, what):
    tab.wait(f"setup.runs.length > {before} && live.state === 'finished'", seconds, what)
    return tab.js('setup.runs[setup.runs.length - 1].results')


def press(tab, i, j, seconds=60, words=''):
    """one experiment"""
    before = tab.js('setup.runs.length')
    T.start_experiment(tab, i, j, words)
    found = newest(tab, before, seconds, f'The result of experiment {i + 1}')
    assert tab.js('setup.runs[setup.runs.length - 1].experiment') == [i, j]
    return found


def own(tab, seconds=60, **values):
    """own values; all others as in the program. A choice is sent as its number: WALK=1 means "mine"."""
    before = tab.js('setup.runs.length')
    tab.js("send({ t: 'run', values: %s, experiment: null, prediction: '' })" % json.dumps(values))
    return newest(tab, before, seconds, f'The result of {values}')


def type_guess(tab, x, y):
    for name, value in (('x', x), ('y', y)):
        tab.js(f"(() => {{ const f = document.getElementById('guess_{name}'); f.value = '{value}'; f.dispatchEvent(new Event('input', {{ bubbles: true }})); }})()")


def near(found, **wanted):
    """each value of the result: right to half a unit of the last digit that the README gives"""
    for name, (value, digits) in wanted.items():
        assert abs(found[name] - value) <= 0.5 * 10 ** -digits + 1e-9, (name, found[name], value)


said = lambda tab: tab.js("document.querySelector('#paper .said').textContent")
README = {                                    # experiment, run: the numbers of the README, with the digits that it gives
    (0, 0): dict(x=(16.0, 1), y=(27.0, 1)), (1, 0): dict(x=(29.0, 1), y=(12.0, 1)),
    (2, 0): dict(beside=(5.5, 1)), (2, 1): dict(beside=(2.6, 1)), (2, 2): dict(beside=(6.1, 1)),
    (3, 0): dict(spread=(6.0, 1), beside=(0.57, 2)), (3, 1): dict(spread=(1.5, 1), beside=(0.05, 2)),
    (4, 0): dict(rounds=(100, 0), gap=(1.2, 1)), (4, 1): dict(rounds=(9, 0), gap=(0.93, 2)), (4, 2): dict(rounds=(100, 0), gap=(92, 0)),
    (5, 0): dict(rounds=(100, 0), gap=(40.6, 1)), (5, 1): dict(rounds=(100, 0), gap=(150, 0)), (6, 0): dict(beside=(150, 0))}


def the_guess(tab):
    """A guess that was clicked stays on the table when the axes turn; numbers that were typed count along the new axes."""
    press(tab, 0, 0)
    tab.js('coursePaper.click([15.97, 27.04])')
    press(tab, 1, 0)
    assert 'Your guess (29.0, 12.0) was 0.' in said(tab) and 'mm from the pencil' in said(tab), said(tab)
    tab.js('coursePaper.click([15.97, 27.04])')
    press(tab, 2, 0)                          # back to axes that are not turned; the shoulder is 1 degree too far
    assert 'Your guess (16.0, 27.0) was 5.4 mm from the pencil' in said(tab), said(tab)
    type_guess(tab, 29, 12)
    press(tab, 1, 0)
    assert 'Your guess (29.0, 12.0) was 0.3 mm' in said(tab), said(tab)
    type_guess(tab, 25, 24)
    type_guess(tab, 25, '')
    assert tab.js('coursePaper.guess()') is None and 'guess' not in said(tab), said(tab)
    press(tab, 0, 0)
    assert 'guess' not in said(tab), said(tab)
    say('the guess: right when the axes turn, in both directions, and gone when a field is empty')


def extreme_values(tab):
    """The ends of every control. The arm, the target and the guess must stay on the drawing."""
    drawn = ("(() => { const n = coursePaper.news(), v = coursePaper.view, a = n.angles.map(q => q * Math.PI / 180), e = [n.links[0] * Math.cos(a[0]), n.links[0] * Math.sin(a[0])];"
             "const p = [e[0] + n.links[1] * Math.cos(a[0] + a[1]), e[1] + n.links[1] * Math.sin(a[0] + a[1])];"
             "return [e, p, ...n.trail, ...n.dots, ...[n.target, n.expected].filter(Boolean)].every(q => (q[0] - v.left) * v.k > 0 && (q[0] - v.left) * v.k < 660 && (v.high - q[1]) * v.k > 0 && (v.high - q[1]) * v.k < 500); })()")
    cases = [dict(ANGLES=[-90, 0]), dict(ANGLES=[180, 180]), dict(ANGLES=[-180, -180]), dict(LINKS=[25, 25], ANGLES=[0, 0]), dict(LINKS=[5, 5]), dict(LINKS=[5, 25], ANGLES=[-120, 10]),
             dict(AXES=180), dict(AXES=-180), dict(MISTAKE=[10, -10]), dict(MISTAKE=[-10, 10]), dict(TREMBLE=5.0, TRIES=500, READINGS=100), dict(TREMBLE=5.0, TRIES=500), dict(TRIES=500),
             dict(READINGS=100), dict(SEARCH=True, STEP=0.0), dict(SEARCH=True, STEP=20.0), dict(SEARCH=True, TARGET=[35, 35]), dict(SEARCH=True, TARGET=[-35, -35], LINKS=[25, 25], STEP=15.0),
             dict(SEARCH=True, TARGET=[0, 0]), dict(SEARCH=True, TARGET=[20, 0], ANGLES=[0, 1]), dict(SEARCH=True, MISTAKE=[10, -10], TREMBLE=5.0, READINGS=100, TRIES=500)]
    for values in cases:
        found = own(tab, **values)
        assert tab.js(drawn), f'outside the drawing: {values}'
        say(f'{values}:', {k: round(v, 3) if isinstance(v, float) else v for k, v in found.items()})
    assert 'It does not use MISTAKE and TREMBLE and READINGS and TRIES.' in said(tab) and '0.93 mm' in said(tab), said(tab)
    found = own(tab, SEARCH=True, AXES=90, TARGET=[20, 15])
    near(found, x=(20, 0), y=(15, 0))
    say('the target counts along the turned axes, too:', found)
    found = own(tab, SEARCH=True, STEP=9.6)
    assert f"{found['gap']:.2f} mm" in said(tab), said(tab)
    clean(tab)


def my_function(tab, run):
    program = run.copy / 'controllers' / 'pencil_arm' / 'my_pencil.py'
    good = program.read_text()
    found = press(tab, 6, 0)
    near(found, beside=(150, 0))
    assert found['checks'] == '0 of 6', found
    say('as delivered:', found, '|', said(tab))
    found = own(tab, WALK=1, SEARCH=True, TARGET=[20, 0])
    near(found, gap=(150, 0), said=(0, 0), rounds=(0, 0))
    say('the loop with this function:', found, '|', said(tab))
    old = 'x = l1 * cos(radians(q1))                 #', 'y = l1 * sin(radians(q1))                 #'
    assert all(o in good for o in old)
    right = good.replace(old[0], 'x = l1 * cos(radians(q1)) + l2 * cos(radians(q1 + q2))  #').replace(old[1], 'y = l1 * sin(radians(q1)) + l2 * sin(radians(q1 + q2))  #')
    program.write_text(right)
    found = press(tab, 6, 0)
    near(found, beside=(0, 6))
    assert found['checks'] == '6 of 6', found
    found = own(tab, WALK=1, SEARCH=True)
    near(found, rounds=(9, 0), gap=(0.93, 2), said=(0.93, 2))
    say('with the right two lines:', found)
    for words, wrong, checks in (('q2 in place of q1 + q2', right.replace('radians(q1 + q2)', 'radians(q2)'), '2 of 6'),
                                 ('15 in place of l2', right.replace('l2 * ', '15 * '), '4 of 6')):
        program.write_text(wrong)
        found = press(tab, 6, 0)
        assert found['checks'] == checks, found
        say(f'{words}:', found)
    for wrong, message in (('return x, z', "name 'z' is not defined"), ('return x', 'must give back two numbers'), ('pass', 'but it gives back None')):
        program.write_text(right.replace('return x, y', wrong))
        T.start_experiment(tab, 6, 0, '')
        tab.wait("live.state === 'error' && document.getElementById('messages').textContent.includes(%s)" % json.dumps(message), 20, message)
        say(f'{wrong} ->', tab.js("document.querySelector('.message').innerText").replace('\n', ' | '))
    program.write_text(right.replace('return x, y', 'return x, y)'))
    T.start_experiment(tab, 6, 0, '')
    tab.wait("document.getElementById('messages').textContent.includes('Python cannot read the program')", 10)
    say('spelling mistake -> not started,', tab.js("document.querySelector('.message pre').textContent").replace('\n', ' | '))
    program.write_text(good)                  # for all that follows: as delivered
    near(press(tab, 6, 0), beside=(150, 0))
    clean(tab)


def wrong_constants(tab, run):
    """Values that somebody writes into the program."""
    program = run.copy / 'controllers' / 'pencil_arm' / 'pencil_arm.py'
    good = program.read_text()
    for name, old, new, message in (('READINGS', '1  ', '0  ', 'READINGS must be a whole number between 1 and'), ('TRIES', '1  ', '2.5', 'TRIES must be a whole number between 1 and'),
                                    ('ANGLES', '(0, 90)', '(0,)', 'ANGLES in the program must have 2 numbers'), ('STEP', '3.0', '"3"', 'STEP in the program must be a number')):
        lines = good.split('\n')
        k = next(k for k, line in enumerate(lines) if line.startswith(name + ' = '))
        assert old in lines[k]
        lines[k] = lines[k].replace(old, new, 1)
        program.write_text('\n'.join(lines))
        tab.js("send({ t: 'run', values: {}, experiment: null, prediction: '' })")
        tab.wait("live.state === 'error' && document.getElementById('messages').textContent.includes(%s)" % json.dumps(message), 20, message)
        say(f'{lines[k][:20].strip()} ->', tab.js("document.querySelector('.message').innerText").replace('\n', ' | ')[:230])
    program.write_text(good)
    say('corrected:', own(tab))


def main():
    T.PICTURES.mkdir(parents=True, exist_ok=True)
    with T.Chrome() as chrome, Program() as run:
        tab = chrome.tab(run.url)
        T.ready(tab)
        tab.wait("document.getElementById('paper')", 10, 'The card The paper')
        say('Python', sys.version.split()[0], '| panel:', tab.js('setup.title'), '|', tab.js('setup.parameters.length'), 'parameters,', tab.js('setup.experiments.length'), 'experiments')
        tab.wait("live.state === 'finished'", 60)
        assert 'Webots' not in tab.js('document.body.innerText'), 'the page still speaks of Webots'
        tab.js("document.querySelector('input[name=speed][value=fast]').click()")
        tab.js('coursePaper.mark([25, 24])')
        say('experiment 1:', press(tab, 0, 0, words='test ü “quotes”, <b>'), '|', said(tab))
        assert '9.5 cm from the pencil' in said(tab), said(tab)
        assert tab.js("document.getElementById('clock').textContent") == '', 'only the loop has rounds'
        tab.pictures(NAME)
        say('experiment 5, middle:', press(tab, 4, 1, words='test ü “quotes”, <b>'), '|', said(tab))
        assert tab.js("document.getElementById('clock').textContent") == 'round 9', tab.js("document.getElementById('clock').textContent")
        tab.picture(T.PICTURES / (NAME + '_loop.png'))
        T.usable(tab)
        say('narrow window, Tab key, names for screen readers, CSV file: in order')
        clean(tab)
        second = chrome.tab(run.url)
        T.ready(second)
        second.wait("document.getElementById('paper')", 5, 'The card on a page that was opened later')
        assert said(second) == said(tab)
        say('a second page, opened later, shows the same')
        for bad in ('900', '"0.3"', 'true', '[1]', 'null'):
            tab.js("send({ t: 'run', values: { STEP: %s }, experiment: null, prediction: '' })" % bad)
            tab.wait("note.startsWith('Not started. STEP must')", 5, f'The answer to {bad}')
            tab.js("note = ''")
        say('wrong values are refused')
        the_guess(tab)
        extreme_values(tab)
        my_function(tab, run)
        wrong_constants(tab, run)
        clean(second)
        if '--all' in sys.argv:
            for i, j, label in tab.js('setup.experiments.map((e, i) => e.runs.map((r, j) => [i, j, r.label])).flat()'):
                found = press(tab, i, j)
                near(found, **README[i, j])
                say(f'{i + 1}.{j + 1}  {label}:', found, '|', said(tab))
            say('all results are those of the README')
        say(run.text[-700:])
    print('In order.')


if __name__ == '__main__':
    main()
