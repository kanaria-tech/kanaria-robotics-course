"""The trees for the six experiments of C6_1 as a student writes them into hotel.py, and a program that runs them.
The same trees are built into the exercise: our_trees.py, setting IDEAS. This program compares the two.

    .venv/bin/python C6/C6_part1_webots_variants.py          all trees without Webots (some seconds), both ways
    .venv/bin/python C6/C6_part1_webots_variants.py real 3   the trees of experiment 3 in the real Webots, hidden"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6', ROOT + '/tools']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import subprocess, tempfile, shutil

B = ROOT + '/webots_exercises/C6_1_room_service'
src = open(B + '/controllers/hotel/hotel.py').read()
BASE = src[src.index('def order(room):') : src.index('if IDEAS:')]
WAY = '''def go(place):
    return Fallback(Do(hotel.drive_to, place, "short"), Do(hotel.drive_to, place, "long"))


def order(room):
    return Sequence(
        go(room),
        Do(hotel.knock_and_wait, room),
        Do(hotel.hand_over, room))


tree = Sequence(order(201), order(202), order(203), go("reception"))

'''
NOTE = WAY.replace(
    '''        Do(hotel.knock_and_wait, room),
        Do(hotel.hand_over, room))''',
    '''        Fallback(
            Sequence(Timeout(PATIENCE, Do(hotel.knock_and_wait, room)), Do(hotel.hand_over, room)),
            Do(hotel.leave_note, room)))''',
)
work = '''work = Sequence(order(201), order(202), order(203), go("reception"))
'''
BAT = NOTE.replace(
    'tree = Sequence(order(201), order(202), order(203), go("reception"))\n',
    work + '''tree = ReactiveSequence(
    Fallback(Check(hotel.battery_ok), Sequence(go("reception"), Do(hotel.charge))),
    work)
''',
)
DONE = BAT.replace(
    '''    return Sequence(
        go(room),''',
    '''    return Fallback(Check(hotel.done, room), Sequence(
        go(room),''',
).replace("Do(hotel.leave_note, room)))", "Do(hotel.leave_note, room))))")
ALL = DONE.replace(
    '''tree = ReactiveSequence(
''',
    '''tree = ReactiveSequence(
    Fallback(Check(hotel.laser_ok), Do(hotel.slow_down)),
''',
)
GUARD = BASE.replace('tree = ', 'work = ', 1).rstrip() + '''
tree = ReactiveSequence(
    Fallback(Check(hotel.laser_ok), Do(hotel.slow_down)),
    work)

'''
ONCE = BASE.replace('tree = Sequence(', 'tree = Sequence(Check(hotel.battery_ok), ', 1)
REACTIVE = BASE.replace('tree = ', 'work = ', 1).rstrip() + '\ntree = ReactiveSequence(Check(hotel.battery_ok), work)\n\n'      # quiz 4: no plan B
V = {
    '0 none': (BASE, 'none'),
    '1 cart base': (BASE, 'cart'),
    '1 cart way': (WAY, 'cart'),
    '2 asleep base': (BASE, 'asleep'),
    '2 asleep note': (NOTE, 'asleep'),
    '3 bat base': (BASE, 'battery'),
    '3 bat once': (ONCE, 'battery'),
    '3 bat reactive': (REACTIVE, 'battery'),
    '3 bat guard': (BAT, 'battery'),
    '3 bat done': (DONE, 'battery'),
    '4 laser base': (BASE, 'laser'),
    '4 laser way only': (WAY, 'laser'),
    '4 laser guard only': (GUARD, 'laser'),
    '4 laser slow': (ALL, 'laser'),
    '5 all base': (BASE, 'all'),
    '5 all full': (ALL, 'all'),
    '5 none full': (ALL, 'none'),
}


PB, NO, BA, DO, LA = '"plan B"', '"note"', '"battery"', '"done"', '"laser"'
IDEAS = {'1 cart way': [PB], '2 asleep note': [PB, NO], '3 bat guard': [PB, NO, BA], '3 bat done': [PB, NO, BA, DO], '4 laser way only': [PB],
         '4 laser guard only': [LA], '4 laser slow': [PB, NO, BA, DO, LA], '5 all full': [PB, NO, BA, DO, LA], '5 none full': [PB, NO, BA, DO, LA]}


def code(k):
    """hotel.py with this tree"""
    t, f = V[k]
    return src.replace(BASE, t).replace('FAULT = "none" ', f'FAULT = "{f}" ')


def code_ideas(k):
    """hotel.py with the same tree from our_trees.py"""
    return src.replace('FAULT = "none" ', f'FAULT = "{V[k][1]}" ').replace('IDEAS = [] ', f'IDEAS = [{", ".join(IDEAS[k])}] ')


FAKE = ROOT + '/C6/C6_fake_webots'  # runs the program of the exercise in plain Python, without pictures


def plain(k, extra=None):
    """run one tree without Webots; extra: other text for the file hotel.py"""
    with tempfile.TemporaryDirectory(prefix='c6_') as d:
        shutil.copytree(B, d + '/v')
        open(d + '/v/controllers/hotel/hotel.py', 'w').write(extra or code(k))
        h = d + '/v/controllers/hotel'
        env = dict(os.environ, PYTHONPATH=FAKE + ':' + h, PYTHONSAFEPATH='1', PYTHONDONTWRITEBYTECODE='1')  # first the stand-ins, then the exercise
        r = subprocess.run([sys.executable, h + '/hotel.py'], env=env, capture_output=True, text=True)
        return r.stdout + r.stderr[-600:]


def webots(k):
    """run one tree in the real Webots, hidden, with tools/run_exercise.py"""
    from run_exercise import Run

    def prepare(folder):
        open(str(folder) + '/controllers/hotel/hotel.py', 'w').write(code(k))

    with Run('C6_1_room_service', prepare=prepare) as r:
        r.wait('Knocked: .*', 400)
        return r.output()


if __name__ == '__main__':
    real = 'real' in sys.argv
    names = [a for a in sys.argv[1:] if a != 'real']
    for k in V:
        if not names or any(k.startswith(a) for a in names):
            print('##', k, flush=True)
            out = webots(k) if real else plain(k)
            print(out.strip(), flush=True)
            if not real and k in IDEAS and plain(k, code_ideas(k)) != out:
                print('OTHER RESULT with IDEAS: ' + plain(k, code_ideas(k)))
