"""A robot on two wheels, balanced by a small neural network.

Save memory with fewer bits, then give the network a slower or an unreliable computer.
"""
from brain import BIASES, INPUT_SCALE, LARGEST_VALUES, OUTPUT_SCALE, WEIGHTS
from panel_setup import panel
from tools import Computer, Wobbly

WEIGHT_BITS = 32       # 2 to 31, or 32 = ordinary numbers
VALUE_BITS = 32        # the same for the values that go into each layer
RANGE = 1.0            # length of the ruler for these values: 1.0 = up to the largest value of the test drive

LOOP_MS = 10           # a new decision every ... milliseconds (even numbers: the simulation goes in steps of 2 ms)
CALCULATION_MS = 2     # how long the computer calculates
PAUSE_MS = 0           # now and then the computer is busy with something else, for so long
PAUSE_EVERY = 1.0      # seconds between two pauses, on average
SEED = 1               # another number: other moments of the pauses and other noise of the sensors
panel.use(globals())   # the control panel in the browser may replace the numbers above


def quantise(value, largest, bits):
    """Write the value as  step * whole number."""
    if bits == 32:
        return value
    most = 2 ** (bits - 1) - 1                     # 8 bits: whole numbers from -127 to 127
    step = largest / most
    number = round(value / step)
    number = max(-most, min(most, number))         # too large for the range: cut off
    return number * step


LARGEST_WEIGHTS = [max(abs(w) for row in layer for w in row) for layer in WEIGHTS]
SMALL_WEIGHTS = [[[quantise(w, big, WEIGHT_BITS) for w in row] for row in layer]
                 for layer, big in zip(WEIGHTS, LARGEST_WEIGHTS)]


def network(values):
    """Lean, speed of leaning, place, speed  ->  acceleration of the wheels."""
    values = [v / scale for v, scale in zip(values, INPUT_SCALE)]
    for i, (weights, biases) in enumerate(zip(SMALL_WEIGHTS, BIASES)):
        values = [quantise(v, LARGEST_VALUES[i] * RANGE, VALUE_BITS) for v in values]
        values = [sum(w * v for w, v in zip(row, values)) + b for row, b in zip(weights, biases)]
        if i < len(WEIGHTS) - 1:
            values = [max(0.0, v) for v in values]                         # ReLU
    return values[0] * OUTPUT_SCALE


robot = Wobbly(panel, SMALL_WEIGHTS, WEIGHT_BITS, SEED)
computer = Computer(LOOP_MS, CALCULATION_MS, PAUSE_MS, PAUSE_EVERY, SEED)
while robot.step():
    if computer.is_free(robot.time):
        computer.start(robot.time, network(robot.look()))
    robot.accelerate(computer.last_answer(robot.time))     # the motors keep the last command
    robot.show(computer)
panel.result(**robot.report(computer))
