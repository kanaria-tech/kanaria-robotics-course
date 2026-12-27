"""Where is the robot, and how wrong may the answer be? An extended Kalman filter in 40 lines.

state = [x, y, theta]      the estimate: metres, metres, radians
P     = 3 x 3 table        how wrong it may be: variances, and how the errors hang together
"""
from math import cos, hypot, sin
from panel_setup import panel
from tools import BEACONS, Board, World

USE_BEACONS = False        # False: only the wheels
WHEEL_NOISE = 0.05         # the filter expects 5 cm of error after 1 m, and 0.05 rad (3 degrees) in the direction
RANGE_NOISE = 0.10         # metres: the error that the filter expects in one distance
GATE = 0                   # 3: ignore distances that are more than 3 sigma away. 0: use all of them
LISTEN_TO = [0, 1, 2, 3]   # the numbers of the beacons that the filter uses
REFLECTIONS = False        # True: some radio signals take a detour, and the distance is too long
SEED = 4                   # another number: other random errors of the beacons
panel.use(globals())       # the control panel in the browser may replace the values above


def predict(state, P, way, turn):
    """The wheels say: 'way' metres forward, 'turn' radians to the left. After this the filter is less sure."""
    x, y, a = state
    middle = a + turn / 2
    dx, dy = way * cos(middle), way * sin(middle)
    F = [[1, 0, -dy], [0, 1, dx], [0, 0, 1]]
    P = [[sum(F[i][k] * P[k][m] * F[j][m] for k in range(3) for m in range(3)) for j in range(3)] for i in range(3)]
    grow = WHEEL_NOISE ** 2 * abs(way)
    P[0][0] += grow * cos(middle) ** 2
    P[1][1] += grow * sin(middle) ** 2
    P[0][1] = P[1][0] = P[0][1] + grow * cos(middle) * sin(middle)
    P[2][2] += WHEEL_NOISE ** 2 * (abs(way) + abs(turn))
    return [x + dx, y + dy, a + turn], P


def update(state, P, beacon, measured):
    """A beacon says: you are 'measured' metres away. After this the filter is more sure."""
    bx, by = BEACONS[beacon]
    dx, dy = state[0] - bx, state[1] - by
    expected = max(1e-6, hypot(dx, dy))                                # never 0: on top of a beacon there is no direction
    H = [dx / expected, dy / expected, 0]                              # how the distance changes with x, y, theta
    PH = [sum(P[i][k] * H[k] for k in range(3)) for i in range(3)]
    S = sum(H[i] * PH[i] for i in range(3)) + RANGE_NOISE ** 2         # the expected square of the surprise
    surprise = measured - expected
    if GATE and surprise ** 2 > GATE ** 2 * S:
        return state, P
    K = [PH[i] / S for i in range(3)]                                  # the Kalman gain
    state = [state[i] + K[i] * surprise for i in range(3)]
    P = [[P[i][j] - K[i] * PH[j] for j in range(3)] for i in range(3)]
    return state, P


world = World(REFLECTIONS, SEED)
board = Board(world.robot)
state, P = list(world.truth()), [[1e-4, 0, 0], [0, 1e-4, 0], [0, 0, 1e-4]]     # it starts at the right place, known to 1 cm
while world.step():                                                    # one minute
    state, P = predict(state, P, *world.wheels())
    beacon, measured = world.distance()                                # every 0.1 s one beacon answers
    if USE_BEACONS and beacon in LISTEN_TO:
        state, P = update(state, P, beacon, measured)
    panel.show(**board.show(state, P, world.truth()))
world.stop()
panel.result(**board.report())
