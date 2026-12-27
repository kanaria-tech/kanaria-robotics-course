"""The exercise C3_2_how_sure without Webots, with its own program and its own tools.py: one minute of laps in 0.1 s.
The robot is simpler: the wheels do not slip, only the right one is a little larger than the program assumes.

    .venv/bin/python C3/C3_part2_exercise_without_webots.py
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import types
from math import cos, sin

FOLDER = ROOT + '/webots_exercises/C3_2_how_sure/controllers/estimate/'


class NoPanel:
    """Instead of the control panel. It sets the values that run() was called with."""

    def __init__(self, values):
        self.values = values

    def use(self, program):
        assert set(self.values) <= set(program), 'the program has no such constant'
        program.update(self.values)

    def show(self, **values):
        pass

    result = show


class NoDevice:
    """Instead of the display and of the robot."""

    def __getattr__(self, name):
        return lambda *arguments: self if name == 'getDevice' else 640


def run(rr=0.0402, slip=1.0, seed=None, beside=0.0, duration=60, **values):
    """rr: real radius of the right wheel. duration: of the drive in seconds. beside: the filter starts this many metres beside the real robot. The other names are the constants
    of the program. Returns for every step: truth x, y, estimate x, y, half length, half width and direction of the ellipse"""
    values.update({} if seed is None else dict(SEED=seed))
    trace = []

    tools = types.ModuleType('tools')
    sys.modules['controller'] = types.ModuleType('controller')
    sys.modules['controller'].Supervisor = NoDevice
    sys.modules['panel_setup'] = types.ModuleType('panel_setup')
    sys.modules['panel_setup'].panel, sys.modules['panel_setup'].draw_ellipses = NoPanel(values), lambda ellipses: None
    exec(open(FOLDER + 'tools.py').read(), tools.__dict__)

    class World(tools.World):
        def __init__(self, reflections, number):
            self.time, self.beacon, self.robot, self.place, self.way = 0.0, 0, NoDevice(), (-1.5, -1.2, 0.0), (0, 0)
            self.reflections, self.random = reflections, tools.random.Random(number)

        def step(self):
            if self.time > duration - 0.048:
                return False
            t = self.time % sum(part[0] for part in tools.PLAN)
            for seconds, speed, turning in tools.PLAN:
                if t < seconds:
                    break
                t -= seconds
            self.way = [(speed + side * tools.HALF_AXLE * turning) / tools.RADIUS * 0.096 for side in (-1, 1)]
            left, right = self.way[0] * tools.RADIUS * slip, self.way[1] * rr * slip
            d, a, (x, y, h) = (left + right) / 2, (right - left) / (2 * tools.HALF_AXLE), self.place
            self.place = x + d * cos(h + a / 2), y + d * sin(h + a / 2), h + a
            self.time += 0.096
            return True

        def wheels(self):
            left, right = [angle * tools.RADIUS for angle in self.way]
            return (left + right) / 2, (right - left) / (2 * tools.HALF_AXLE)

        def truth(self):
            return self.place

        def stop(self):
            pass

    class Board(tools.Board):
        def show(self, state, P, truth):
            trace.append((truth[0], truth[1], state[0], state[1], *tools.ellipse(P)))
            return super().show(state, P, truth)

    tools.World, tools.Board = World, Board
    sys.modules['tools'] = tools
    program = open(FOLDER + 'estimate.py').read()
    if beside:
        assert program.count('\nwhile world.step()') == 1
        program = program.replace('\nwhile world.step()', f'\nstate[0] += {beside}\nwhile world.step()')
    exec(program, {'__name__': 'estimate'})
    return trace


if __name__ == '__main__':
    for k in (
        {},
        dict(USE_BEACONS=True),
        dict(USE_BEACONS=True, RANGE_NOISE=0.01),
        dict(USE_BEACONS=True, RANGE_NOISE=1.0),
        dict(USE_BEACONS=True, WHEEL_NOISE=0.001),
        dict(USE_BEACONS=True, LISTEN_TO=[0]),
        dict(USE_BEACONS=True, REFLECTIONS=True),
        dict(USE_BEACONS=True, REFLECTIONS=True, GATE=3),
    ):
        print('##', k)
        tr = run(**k)
    print('range', min(t[0] for t in tr), max(t[0] for t in tr), min(t[1] for t in tr), max(t[1] for t in tr))
