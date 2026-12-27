"""The small simulation in which the arm practises, and the table that it fills."""
import random
from math import cos, pi, sin

MOVES = (-2.0, 0.0, 2.0)                             # Nm, the three moves. The motor cannot do more than 2 Nm
ANGLES, SPEEDS, FASTEST = 36, 25, 11.0               # 36 x 25 cells of 10 degrees and 0.88 rad/s


class Table:
    """One number for every cell and every move: how many points will follow?"""

    def __init__(self, first_guess):
        self.q = [[first_guess] * len(MOVES) for _ in range(ANGLES * SPEEDS)]

    def cell(self, angle, speed):
        i = int(((angle + pi / 2) / (2 * pi) % 1) * ANGLES)          # 0 hangs down, 18 stands up
        j = int((speed + FASTEST) / (2 * FASTEST) * SPEEDS)
        return min(i, ANGLES - 1) * SPEEDS + max(0, min(SPEEDS - 1, j))

    def best(self, cell):
        row = self.q[cell]
        return MOVES[row.index(max(row))]

    def is_up(self, angle):
        return sin(angle) > 0.87                                     # less than about 30 degrees from the top


def move(angle, speed, torque, mass):
    """50 ms of physics: motor, gravity and friction turn the arm."""
    for _ in range(10):
        gravity = mass * 9.81 * 0.30 * cos(angle)
        speed += (torque - gravity - 0.1 * speed) / (0.1067 * mass) * 0.005
        angle += speed * 0.005
    return angle, speed


def points(kind, angle, speed):
    if kind == "height":
        return (sin(angle) - 1) / 2                  # -1 hanging down, 0 standing up
    if kind == "top":
        return 0.0 if sin(angle) > 0.94 else -1.0    # only the last 20 degrees count, about
    if kind == "speed":
        return min(1.0, abs(speed) / 10) - 1         # fast is good. Is it?
    raise ValueError(kind)


def practise(table, rounds, curiosity, patience, kind, mass, seed, tell=None):
    """Fills the table. Returns the results of the exams: one after every 20 rounds and one at the end."""
    rng = random.Random(seed)
    curve = []
    for n in range(rounds):
        if n % 20 == 0:
            curve.append(exam(table, mass))
            if tell:
                tell(n, rounds)                      # so that the control panel can say how far the practice is
        angle, speed = -pi / 2 + rng.uniform(-0.1, 0.1), 0.0
        cell = table.cell(angle, speed)
        rate = 0.35 - 0.3 * n / rounds               # learn fast at first, carefully at the end
        for _ in range(120):                         # 120 moves of 50 ms = 6 seconds
            row = table.q[cell]
            if rng.random() < curiosity:
                a = rng.randrange(len(MOVES))        # try something
            else:
                a = row.index(max(row))              # do what was best so far
            angle, speed = move(angle, speed, MOVES[a], mass)
            cell = table.cell(angle, speed)
            what_really_happened = points(kind, angle, speed) + patience * max(table.q[cell])
            row[a] += rate * (what_really_happened - row[a])
    curve.append(exam(table, mass))
    return curve


def exam(table, mass):
    """Share of 10 seconds in which the arm is up, without curiosity."""
    angle, speed, ups = -pi / 2, 0.0, 0
    for _ in range(200):
        angle, speed = move(angle, speed, table.best(table.cell(angle, speed)), mass)
        ups += table.is_up(angle)
    return ups / 200
