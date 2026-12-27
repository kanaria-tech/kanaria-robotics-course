"""The world of the exercise: a table, a cup, and a camera that has only one row of sixteen pixels.

The row sees 320 mm of the table, 20 mm for each pixel. A pixel is three numbers from 0 (dark) to 1 (bright):
red, green, blue. The right answer is the middle of the cup in millimetres from the left edge of the picture.
"""
import random

PIXELS, WIDE = 16, 20.0                       # 16 pixels of 20 mm
CUP, BOX = 80.0, 40.0                         # width of the cup and of the red box, in mm
ROOM = 10.0                                   # the cup fits between the fingers if the hand arrives at most 10 mm beside its middle
MIDDLE, UNIT = 160.0, 100.0                   # the network counts from the middle, in units of 100 mm: numbers near 1
TABLE = (0.45, 0.42, 0.38)
COLOURS = {"red": (0.80, 0.15, 0.12), "blue": (0.12, 0.25, 0.80), "white": (0.92, 0.92, 0.90), "black": (0.08, 0.08, 0.09)}
TEST_SEED = 1_000_000                         # makes the test pictures. For a last test that nobody has seen: 2_000_000, used once


def check(values, my_step):
    """Stops with a clear message if a value at the top of the program, or the function in my_step.py, cannot work."""
    for name, allowed in (("CUPS", ["red", "four colours", "any colour", "blue", "white", "black"]),
                          ("PLACES", ["everywhere", "left half", "right half"]), ("CLUTTER", [True, False]), ("STEP", ["ours", "mine"])):
        if values[name] not in allowed:
            raise ValueError(f"{name} = {values[name]!r} does not exist. Possible are: " + ", ".join(repr(a) for a in allowed) + ".")
    for name, least in (("EXAMPLES", 1), ("NEURONS", 0), ("ROUNDS", 0)):
        if values[name] != int(values[name]) or values[name] < least:
            raise ValueError(f"{name} = {values[name]!r} cannot work. It must be a whole number, {least} or more.")
        values[name] = int(values[name])
    if values["STEP"] == "mine":
        new = my_step(1.0, 0.5, 0.01)
        if isinstance(new, bool) or not isinstance(new, (int, float)):
            raise ValueError(f"my_step has to give back one number, the new weight. It gave back {new!r}. Look at the line with return.")


def covered(left, right):
    """Which part of each pixel lies between left and right? 0 is nothing, 1 is the whole pixel."""
    return [max(0.0, min(right, (i + 1) * WIDE) - max(left, i * WIDE)) / WIDE for i in range(PIXELS)]


def picture_of(place, colour, light=1.0, box=None, shadow=None, dice=None):
    """The 48 numbers for a cup at this place: first all red values, then all green, then all blue ones."""
    cup = covered(place - CUP / 2, place + CUP / 2)
    side = covered(box[0] - BOX / 2, box[0] + BOX / 2) if box else [0.0] * PIXELS
    dark = covered(*shadow) if shadow else [0.0] * PIXELS
    numbers = []
    for c in range(3):
        for i in range(PIXELS):
            value = TABLE[c] * (1 - side[i]) + (box[1][c] if box else 0) * side[i]
            value = (value * (1 - cup[i]) + colour[c] * cup[i]) * light * (1 - 0.5 * dark[i])
            if dice:
                value += dice.gauss(0, 0.02)                    # no camera is perfect
            numbers.append(min(1.0, max(0.0, value)))
    return numbers


class Kitchen:
    """Makes examples of one kind, and tests in which exactly one thing is different."""

    def __init__(self, cups, places, clutter):
        self.cups, self.places, self.clutter = cups, places, clutter

    def colour(self, dice, cups):
        if cups == "any colour":
            while True:                       # red, green or blue must differ from the table by more than 0.3. If not, draw again
                colour = [dice.uniform(0.05, 0.95) for _ in range(3)]
                if max(abs(a - b) for a, b in zip(colour, TABLE)) > 0.3:
                    return colour
        name = dice.choice(list(COLOURS)) if cups == "four colours" else cups
        return [min(1.0, max(0.0, v + dice.uniform(-0.05, 0.05))) for v in COLOURS[name]]

    def example(self, dice, cups=None, places=None, extra=None):
        """One picture and its right answer in mm. extra: "box", "shadow", "nothing", or None: as in the training."""
        low, high = {"everywhere": (60, 260), "left half": (60, 160), "right half": (160, 260)}[places or self.places]
        place = dice.uniform(low, high)
        colour = self.colour(dice, cups or self.cups)
        if extra is None and self.clutter and dice.random() < 0.5:
            extra = dice.choice(["box", "shadow"])
        box = shadow = None
        if extra == "box":                    # somewhere on the table, at least 20 mm beside the cup
            where = place
            while abs(where - place) < CUP / 2 + BOX / 2 + 20:
                where = dice.uniform(20, 300)
            box = (where, self.colour(dice, "red"))
        if extra == "shadow":
            left = dice.uniform(0, 220)
            shadow = (left, left + dice.uniform(80, 160))
        return picture_of(place, colour, dice.uniform(0.8, 1.2), box, shadow, dice), place

    def examples(self, number, seed):
        dice = random.Random(seed)
        return [self.example(dice) for _ in range(number)]

    def tests(self, number=200):
        """The first test has pictures of the same kind as the training. In each of the others one thing is fixed. The pictures
        are the same in every run, as long as CUPS, PLACES and CLUTTER stay the same."""
        kinds = {"same kind": {}, "blue cups": {"cups": "blue"}, "red box": {"extra": "box"}, "shadow": {"extra": "shadow"},
                 "right half": {"places": "right half"}}
        result = {}
        for i, (name, change) in enumerate(kinds.items()):
            dice = random.Random(TEST_SEED + i)
            result[name] = [self.example(dice, **change) for _ in range(number)]
        dice = random.Random(TEST_SEED)           # as "same kind", but never a box or a shadow
        result["cup alone"] = [self.example(dice, extra="nothing") for _ in range(number)]
        return result

    def report(self, network, training, tests):
        """Prints the result in one line, and returns it for the table in the panel."""
        miss = {name: average_miss(network, pictures) for name, pictures in tests.items()}
        first = average_miss(network, training)
        if first is None or None in miss.values():
            print("The weights have become too large for the computer. Is the learning rate too large, or the sign of the step wrong?")
            return {"end": "weights too large"}
        print(f"Average miss: {first:.1f} mm in the training. New pictures: " +
              ", ".join(f"{name} {mm:.1f} mm" for name, mm in miss.items()) + ".")
        side = misses(network, tests["right half"])
        average = sum(side) / len(side)
        print(f"Cups in the right half: on average the hand arrives {abs(average):.1f} mm too far to the {'right' if average > 0 else 'left'}.")
        hits = sum(abs(d) <= ROOM for d in misses(network, tests["same kind"])) / len(tests["same kind"])
        return {"training": first, "same": miss["same kind"], "hits": 100 * hits, "clear": miss["cup alone"], "blue": miss["blue cups"],
                "box": miss["red box"], "shadow": miss["shadow"], "right": miss["right half"]}


def misses(network, pictures):
    """How far beside the cup does the hand arrive? In mm, positive: too far to the right."""
    return [MIDDLE + UNIT * network.guess(picture)[1] - place for picture, place in pictures]


def average_miss(network, pictures):
    """The average distance between hand and cup in mm, or None if the numbers have become too large."""
    average = sum(abs(d) for d in misses(network, pictures)) / len(pictures)
    return average if average < 1e6 else None
