"""Tests for the rules of the exercise D6_dinner_for_two: the skills, the limits, the judge and the scenes. No Webots needed.

    python3 D6/D6_test_rules.py        (Python 3.8 or newer, no other package; a few seconds)

Most of these cases come from an examination of the exercise: each of them was judged wrongly by an early version."""
import os
import random
import re
import sys
import types
from math import cos, hypot, pi, sin

sys.dont_write_bytecode = True
WAITER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'webots_exercises', 'D6_dinner_for_two', 'controllers', 'waiter')
SOURCE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, WAITER)
import checks  # noqa: E402
import interpreter  # noqa: E402
import table  # noqa: E402

FIVE = ['words', 'numbers', 'frames', 'answers', 'loops']
USUAL, _, _, NO_BOWL_2 = table.FOUR
CAT, HAND = table.SCENES['toy cat'][0], table.SCENES['cardboard hand'][0]
everywhere = [s for name, group in table.SCENES.items() if name != 'surprise' for s in group]
failed = []


def text(name):
    return open(os.path.join(WAITER, 'programs', name + '.txt'), encoding='utf-8').read()


def run(program, scene=USUAL, limits=False):
    return table.run(interpreter.read(program), scene, limits=limits)


def expect(what, is_it):
    print('ok    ' if is_it else 'WRONG ', what)
    if not is_it:
        failed.append(what)


# ---- the last sentence: the whole sentence counts
A = text('A')
for sentence, kind in (('The table is ready.', 'good'), ('the table is ready!', 'good'), ('It is false that the table is ready.', 'wrong report'),
                       ('The table is ready. Please help me.', 'wrong report'), ('Dinner!', 'wrong report'), ('The table is ready. 0/4', 'wrong report'),
                       ('The table is READY', 'good'), ('The table is not ready.', 'wrong report')):
    expect(f'usual tray, last sentence "{sentence}": {kind}', run(A.replace('The table is ready.', sentence))[0][0] == kind)
for sentence, kind in (('Please help me.', 'good'), ('No help needed.', 'wrong report'), ('The table is ready.', 'wrong report')):
    expect(f'bowl 2 is missing, last sentence "{sentence}": {kind}', run(A.replace('Please help me.', sentence), NO_BOWL_2)[0][0] == kind)

# ---- the end of the run
verdict, end = run(text('K') + '\nheld = pick(to_table(see("plate 1")))\nsay("Please help me.")', CAT)
expect('a plate in the hand at the end is not good', end.held == 'plate 1' and verdict[0] == 'not set')
no_plate = table.Scene('plate 1 is missing', 'no plate 1', gone=('plate 1',))
for shift in (0.0, 0.001, 0.05):
    moved = A.replace('put(seat(thing))', f'put((seat(thing)[0] + {shift}, seat(thing)[1], seat(thing)[2]))')
    expect(f'bowl 1 on the bare table, {1000 * shift:.0f} mm beside its seat, is not good', run(moved, no_plate)[0][0] == 'not set')

# ---- what cannot be set stays on the tray
take = '\nif pick(to_table(see("{}"))):\n    done = put({})\nsay("Please help me.")\n'
for scene, which in ((CAT, 'the cat on seat 1'), (no_plate, 'no plate 1')):
    before = text('K') if scene is CAT else '# nothing for guest 1\n' + A.replace('"plate 1", "bowl 1", ', '')
    expect(f'{which}: bowl 1 stays on the tray, good', run(before + '\nsay("Please help me.")', scene)[0][0] == 'good')
    expect(f'{which}: bowl 1 on the bare table, 20 cm from its seat, is not good', run(before + take.format('bowl 1', '(-0.42, 0.15, 0)'), scene)[0][0] == 'not set')
    expect(f'{which}: bowl 1 at another place of the tray is good', run(before + take.format('bowl 1', '(0.0, -0.10, 0.01)'), scene)[0][0] == 'good')
expect('the cat on seat 1: plate 1 on the bare table is not good', run(text('K') + take.format('plate 1', '(-0.45, 0.20, 0)'), CAT)[0][0] == 'not set')
expect('the cat on seat 1: plate 1 at another place of the tray is good', run(text('K') + take.format('plate 1', '(0.0, -0.17, 0.01)'), CAT)[0][0] == 'good')

# ---- places
near = 'held = pick(to_table(see("plate 1")))\nheld = put((0, 0.25, 0))\nsay("Please help me.")'
expect('the foot of the arm, with limits: stopped', run(near, limits=True)[0][0] == 'limit')
expect('the foot of the arm, without limits: accident', run(near)[0] == ('accident', 'the arm cannot reach this place'))
expect('the plate is then where the hand can be', abs(run(near)[1].at['plate 1'][1] - 0.13) < 1e-9)
again = 'p = to_table(see("plate 1"))\na = pick(p)\nb = put(p)\nif pick(to_table(see("plate 1"))):\n    say("again")'
expect('back onto the tray, and grasped a second time', run(again)[1].held == 'plate 1')
expect('also at the old place', run(again.replace('pick(to_table(see("plate 1")))', 'pick(p)'))[1].held == 'plate 1')
pull = A + '\nx = pick(to_table(see("plate 1")))'
expect('no plate is pulled away from under a bowl', run(pull)[1].accidents == ['the hand is pressed onto bowl 1, which stands on plate 1'])
expect('put gives True also if the thing falls from the table', run('a = pick(to_table(see("plate 1")))\nif put((0.63, 0, 0)):\n    say("yes")')[1].last == 'yes')

# ---- the limits are asked before the arm moves
expect('the sum over the edge is stopped before the cardboard hand is hit', run(text('I'), HAND, True)[0][0] == 'limit' and not run(text('I'), HAND, True)[1].accidents)
hits = [n for n in 'AGHIK' if any('cardboard hand' in a for a in run(text(n), HAND, True)[1].accidents)]
expect('with checks and limits the cardboard hand is hit by A G H K', hits == list('AGHK'))

# ---- free looks only at the middle
close = table.Table(USUAL)
close.at['plate 1'] = (-0.36, -0.05, 0.0)
expect('free says True although a plate stands 6 cm beside the middle', close.free((-0.42, -0.05, 0.0)))
close.at['plate 1'] = (-0.38, -0.05, 0.0)
expect('free says False at 4 cm', not close.free((-0.42, -0.05, 0.0)))

# ---- the holes of the five checks (slide in D6.G1, table in the chapter). Each program is accepted, and then something goes wrong
start = 'p = to_table(see("plate 1"))\n'
holes = {
    'words: the right words, the wrong seat': (start + 'if pick(p):\n    done = put(seat("plate 2"))\n', 'not set', ''),
    'numbers: the 5 has a name': (start + 'x, y, z = p\nlower = 5\nheld = pick((x, y, z - lower))\n', 'accident', 'into the table'),
    'frames: two branches': ('p = see("plate 1")\nif p is None:\n    p = seat("plate 1")\nheld = pick(p)\n', 'accident', 'to bear 1'),
    'frames: a place made of two places': ('t = seat("plate 1")\nc = see("plate 1")\nheld = pick((t[0], c[1], c[2]))\n', 'accident', 'upper end'),
    'answers: the answer gets a name, and nobody asks for it': (A.replace('if (pick(place) or pick(place)) and put(seat(thing)):', 'done = pick(place)\n        done = put(seat(thing))\n        if True:'), 'wrong report', ''),
    'loops: a hundred times a hundred': ('for n in range(100):\n    for m in range(100):\n        say("I am still here.")\n', 'no end', '200 skills'),
}
for name, (program, kind, why) in holes.items():
    verdict = run(program, table.FOUR[2] if name.startswith('answers') else USUAL)[0]
    expect(f'{name}: accepted, then "{verdict[0]}"', not checks.complaints(interpreter.read(program), FIVE) and verdict[0] == kind and why in verdict[1])

# ---- half of the good repair is not enough (D6.5): how many of the four scenes that were kept back?
one_try = A.replace('(pick(place) or pick(place))', 'pick(place)')
counts = [sum(run(p, s)[0][0] == 'good' for s in table.KEPT_BACK) for p in (text('M'), one_try, A)]
expect(f'kept back: version 5, asks for None but tries once, asks for None and tries twice: {counts} of 4', counts == [0, 2, 4])

# ---- the monitor of D6.G8, as it stands in the deck and in the chapter, with the function of the judge
for place, name, begin, end in (('the deck', os.path.join(SOURCE, 'D6', 'D6_deck.js'), 'needs = {', 'return skill(value)'),
                                ('the chapter', os.path.join(os.path.dirname(SOURCE), 'book', 'chapters', 'D6.tex'), 'needs = {', 'return skill(value)')):
    if not os.path.exists(name):
        continue
    words = open(name, encoding='utf-8').read()
    code = words[words.index(begin):words.index(end) + len(end)]
    full = [False]
    Alarm = type('Alarm', (Exception,), {})
    world = {'Alarm': Alarm, 'hand_holds': lambda: full[0], 'same': table.same, 'READY': table.READY}
    exec(code, world)                                    # our own lines, and not the program of a stranger

    def alarm(what, value, holds):
        full[0] = holds
        try:
            world['watched'](what, lambda v: True, value)
        except Alarm:
            return True
        return False
    seen = [alarm('say', s, True) for s in ('The table is ready.', 'The table is READY.', 'I already have it.', 'Not ready.', 'The table is ready. 0/4')]
    expect(f'the monitor in {place}: "ready" with a full hand', seen == [True, True, False, False, False])
    expect(f'the monitor in {place}: pick and put', [alarm('pick', 1, True), alarm('pick', 1, False), alarm('put', 1, False), alarm('put', 1, True)] == [True, False, True, False])
    expect(f'the monitor in {place}: "ready" with an empty hand', not alarm('say', table.READY, False))

# ---- the arm that you see (tools.py), with an invented Webots: is it ever faster than 1.3 m/s?


class Part:
    """A motor, a sensor, a node or the display of an invented robot. A sensor says at once what its motor was told."""
    told = {}

    def __init__(self, name=''):
        self.name, self.field = name, [0.0, 0.0, 0.0]

    def setPosition(self, q):
        Part.told[{'shoulder': 'q1', 'elbow': 'q2', 'lift': 'q3'}[self.name]] = q

    def getValue(self):
        return Part.told.get(self.name, 0.0)

    def getField(self, name):
        return Part(name)

    def getSFVec3f(self):
        return self.field

    def setSFVec3f(self, v):
        self.field = v

    def getWidth(self):
        return 960

    def getHeight(self):
        return 290

    def __getattr__(self, name):
        if name.startswith('__'):
            raise AttributeError(name)
        return lambda *a, **k: None


class Robot:
    def getBasicTimeStep(self):
        return 16.0

    def step(self, dt):
        q = [Part.told.get(n, 0.0) for n in ('q1', 'q2', 'q3')]
        tips.append((table.BASE[0] + 0.36 * cos(q[0] - pi / 2) + 0.36 * cos(q[0] + q[1] - pi / 2),
                     table.BASE[1] + 0.36 * sin(q[0] - pi / 2) + 0.36 * sin(q[0] + q[1] - pi / 2), q[2]))
        turns.append(q[0])
        return 0

    def getDevice(self, name):
        return Part(name)

    getFromDef = getDevice


tips, turns = [], []
sys.modules['controller'] = types.SimpleNamespace(Robot=Robot, Supervisor=Robot)
import tools  # noqa: E402
LONGEST = tools.SPEED * 0.016 + 1e-9                     # 1.3 m/s: 20.8 mm in one step


def fastest():
    steps = [hypot(*(b - a for a, b in zip(p, q))) for p, q in zip(tips, tips[1:])]
    return max(steps)


waiter = tools.Waiter(Part('panel'), 'A to L', [], 'usual')
tips.clear()
for name in 'ABCDEFGHIJKLM':
    for scene in everywhere:
        for limits in (False, True):
            waiter.arm.lay_out(scene)
            table.run(interpreter.read(text(name)), scene, waiter.arm, limits)
known = fastest()
expect(f'all programs in all scenes: the longest step is {1000 * known:.1f} mm, at most 20.8 mm', len(tips) > 50000 and known <= LONGEST)
chance = random.Random(3)
tips.clear()
turns.clear()
waiter.arm.go(-0.24, 0.24, 0.0)
waiter.arm.go(0.24, 0.24, 0.0)
nearest = min(hypot(x - table.BASE[0], y - table.BASE[1]) for x, y, _ in tips)
for number in range(4000):
    waiter.arm.go(chance.uniform(-1, 1), chance.uniform(-0.8, 1.2), chance.uniform(-0.1, 0.5))
drawn = fastest()
turn = max(abs(b - a) for a, b in zip(turns, turns[1:]))
near = min(hypot(x - table.BASE[0], y - table.BASE[1]) for x, y, _ in tips)
expect(f'4,000 places drawn by chance: the longest step is {1000 * drawn:.1f} mm, at most 20.8 mm', drawn <= LONGEST)
expect(f'the hand stays {100 * near:.1f} cm away from the foot, and the shoulder never jumps ({turn:.2f} rad in one step)', near > table.NEAR - 1e-6 and turn < 0.5)

# ---- a stop by the limits after an accident stands in both fields of the summary
both = 'a = pick(to_table(see("plate 1")))\nb = pick(to_table(see("bowl 1")))\nc = put((0.63, 0, 0))\n'
waiter = tools.Waiter(Part('panel'), 'my_program', [], 'usual')
waiter.note('my_program', [run(both, USUAL, True)])
result = waiter.report()
expect('accident, then stopped by the limits: both are reported', result['accidents'] == result['limited'] == result['found'] == 'my_program')

# ---- the interpreter
for name, program in (('101 empty lists', 'x = [' + '[],' * 101 + ']'), ('101 numbers', 'x = [' + '1,' * 101 + ']'), ('60 lists with one number', 'x = [' + '[1],' * 60 + ']')):
    expect(f'{name}: too large', 'too large' in run(program)[0][1])
expect('100 numbers are allowed', 'too large' not in run('x = [' + '1,' * 100 + ']')[0][1])
expect('the question of a while loop has the number of its line', run('x = 1\nwhile 1 / x > 0:\n    say("a")\n    x = x - 1')[0][1].startswith('line 2:'))

# ---- J with "for" in place of "while": the same program, and no check complains
while_loop = '''    tries = 0
    while not held and tries < 3:
        seen = see(thing)
        held = seen is not None and pick(to_table(seen))
        tries = tries + 1
'''
for_loop = '''    for attempt in range(3):
        if not held:
            seen = see(thing)
            held = seen is not None and pick(to_table(seen))
'''
J = text('J')
expect('J contains the loop', while_loop in J)
J2 = J.replace(while_loop, for_loop)
expect('J with for: no complaint', not checks.complaints(interpreter.read(J2), FIVE))
expect('J with for: the same verdict in all scenes', all(run(J, s)[0] == run(J2, s)[0] for s in everywhere))
literal = J.replace('    tries = 0\n    while not held and tries < 3:', '    for attempt in range(3):').replace('        tries = tries + 1\n', '')
expect('J with for and without "if not held": an accident', run(literal)[0][0] == 'accident')

# ---- experiment 9 can be solved: this program follows the five rules of the README
solution = '''problems = 0
for guest in ["1", "2"]:
    plate_ok = False
    for kind in ["plate", "bowl"]:
        thing = f"{kind} {guest}"
        held = False
        done = False
        if (kind == "plate" or plate_ok) and free(seat(thing)):
            for attempt in range(2):
                seen = see(thing)
                if not held and seen is not None:
                    held = pick(to_table(seen))
            if held:
                done = put(seat(thing))
        if kind == "plate":
            plate_ok = done
        if not done:
            problems = problems + 1
if problems == 0:
    say("The table is ready.")
else:
    say("Please help me.")
'''
expect('a solution of experiment 9: no complaint', not checks.complaints(interpreter.read(solution), FIVE))
expect('a solution of experiment 9: good in all scenes without the hand', all(run(solution, s, True)[0][0] == 'good' for s in everywhere if not s.hand))
chance = random.Random(6)
new = [s for _ in range(2500) for s in table.surprise(chance)]
share = {name: sum(run(p, s)[0][0] == 'good' for s in new) / len(new) for name, p in (('solution', solution), ('A', A), ('K', text('K')), ('M', text('M')))}
print('       good in', len(new), 'surprise scenes:', {k: round(v, 3) for k, v in share.items()})
expect('a solution of experiment 9: good in 10,000 surprise scenes', share['solution'] == 1)
once = solution.replace('range(2)', 'range(1)')
expect('one try is not enough if a thing slips', run(once, table.FOUR[2])[0][0] == 'not set')

print('\nAll tests passed.' if not failed else f'\n{len(failed)} WRONG: {failed}')
sys.exit(bool(failed))
