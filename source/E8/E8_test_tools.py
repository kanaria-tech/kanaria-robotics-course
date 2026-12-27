"""Tests the program of the exercise E8_build_before_you_buy without Webots, with a very simple world: two wheels that never slip.

    python3 E8/E8_test_tools.py              faults, restarts, energy, all tests of experiment 7 (a few seconds)
    python3 E8/E8_test_tools.py 60 real      also drives robots 1 to 60 of the lists whose name contains "real", and compares with the stored runs of Webots

The simple world is no replacement for Webots: no slip, no tilting, no wall."""
import contextlib
import io
import json
import re
import sys
import types
from math import cos, pi, sin
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROGRAM = HERE.parent / 'webots_exercises/E8_build_before_you_buy/controllers/bookworm'
sys.path.insert(0, str(PROGRAM))
sys.dont_write_bytecode = True


class Field:
    def __init__(s):
        s.v = {}

    def __getattr__(s, name):
        return lambda *a: s.v.__setitem__(name, a)


class Device:
    value, torque = 0.0, 0.0

    def enable(s, dt):
        pass

    def getValue(s):
        return s.value

    def setTorque(s, t):
        s.torque = t


class World:
    """Takes the place of the Supervisor of Webots."""
    DT = 0.004
    now = None

    def __init__(s):
        World.now = s
        s.fields, s.devices = {}, {}
        s.x = s.y = s.yaw = s.v = s.turn = s.f = 0.0
        s.held = False
        s.bot = None

    def getBasicTimeStep(s):
        return 4

    def getSelf(s):
        return s

    def getFromDef(s, name):
        return types.SimpleNamespace(getField=lambda field: s.fields.setdefault((name, field), Field()))

    def getField(s, name):
        f = Field()
        f.setSFVec3f = lambda v: s.__dict__.update(x=v[0], y=v[1], z=v[2]) if name == 'translation' else None
        f.setSFRotation = lambda r: s.__dict__.update(yaw=r[3])
        return f

    def getDevice(s, name):
        return s.devices.setdefault(name, Device())

    def getPosition(s):
        return s.x, s.y, 0.04

    def getOrientation(s):
        return [cos(s.yaw), -sin(s.yaw), 0, sin(s.yaw), cos(s.yaw), 0, 0, 0, 1]

    def getVelocity(s):
        return [s.v * cos(s.yaw), s.v * sin(s.yaw), 0, 0, 0, s.turn]

    def setVelocity(s, v):
        s.v = s.turn = 0.0

    def addForce(s, f, relative):
        s.f += f[0] * cos(s.yaw) + f[1] * sin(s.yaw)

    def addTorque(s, t, relative):
        pass

    def number(s, name, field, call, at=0):
        return s.fields[name, field].v[call][at]

    def step(s, dt):
        left, right, a, b = (s.getDevice(n) for n in ('left', 'right', 'left counter', 'right counter'))
        test, home = (s.bot.test, s.bot.goal) if s.bot else ('drive', 2.0)
        ra, rb = s.number('LEFT_SHAPE', 'radius', 'setSFFloat'), s.number('RIGHT_SHAPE', 'radius', 'setSFFloat')
        ja, jb = (s.number(n + '_PHYSICS', 'inertiaMatrix', 'setMFVec3f', 1)[2] for n in ('LEFT', 'RIGHT'))
        m, track = s.bot.kg if s.bot else 2.0, 0.18
        if test in ('wheels up',):
            for d, t, j in ((a, left.torque, ja), (b, right.torque, jb)):
                d.rate = getattr(d, 'rate', 0.0) + t / j * s.DT
                d.value += d.rate * s.DT
        elif test == 'push':                                         # the hand moves it, the wheels roll (or slip on the shaft: then the program does that)
            goal = min(1.0, max(0.0, s.bot.time - 0.4) * 0.25)
            a.value, b.value, s.x = goal / ra, goal / rb, goal
        elif test == 'drive':
            slope = sin(0.08707) if s.bot and s.bot.goal > 3 and 3.0 < s.x < 4.146 else 0.0
            ea, eb, inertia = m / 4 + ja / ra ** 2, m / 4 + jb / rb ** 2, m * 0.006      # equal shares, a small turning inertia
            push = left.torque / ra + right.torque / rb + s.f - m * 9.81 * slope
            s.v += push / (m + ja / ra ** 2 + jb / rb ** 2) * s.DT
            s.turn += (right.torque / rb - left.torque / ra) * track / 2 / (inertia + (ja / ra ** 2 + jb / rb ** 2) * track ** 2 / 4) * s.DT
            s.x, s.y, s.yaw = s.x + s.v * cos(s.yaw) * s.DT, s.y + s.v * sin(s.yaw) * s.DT, s.yaw + s.turn * s.DT
            a.value += (s.v - s.turn * track / 2) / ra * s.DT
            b.value += (s.v + s.turn * track / 2) / rb * s.DT
        s.f = 0.0
        s.getDevice('distance').value = 0.50 if test == 'sensor' else min(4.0, home + 0.40 - s.x)
        return 0


sys.modules['controller'] = types.SimpleNamespace(Supervisor=World)
import parts  # noqa: E402
import tools  # noqa: E402

SOURCE = (PROGRAM / 'bookworm.py').read_text(encoding='utf-8').replace('from panel_setup import panel\n', '').replace('panel.use(globals())', '').replace('RIGHT, panel)', 'RIGHT)')
SOURCE = SOURCE.replace('while robot.step():', 'link(robot)\nwhile robot.step():\n    watch(robot)').replace('    panel.show(**robot.numbers())\n', '').replace('panel.result(**report(robot, ANSWER, strong_enough))', 'out = report(robot, ANSWER, strong_enough)')
assert 'panel.' not in SOURCE, 'the program has changed, look at the lines above'


def drive(watch=lambda robot: None, **values):
    text = SOURCE
    for name, value in values.items():
        text, n = re.subn(rf'(?m)^{name} = [^#\n]*', lambda m: f'{name} = {value!r}   ', text)
        assert n == 1, name
    space, words = {'link': lambda robot: setattr(World.now, 'bot', robot), 'watch': watch}, io.StringIO()
    with contextlib.redirect_stdout(words):
        exec(compile(text, 'bookworm.py', 'exec'), space)
    space['out'].update(robot=space['robot'], words=words.getvalue())
    return space['out']


GOOD = dict(MOTOR='middle', WHEEL=80, BATTERY='pack11', GUIDE='tape', TASK='whole')
if __name__ == '__main__':
    print('1. Four small cells and a computer with Linux: every test gives an answer, also when the computer does not run')
    for test in ('drive', 'battery', 'one wheel', 'wheels up', 'push', 'sensor', 'rule'):
        r = drive(COMPUTER='linux', TEST=test)
        print(f'   {test:10s}', r['end'], f"[{r['robot'].restarts} restarts]")
        assert test in ('drive', 'rule') or 'computer' in r['end'], 'a value although the computer is off'
    print('2. A restart, forced at every possible step of the 20 ms: the program sleeps for one second and then waits for five new readings')
    for at in range(250, 256):
        seen = []

        def dip(robot):
            if robot.count == at:
                robot.electric.source = 2.0
            if robot.restarts and robot.electric.source < 3:
                robot.electric.source = 6.0
                seen.append(robot.time)
            if seen and robot.time < seen[0] + 0.99:
                assert not robot.running and not robot.awake and not robot.readings and robot.duty == [0.0, 0.0] and robot.counts == [0, 0], 'it works without power'
            if seen and robot.awake and len(seen) == 1:
                assert len(robot.readings) == 5 and robot.distance < 4.0, 'it decides without readings'
                seen.append(robot.time)
        r = drive(dip)
        assert r['robot'].restarts == 1 and seen[1] - seen[0] > 1.0 and r['end'] == 'arrived', r['end']
    print('   passed, awake again after', round(seen[1] - seen[0], 2), 's')
    print('3. Standing still: 0.6 s between the first moment and the end')
    first = []

    def still(robot):
        if robot.since is not None and not first:
            first.append(robot.time)
    r = drive(still)
    print(f"   {r['end']}: stands from {first[0]:.3f} s, end {r['robot'].time:.3f} s")
    assert abs(r['robot'].time - first[0] - 0.6) < 1e-6
    print('4. Energy: a motor never gives more electrical power than its wheel loses, and the other way round')
    for motor in parts.MOTORS:
        for battery in parts.BATTERIES:
            d = parts.Drive(motor, battery, 'small')
            for speed in [k * 0.5 for k in range(-40, 41)]:
                for duty in [k / 20 for k in range(-20, 21)]:
                    torque = d.step([duty, duty], [speed, speed])
                    wheel, electric = torque[0] * speed, d.back[0] * d.current[0] * speed      # W: at the wheel, and changed in the motor
                    assert wheel <= electric + 1e-9, (motor, battery, speed, duty)
                    supply = d.volts * d.total
                    heat = d.ohm * 2 * d.current[0] ** 2 + d.watts
                    assert d.volts < 3.01 or abs(supply - heat - 2 * electric) < 1e-6 * max(1, abs(supply)), (supply, heat, electric)
    print('   passed')
    print('5. Experiment 7: every fault in every test')
    for sick in range(1, 7):
        print(f'   robot {sick}:', ' | '.join(drive(SICK=sick, TEST=t)['end'] for t in ('battery', 'one wheel', 'wheels up', 'push', 'sensor')))
    print('6. The fast motor, held:')
    for test in ('battery', 'one wheel'):
        r = drive(**{**GOOD, 'MOTOR': 'fast'}, TEST=test)
        print(f"   {r['end']}, battery {r['amps']:.2f} A, one motor {r['motor']:.2f} A")
    print('7. The rule as delivered:', drive(TEST='rule')['end'])
    if len(sys.argv) > 1:
        from E8_webots_experiments import OUT, SETTINGS
        old = {(x['job'], x['robot']): x for x in json.loads(OUT.read_text())}
        for name, (values, robots) in SETTINGS.items():
            if (len(sys.argv) > 2 and not any(w in name for w in sys.argv[2:])) or values.get('TEST', 'drive') != 'drive':
                continue
            mine = {k: drive(**{**values, 'ROBOT': k}) for k in list(robots)[:int(sys.argv[1])]}
            there = {k: old[name, k] for k in mine if (name, k) in old}
            good = lambda r: sum(x['end'] == 'arrived' for x in r.values())
            print(f"   {name:50s} arrived {good(mine):2d} of {len(mine)}, in Webots {good(there):2d} of {len(there)}; same end for {sum(mine[k]['end'] == there[k]['end'].replace('touched the edge', 'too far to the side') for k in there)}")
    print('All tests passed.')
