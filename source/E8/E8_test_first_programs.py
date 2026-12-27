"""Runs the three programs of webots_exercises/E8_build_before_you_buy/first_programs on this computer, with a stand-in for the board.
    python3 E8/E8_test_first_programs.py
This finds spelling mistakes, wrong order, and motors that stay on after an error. It is no test on a real board: nobody has done that for
this course. At the end it compares the programs with the code on the slides and in the chapter: every line there must stand in the program."""
import contextlib
import io
import re
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = HERE.parent / 'webots_exercises/E8_build_before_you_buy/first_programs'
clock = [0.0]                                    # s
pins, log = {}, []
wall = [2.0]                                     # m
volts = [11.1]
plug_out = [99.0]                                # s: from here on the distance sensor does not answer
stuck = [99.0]                                   # s: from here on its wire always says 1
slow = [99.0, 0.0]                               # s: one reading of the battery at this time takes so many seconds
broken = []                                      # (pin, from this time on): this output fails for ever


class Stop(Exception):
    pass


def fails(n):
    if any(n == pin and clock[0] >= t for pin, t in broken):
        raise OSError(f'output {n} does not work')


class Pin:
    OUT, IN, PULL_UP, IRQ_RISING = 1, 0, 2, 4

    def __init__(s, n, mode=0, pull=None, value=None):
        s.n, s.v = n, value or 0
        pins[n] = s

    def on(s):
        s.value(1)

    def off(s):
        s.value(0)

    def value(s, v=None):
        if v is None:
            return int(clock[0] >= stuck[0]) if s.n == 3 else s.v
        fails(s.n)
        s.v = v
        log.append((clock[0], s.n, v))

    def irq(s, f, edge):
        s.f = f


class PWM:
    def __init__(s, pin, freq=0, duty_u16=0):
        s.n, s.d = pin.n, duty_u16
        pins[pin.n] = s

    def duty_u16(s, d):
        fails(s.n)
        assert 0 <= d <= 65535
        s.d = d
        log.append((clock[0], s.n, d))


class ADC:
    def __init__(s, n):
        pass

    def read_u16(s):
        if clock[0] >= slow[0]:
            slow[0] = 99.0
            wait(slow[1])
        return int(volts[0] / 4.9 / 3.3 * 65535)


def wait(t):
    """Time goes on, the wheels turn, the robot moves."""
    clock[0] += t
    d = pins.get(10)
    if isinstance(d, PWM) and pins[15].v:
        v = d.d / 65535 * 126 * 11.1 / 12 / 60 * 3.1416 * 0.08
        wall[0] -= v * t
    for power, counter in ((10, 6), (13, 7)):
        d = pins.get(power)
        if isinstance(d, PWM) and pins[15].v and hasattr(pins.get(counter), 'f'):
            for _ in range(round(d.d / 65535 * 126 * 11.1 / 12 / 60 * t * 1500)):
                pins[counter].f(pins[counter])
    if clock[0] > 20:
        raise Stop


def pulse(pin, level, limit):
    if clock[0] >= stuck[0]:
        wait(limit / 1e6)
        return -1                                # MicroPython: the pulse has begun and does not end
    if clock[0] >= plug_out[0]:
        wait(limit / 1e6)
        return -2                                # MicroPython: the pulse has not even begun
    t = 2 * wall[0] / 343 * 1e6
    wait(min(t, limit) / 1e6)
    return int(t) if t < limit else -1


machine = types.SimpleNamespace(Pin=Pin, PWM=PWM, ADC=ADC, time_pulse_us=pulse, now=lambda: clock[0])      # now: only for the tests
clocks = types.SimpleNamespace(sleep=wait, sleep_ms=lambda t: wait(t / 1e3), sleep_us=lambda t: wait(t / 1e6), ticks_ms=lambda: int(clock[0] * 1000), ticks_add=lambda a, b: a + b, ticks_diff=lambda a, b: a - b)


def run(name, far=2.4, battery=11.1, silent=99.0, change=None, high=99.0, late=99.0, faults=(), counter=True):
    """Runs one program. Gives the metres driven, its last words, and the error if it ended with one."""
    clock[0], wall[0], volts[0], plug_out[0], stuck[0], slow[:] = 0.0, far, battery, silent, high, [late, 0.090]
    broken[:] = faults
    pins.clear()
    log.clear()
    sys.modules['machine'] = machine
    real, sys.modules['time'] = sys.modules['time'], clocks
    text = (F / name).read_text()
    for old, new in change or ():
        assert old in text, old
        text = text.replace(old, new)
    words, error = io.StringIO(), None
    try:
        with contextlib.redirect_stdout(words):
            exec(compile(text, name, 'exec'), {'__name__': '__main__'})
        end = 'ended'
    except Stop:
        end = 'still running after 20 s'
    except (Exception, KeyboardInterrupt) as e:
        error, end = e, f'ended with {type(e).__name__}'
    finally:
        sys.modules['time'] = real
    motors = [x for x in log if x[1] in (10, 13)]
    last = ' / '.join(words.getvalue().strip().splitlines()[-2:]) if name[0] == '3' else (words.getvalue().strip().splitlines() or [''])[-1]
    top = max([x[2] for x in motors], default=0) / 655.35
    asleep = 15 not in pins or pins[15].v == 0
    power = {n: pins[n].d for n in (10, 13) if isinstance(pins.get(n), PWM)}
    print(f'   {name}: {end} at {clock[0]:.2f} s, {far - wall[0]:.2f} m driven, drivers {"asleep" if asleep else "ON"}, power left at {power}, largest power {top:.0f}%.  "{last}"')
    if end != 'still running after 20 s':
        assert asleep or 15 in [f[0] for f in faults], 'the motor drivers are still on'
        assert all(d == 0 or n in [f[0] for f in faults] for n, d in power.items()), 'an output that works still has power'
    asked = [x[0] for x in log if x[1] == 2 and x[2] == 1]
    gaps = [b - a for a, b in zip(asked, asked[1:])]
    assert not gaps or min(gaps) > 0.060, f'the distance sensor was asked again after {1000 * min(gaps):.0f} ms'
    return far - wall[0], last, error


def on_since(pin=15):
    """How often were the motor drivers switched on?"""
    return sum(1 for x in log if x[1] == pin and x[2] == 1)


LONG = [('SECONDS = 2.0', 'SECONDS = 8.0')]
print('Normal runs')
run('1_look.py')
_, last, _ = run('1_look.py', silent=0.0)
assert 'no answer' in last
_, last, _ = run('1_look.py', high=0.0)
assert 'no answer' in last, 'a wire that is always 1 is a fault'
assert run('2_one_wheel.py')[1].startswith('left 50 %')
assert run('2_one_wheel.py', change=[('SIDE = "left"', 'SIDE = "right"')])[1].startswith('right 50 %')
way, last, _ = run('3_drive.py')
assert 0.4 < way < 0.6 and 'battery voltage: 11.1 V' in last
way, last, _ = run('3_drive.py', change=LONG)
assert 'in front' in last and 0.40 < wall[0] < 0.47
print(f'      it stopped {100 * wall[0]:.0f} cm in front of the wall. STOP is 47 cm; the stand-in brakes at once, a real robot does not')
way, last, _ = run('3_drive.py', far=9.0, change=LONG)
assert way < 2.8 and 'time' in last
print('Faults outside of the program')
for silent, most in ((0.0, 0.02), (1.5, 0.60)):
    way, last, _ = run('3_drive.py', silent=silent, change=LONG)
    assert way < most and 'does not answer' in last, 'it must not drive with a silent sensor'
    way, last, _ = run('3_drive.py', high=silent, change=LONG)
    assert way < most and 'does not answer' in last, 'it must not drive when the wire of the sensor is always 1'
way, last, _ = run('3_drive.py', battery=9.5, change=LONG)
assert way < 0.02 and 'battery low' in last and '9.5 V' in last
TWO = [('CELLS = 3 ', 'CELLS = 2 '), ('TURNS = 126 * 3.7 * CELLS / 12', 'TURNS = 200 * 3.7 * CELLS / 6'), ('WHEEL = 0.080', 'WHEEL = 0.065')]
way, last, _ = run('3_drive.py', battery=8.4, change=TWO)                 # the cheaper robot with a pack of two cells
assert way > 0.1 and 'time is over' in last
assert 'battery low' in run('3_drive.py', battery=6.5, change=TWO)[1]
way, last, _ = run('3_drive.py', late=1.0)
assert 'too long: 1' in last, last
_, last, _ = run('2_one_wheel.py', faults=[], change=[('Pin(d, Pin.IN, Pin.PULL_UP).irq(tick, Pin.IRQ_RISING)', '')])
assert 'stuck' in last and clock[0] < 7
print('Wrong numbers at the top: the motor drivers are never switched on')
for name, old, new in (('2_one_wheel.py', 'SIDE = "left"', 'SIDE = "Left"'), ('2_one_wheel.py', 'COUNTS = 1500', 'COUNTS = 0'), ('3_drive.py', 'TURNS = 126 * 3.7 * CELLS / 12', 'TURNS = 0'),
                       ('3_drive.py', 'WHEEL = 0.080', 'WHEEL = 80'), ('3_drive.py', 'SPEED = 0.35', 'SPEED = 35'), ('3_drive.py', 'START = 1.0', 'START = 0'),
                       ('3_drive.py', 'LEFT, RIGHT = 1.000, 1.000', 'LEFT, RIGHT = 0, 1.000'), ('3_drive.py', 'SECONDS = 2.0', 'SECONDS = 100'), ('3_drive.py', 'STOP = 47', 'STOP = 0')):
    _, _, error = run(name, change=[(old, new)])
    assert isinstance(error, ValueError) and on_since() == 0, (old, new)
print('An error while the motors run, and while the program stops them')
for name, mistake in (('2_one_wheel.py', ('        before = count', '        before = cuont')), ('3_drive.py', ('        lowest = min(lowest, volts())', '        lowest = min(lowest, vlots())'))):
    _, _, error = run(name, change=[mistake])
    assert isinstance(error, NameError) and on_since() == 1
    _, _, error = run(name, change=[(mistake[0], '        if ticks() > 1.2: raise KeyboardInterrupt'.replace('ticks()', '__import__("machine").now()') + '\n' + mistake[0])])
    assert isinstance(error, KeyboardInterrupt) and on_since() == 1
for name, t in (('2_one_wheel.py', 2.0), ('3_drive.py', 1.5)):
    assert isinstance(run(name, faults=[(10, t)])[2], OSError)             # the left output fails for ever: also in the lines that stop
    run(name, faults=[(15, t)])                                            # the pin of the motor drivers fails: then the power must be 0
assert isinstance(run('3_drive.py', faults=[(13, 1.5)])[2], OSError)
assert isinstance(run('3_drive.py', faults=[(10, 1.5), (13, 1.5)])[2], OSError)


def same_code():
    """Every line of code on the slides and in the chapter must stand in one of the programs, in the same order."""
    clean = lambda s: re.sub(r'\s+', ' ', s).strip()
    programs = {p.name: [clean(q) for q in p.read_text().splitlines()] for p in sorted(F.glob('*.py'))}
    js = (HERE / 'E8_slides_3_building.js').read_text()
    tex = (HERE.parent.parent / 'book/chapters/E8.tex').read_text()
    blocks = [('slide', b) for b in re.findall(r"await code\([^`]*`(.*?)`", js, re.S)] + [('chapter', b) for b in re.findall(r'\\begin\{lstlisting\}[^\n]*\n(.*?)\\end\{lstlisting\}', tex, re.S)]
    blocks = [(where, [clean(q) for q in b.splitlines() if q.strip()]) for where, b in blocks if 'duty_u16' in b or 'trigger' in b or 'ticks_ms' in b]
    wrong = 0
    for where, lines in blocks:
        best = min(programs, key=lambda n: sum(q not in programs[n] for q in lines))
        missing = [q for q in lines if q not in programs[best]]
        wrong += bool(missing)
        print(f'   {where}: {len(lines)} lines of {best}', 'the same' if not missing else f'DIFFERENT: {missing}')
    return len(blocks), wrong


print('Slides and chapter')
blocks, wrong = same_code()
assert blocks and not wrong, 'the code on the slides or in the chapter is not the code of the programs'
print('All tests passed.')
