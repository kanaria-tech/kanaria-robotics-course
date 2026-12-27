"""D0 - Find the cup with sixteen pixels.  Guess, measure the error, change every weight a little. Again and again."""
import random
from controller import Supervisor
from inside import show_inside
from kitchen import MIDDLE, UNIT, Kitchen, average_miss, check
from my_step import my_step
from panel_setup import panel

CUPS = "red"                                  # cups in the training: "red", "four colours" or "any colour"
PLACES = "everywhere"                         # "left half": in the training the middle of every cup lies between 60 and 160 mm
CLUTTER = False                               # True: a red box or a shadow in about half of the training pictures
EXAMPLES = 400                                # training pictures, each with the right answer
NEURONS = 0                                   # in the middle layer. 0: the pixels go straight to the answer
RATE = 0.01                                   # the learning rate: a weight changes by RATE times its slope
ROUNDS = 100                                  # how many times it sees every example
STEP = "ours"                                 # "mine": use the function in my_step.py
SEED = 1                                      # another number: other examples, another order, and other first weights of the neurons
panel.use(globals())                          # the control panel in the browser may replace the numbers above
check(globals(), my_step)                     # stops with a clear message if one of these values cannot work


def our_step(weight, slope, rate):
    """Downhill: against the slope, and further where it is steep."""
    return weight - rate * slope


step = my_step if STEP == "mine" else our_step


def add_up(weights, numbers):
    """Multiply in pairs, then add: the calculation that a neuron makes."""
    return sum(w * x for w, x in zip(weights, numbers))


class Network:
    """48 numbers go in (red, green and blue of 16 pixels), one number comes out: the place of the cup."""

    def __init__(self, neurons, dice):
        self.first = [[dice.gauss(0, 0.05) for _ in range(48)] for _ in range(neurons)]      # weights of the neurons
        self.first_bias = [0.0] * neurons
        self.last = [dice.gauss(0, 0.35) for _ in range(neurons)] if neurons else [0.0] * 48  # weights of the answer
        self.last_bias = 0.0

    def guess(self, picture):
        """Returns what goes into the last sum, and the answer."""
        values = picture
        if self.first:
            values = [max(0.0, add_up(w, picture) + b) for w, b in zip(self.first, self.first_bias)]
        return values, add_up(self.last, values) + self.last_bias

    def learn(self, picture, truth):
        """One example, one small change of every weight. The loss is the square of the error."""
        values, answer = self.guess(picture)
        slope = 2 * (answer - truth)          # how fast the loss grows when the answer grows
        for n in range(len(self.first)):      # hand the slope back to every neuron that has answered
            if values[n] > 0:
                back = slope * self.last[n]
                self.first[n] = [step(w, back * x, RATE) for w, x in zip(self.first[n], picture)]
                self.first_bias[n] = step(self.first_bias[n], back, RATE)
        self.last = [step(w, slope * v, RATE) for w, v in zip(self.last, values)]
        self.last_bias = step(self.last_bias, slope, RATE)


robot = Supervisor()
kitchen = Kitchen(CUPS, PLACES, CLUTTER)
training = kitchen.examples(EXAMPLES, seed=SEED)
tests = kitchen.tests()                       # 200 new pictures of each kind, never used for the training
dice = random.Random(SEED)
network = Network(NEURONS, dice)

while robot.step(1) != -1:                    # one turn of the loop is one round through all examples
    miss, new = average_miss(network, training), average_miss(network, tests["same kind"])
    too_large = miss is None or new is None
    end = too_large or robot.getTime() > ROUNDS
    panel.show(round=robot.getTime() - 1, training=miss, new=new)
    show_inside(panel, network, too_large, end)
    if end:
        break
    dice.shuffle(training)
    for picture, truth in training:
        network.learn(picture, (truth - MIDDLE) / UNIT)

panel.result(**kitchen.report(network, training, tests))
