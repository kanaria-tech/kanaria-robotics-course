"""The canteen: a counter with cups, and a camera that has only one row of sixteen pixels. The same little world as in exercise D0.

The row sees 320 mm of the counter, 20 mm for each pixel. A pixel is three numbers: how much red, green and blue it has more (or less)
than the empty counter. The right answer is the middle of the cup in millimetres from the left edge of the picture.
"""
PIXELS, WIDE, CUP = 16, 20.0, 80.0            # 16 pixels of 20 mm, a cup is 80 mm wide
ROOM = 10.0                                   # the open hand has 10 mm of room on each side of the cup
MIDDLE, UNIT = 160.0, 100.0                   # the network counts from the middle, in units of 100 mm: numbers near 1
COUNTER = (0.45, 0.42, 0.38)
COLOURS = {"red": (0.80, 0.15, 0.12), "blue": (0.12, 0.25, 0.80)}
WEEKS, CUPS = 40, 100                         # one year of work: 40 weeks with 100 cups each
CHANGE_WEEK = 13                              # before this week nothing has changed. The robot does not know this number
BACK_WEEK = 27                                # in this week the red cups come back from the cupboard


class Cup:
    """One cup: what the camera saw, where the cup stands, its colour, and whether it is so wet that it slips out of the hand."""

    def __init__(self, picture, place, colour="red", wet=False):
        self.picture, self.place, self.colour, self.wet = picture, place, colour, wet
        self.held = self.week = None          # was it in the hand, and in which week? The robot writes this down when it has tried


def picture_of(place, colour, light=1.0, dice=None):
    """The 48 numbers for a cup at this place: first all red values, then all green, then all blue ones."""
    numbers = []
    for c in range(3):
        for i in range(PIXELS):
            cup = max(0.0, min(place + CUP / 2, (i + 1) * WIDE) - max(place - CUP / 2, i * WIDE)) / WIDE
            value = (COUNTER[c] * (1 - cup) + colour[c] * cup) * light
            if dice:
                value += dice.gauss(0, 0.02)                    # no camera is perfect
            numbers.append(min(1.0, max(0.0, value)) - COUNTER[c])
    return numbers


def make_cup(dice, blue=0.0, light=1.0, moved=0.0, places=(60, 260), wet=0.0):
    """One cup. blue: share of blue cups. light: 1 is the first day. moved: the camera looks so many mm further to the right."""
    place, name = dice.uniform(*places), "blue" if dice.random() < blue else "red"
    colour = [min(1.0, max(0.0, v + dice.uniform(-0.05, 0.05))) for v in COLOURS[name]]
    picture = picture_of(place - moved, colour, light * dice.uniform(0.8, 1.2), dice)
    return Cup(picture, place, name, dice.random() < wet)


def situation(change, week):
    """What is different from the first day in this week?"""
    if change == "nothing" or week < CHANGE_WEEK:
        return {}
    return {"blue cups": {"blue": 1.0 if week < BACK_WEEK else 0.5},      # first only blue ones, later the red ones come back
            "a few blue cups": {"blue": 0.05},                            # some guests bring their own cup
            "less light": {"light": max(0.5, 1 - 0.025 * (week - CHANGE_WEEK + 1))},        # a little darker every week
            "camera moved": {"moved": 15.0},
            "cups on the left": {"places": (60, 160)}}[change]


def week_of(dice, change, week):
    """The 100 cups of one week. In one of six weeks many cups are wet and slip out of the hand. The network cannot change that."""
    wet = 0.10 if dice.random() < 1 / 6 else 0.01
    return [make_cup(dice, wet=wet, **situation(change, week)) for _ in range(CUPS)]


def right_place(network, cup):
    """Does the hand come down around the cup? Then it is at most 10 mm beside the middle of the cup."""
    return abs(network.place(cup.picture) - cup.place) <= ROOM


def grasped(network, cup):
    """Is the cup in the hand? The robot feels this when it closes the hand. A wet cup slips out, also at the right place."""
    return right_place(network, cup) and not cup.wet


def share(network, cups):
    """How many of 100 cups does this network grasp, if none of them is wet?"""
    return 100 * sum(right_place(network, cup) for cup in cups) / len(cups)
