"""The network of lecture D0: 48 numbers go in, 8 neurons, one number comes out. 401 numbers can change."""
import copy
from canteen import MIDDLE, UNIT

NEURONS, RATE = 8, 0.05


def add_up(weights, numbers):
    """Multiply in pairs, then add: the calculation that a neuron makes."""
    return sum(w * x for w, x in zip(weights, numbers))


class Network:
    def __init__(self, dice):
        self.first = [[dice.gauss(0, 0.05) for _ in range(48)] for _ in range(NEURONS)]
        self.first_bias = [0.0] * NEURONS
        self.last = [dice.gauss(0, 0.35) for _ in range(NEURONS)]
        self.last_bias = 0.0

    def copy(self):
        return copy.deepcopy(self)

    def guess(self, picture):
        values = [max(0.0, add_up(w, picture) + b) for w, b in zip(self.first, self.first_bias)]
        return values, add_up(self.last, values) + self.last_bias

    def place(self, picture):
        """The answer in mm: here the hand comes down."""
        return MIDDLE + UNIT * self.guess(picture)[1]

    def learn(self, cup):
        """One example, one small change of every number, against its slope (lecture D0)."""
        values, answer = self.guess(cup.picture)
        slope = 2 * (answer - (cup.place - MIDDLE) / UNIT)
        for n, value in enumerate(values):
            if value > 0:
                step = RATE * slope * self.last[n]
                self.first[n] = [w - step * x for w, x in zip(self.first[n], cup.picture)]
                self.first_bias[n] -= step
        self.last = [w - RATE * slope * v for w, v in zip(self.last, values)]
        self.last_bias -= RATE * slope
