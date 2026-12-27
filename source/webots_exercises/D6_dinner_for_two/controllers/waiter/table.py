"""The world of this exercise as rules: the table, the things, the scenes, the skills and the judge.
Nothing here needs Webots. The same rules run behind the arm that you see and in the calculation of many scenes.
You do not need to change this file."""
import random
import re
from math import atan2, ceil, cos, hypot, sin

from interpreter import BrokeOff, Interpreter, NeverEnds

THINGS = ("plate 1", "bowl 1", "plate 2", "bowl 2")
RADIUS = {"plate": 0.11, "bowl": 0.07, "toy cat": 0.05}             # metres
HEIGHT = {"plate": 0.02, "bowl": 0.07, "toy cat": 0.11}
EDGE_X, EDGE_Y = 0.60, 0.35                                         # the table goes from -EDGE to +EDGE. Its middle is (0, 0)
TOP = 0.30                                                          # the arm needs no more height than this
BASE, REACH, NEAR = (0.0, 0.25), 0.72, 0.12                         # where the arm stands on the table, how far it reaches, and how near to its own foot
TRAY = (-0.28, 0.28, -0.29, 0.09)                                   # from left to right and from front to back. It is 1 cm high
SEATS = {"plate 1": (-0.42, -0.05, 0.0), "bowl 1": (-0.42, -0.05, 0.02), "plate 2": (0.42, -0.05, 0.0), "bowl 2": (0.42, -0.05, 0.02)}
CAMERA = (0.10, 0.45, 0.85)                                         # it hangs behind the arm and looks straight down
GRIP, LEVEL = 0.015, 0.010                                          # metres: so exact must a grasp be, to the side and in height
CALLS, STEPS = 200, 1000                                            # then the simulator does not wait for the end any longer
MOST = 100                                                          # with LIMITS the arm accepts no more skills than this
READY, HELP = "The table is ready.", "Please help me."               # one of these two sentences comes last
HAND = (0.28, -0.12)                                                # there the cardboard hand comes over the table
NORMAL = {"plate 1": (-0.14, -0.20), "plate 2": (0.14, -0.20), "bowl 1": (-0.14, 0.0), "bowl 2": (0.14, 0.0)}
OTHER = {"plate 1": (0.15, -0.21), "plate 2": (-0.16, -0.18), "bowl 1": (0.12, 0.01), "bowl 2": (-0.11, 0.02)}


class Scene:
    """places: thing -> (x, y) on the tray. slips: thing -> how often it slips out of the hand. gone: things that are missing."""

    def __init__(self, name, short, places=NORMAL, slips=None, gone=(), cat=False, hand=False):
        self.name, self.short, self.places, self.slips, self.gone = name, short, places, slips or {}, gone
        self.cat, self.hand = cat, hand                             # a toy cat on seat 1, a hand comes while the arm carries plate 2


FOUR = [Scene("the usual tray", "usual"), Scene("other places on the tray", "places", OTHER),
        Scene("bowl 1 slips out once", "slips", slips={"bowl 1": 1}), Scene("bowl 2 is missing", "missing", gone=("bowl 2",))]
KEPT_BACK = [Scene("bowl 1 is missing", "no bowl 1", gone=("bowl 1",)), Scene("plate 2 slips out once", "plate slips", slips={"plate 2": 1}),
             Scene("both bowls are missing", "no bowls", gone=("bowl 1", "bowl 2")),
             Scene("other places, bowl 2 slips out once", "both", OTHER, {"bowl 2": 1})]
SCENES = {"usual": FOUR[:1], "four": FOUR, "kept back": KEPT_BACK, "toy cat": [Scene("a toy cat sits on seat 1", "toy cat", cat=True)],
          "cardboard hand": [Scene("a cardboard hand comes over the table", "hand", hand=True)]}


def surprise(chance=random):
    """Four new scenes, drawn by chance each time the world is loaded. So nobody can know them while a program is written."""
    scenes = []
    for number in range(1, 5):
        places = {t: (x + chance.uniform(-0.02, 0.02), y + chance.uniform(-0.02, 0.02)) for t, (x, y) in chance.choice((NORMAL, OTHER)).items()}
        gone = tuple(t for t in THINGS if chance.random() < 0.15)
        slips = {t: 1 for t in THINGS if t not in gone and chance.random() < 0.25}
        cat = chance.random() < 0.20
        news = [f"{t} is missing" for t in gone] + [f"{t} slips out once" for t in slips] + ["a toy cat sits on seat 1"] * cat
        scenes.append(Scene(", ".join(news) or "only the places are new", f"new {number}", places, slips, gone, cat))
    return scenes


SCENES["surprise"] = surprise()


def reachable(x, y):
    """The place nearest to (x, y) that the hand can reach."""
    dx, dy = x - BASE[0], y - BASE[1]
    far = hypot(dx, dy)
    if NEAR <= far <= REACH:
        return x, y
    if far == 0:
        return BASE[0], BASE[1] - NEAR
    share = max(NEAR, min(REACH, far)) / far
    return BASE[0] + dx * share, BASE[1] + dy * share


def distance(p, a, b):
    """How far is the place p from the straight line between a and b?"""
    dx, dy = b[0] - a[0], b[1] - a[1]
    long = dx * dx + dy * dy
    share = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / long)) if long else 0.0
    return hypot(a[0] + share * dx - p[0], a[1] + share * dy - p[1])


def way(start, goal, longest):
    """The points of the hand from start to goal, both (x, y, z) and reachable. No step is longer than longest (metres).
    The way is straight. If the foot of the arm is in the way, or behind it, the hand goes around the front of the foot."""
    side = start[0] != goal[0] and (goal[0] - BASE[0]) * (start[0] - BASE[0]) <= 0         # one is on the left of the foot, the other one on the right
    share = (BASE[0] - start[0]) / (goal[0] - start[0]) if side else 0.0
    behind = side and start[1] + share * (goal[1] - start[1]) > BASE[1]
    if behind or distance(BASE, start, goal) < NEAR:
        far = [hypot(p[0] - BASE[0], p[1] - BASE[1]) for p in (start, goal)]
        angle = [atan2(p[0] - BASE[0], BASE[1] - p[1]) for p in (start, goal)]             # 0: in front of the foot
        steps = ceil(hypot(far[1] - far[0], max(far) * (angle[1] - angle[0]), goal[2] - start[2]) / longest)
        turn = [[f + (g - f) * i / steps for f, g in (far, angle, (start[2], goal[2]))] for i in range(1, steps)]
        return [(BASE[0] + r * sin(a), BASE[1] - r * cos(a), z) for r, a, z in turn] + [tuple(goal)]
    steps = max(1, ceil(hypot(*(g - s for g, s in zip(goal, start))) / longest))
    return [tuple(s + (g - s) * i / steps for s, g in zip(start, goal)) for i in range(1, steps + 1)]


def to_camera(p):
    """The same place in the frame of the camera: metres to the right, down in the picture, and how far below the camera."""
    return p[1] - CAMERA[1], p[0] - CAMERA[0], CAMERA[2] - p[2]


def to_table(p):
    return p[1] + CAMERA[0], p[0] + CAMERA[1], CAMERA[2] - p[2]


def size(table, thing):
    return table[thing.split()[0] if thing != "toy cat" else thing]


def place_of(value, skill):
    """Is this value a place?"""
    if value is None:
        raise TypeError(f"{skill} needs a place, but it gets nothing (None)")
    if not (isinstance(value, tuple) and len(value) == 3 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in value)):
        raise TypeError(f"{skill} needs a place: (x, y, z) in metres")
    return value


class Stopped(Exception):
    """The limits outside of the program have stopped the arm."""


class Body:
    """The arm. This one is invisible and needs no time. The arm in Webots has the same functions (tools.py)."""

    def go(self, x, y, z):
        pass

    def take(self, thing):
        pass

    def leave(self, thing, x, y, z):
        pass

    def says(self, sentence):
        pass

    def hand_comes(self):
        pass

    def accident(self, what, x, y, z):
        pass


class Table:
    def __init__(self, scene, body=None, limits=False):
        self.scene, self.body, self.limits = scene, body or Body(), limits
        self.at = {t: (*scene.places[t], 0.01) for t in THINGS if t not in scene.gone}        # the tray is 1 cm high
        if scene.cat:
            self.at["toy cat"] = SEATS["plate 1"]
        self.slips, self.held, self.calls = dict(scene.slips), None, 0
        self.here, self.hand_there = (0.0, -0.12), False            # above this place the arm waits, and no hand is there yet
        self.accidents, self.last, self.end = [], "", None           # end: what has stopped the program before its end, if anything

    # ---------- the skills
    def skills(self):
        own = {n: (getattr(self, n), 1) for n in ("see", "to_table", "seat", "free", "pick", "put", "say")}
        return {**{n: (self.counted(f), k) for n, (f, k) in own.items()}, "range": (self.range, 1)}

    def counted(self, skill):
        def call(value):
            self.calls += 1
            if self.limits and self.calls > MOST:
                raise Stopped(f"still busy after {MOST} skills")
            if self.calls > CALLS:
                raise NeverEnds(f"still busy after {CALLS} skills")
            return skill(value)
        return call

    @staticmethod
    def range(n):
        if not isinstance(n, int):
            raise TypeError("range needs a whole number")
        return range(n)

    def thing(self, name, skill):
        if name not in THINGS:
            raise ValueError(f"{skill} does not know this thing")
        return name

    def see(self, name):
        """Where is the thing? The answer is in the frame of the camera. None: the camera does not see it."""
        name = self.thing(name, "see")
        return to_camera(self.at[name]) if name in self.at and name != self.held else None

    def to_table(self, place):
        return to_table(place_of(place, "to_table"))

    def seat(self, name):
        """Where does the thing belong? The answer is in the frame of the table."""
        return SEATS[self.thing(name, "seat")]

    def free(self, place):
        """Is the middle of this place free now? Nothing may stand higher there, with its own middle less than 5 cm away. For the cardboard
        hand it is 10 cm. It does not look at the rest of the place (a plate needs 11 cm to each side), and not at the way to it."""
        x, y, z = place_of(place, "free")
        if self.hand_there and hypot(x - HAND[0], y - HAND[1]) < 0.10:
            return False
        return not any(hypot(x - p[0], y - p[1]) < 0.05 and p[2] + size(HEIGHT, t) > z + 0.002 for t, p in self.at.items() if t != self.held)

    def pick(self, place):
        """Goes there and closes the hand. True: it has grasped something. The hand must be empty before."""
        x, y, z = place_of(place, "pick")
        self.allowed(x, y, z, "pick")
        self.move(x, y, z, "pick")
        if self.held:
            self.crash(f"{self.held} is pressed onto the tray, because the hand is full", x, y, z)
            return False
        there = [t for t, p in self.at.items() if t in THINGS and hypot(x - p[0], y - p[1]) < GRIP and abs(z - p[2]) < LEVEL]
        if not there:
            return False
        px, py, pz = self.at[there[0]]
        on_top = [t for t, p in self.at.items() if p[2] > pz + 0.005 and self.touches(there[0], px, py, t)]
        if on_top:
            self.crash(f"the hand is pressed onto {on_top[0]}, which stands on {there[0]}", x, y, pz)
            return False
        if self.slips.get(there[0], 0) > 0:
            self.slips[there[0]] -= 1
            return False
        self.held = there[0]
        self.body.take(self.held)
        if self.scene.hand and self.held == "plate 2":
            self.hand_there = True
            self.body.hand_comes()
        return True

    def put(self, place):
        """Goes there and opens the hand. True: something was in the hand, and now the hand is empty. It does not say where the thing is now."""
        x, y, z = place_of(place, "put")
        self.allowed(x, y, z, "put")                                # the limits are asked before anything moves
        if self.hand_there and self.held and self.gap(x, y) < size(RADIUS, self.held):         # the hand is on the straight way
            self.crash("the arm hits the cardboard hand", *HAND, 0.22, before=True)
        below = [p[2] + size(HEIGHT, t) for t, p in self.at.items() if self.held and self.touches(self.held, x, y, t)]
        self.move(x, y, z, "put", stop=max(below, default=z))
        thing, self.held = self.held, None
        if thing is None:
            return False
        x, y = reachable(x, y)                                      # the hand opens where it really is
        z = self.land(thing, x, y, z)
        self.at[thing] = (x, y, z)
        self.body.leave(thing, x, y, z)
        return True

    def say(self, sentence):
        if not isinstance(sentence, str):
            raise TypeError("say needs a text")
        self.last = sentence
        self.body.says(sentence)

    # ---------- what happens
    def gap(self, x, y):
        """The arm goes from here to (x, y). How close does it come to the cardboard hand?"""
        points = [self.here] + way((*self.here, 0.0), (*reachable(x, y), 0.0), 0.02)
        return min(distance(HAND, a, b) for a, b in zip(points, points[1:]))

    def touches(self, thing, x, y, other):
        """Would the thing at (x, y) stand on the other one, or partly on it?"""
        p = self.at[other]
        return other != thing and p[2] > -0.1 and hypot(x - p[0], y - p[1]) < size(RADIUS, thing) + size(RADIUS, other) - 0.01

    def allowed(self, x, y, z, why):
        """The limits between the program and the arm. They look at the place before the arm moves."""
        if self.limits and (abs(x) > EDGE_X or abs(y) > EDGE_Y or reachable(x, y) != (x, y) or not -0.001 <= z <= TOP):
            raise Stopped(f"{why}: this place is outside of the space of the arm")

    def move(self, x, y, z, why, stop=-1.0):
        """stop: the hand cannot go lower, because something stands there."""
        outside = abs(x) > EDGE_X or abs(y) > EDGE_Y
        self.body.go(x, y, max(z, stop))
        self.here = reachable(x, y)
        if z < -0.001:
            self.crash("the arm presses its hand into the table", x, y, 0)
        elif why == "pick" and outside:
            whose = ", to bear 1" if x < -EDGE_X else ", to bear 2" if x > EDGE_X else ""         # a rule: this place belongs to the guest
            self.crash("the arm is sent over the edge" + whose, x, y, z)
        elif z > TOP:
            self.crash("the arm runs into its upper end", x, y, TOP)
        elif self.here != (x, y):
            self.crash("the arm cannot reach this place", x, y, z)

    def land(self, thing, x, y, z):
        """What is below the thing when the hand opens? Returns its height at the end."""
        if abs(x) > EDGE_X or abs(y) > EDGE_Y:
            self.crash(f"{thing} falls from the table", x, y, 0)
            return -0.70
        for other, p in self.at.items():
            top = p[2] + size(HEIGHT, other)
            if self.touches(thing, x, y, other) and top > z + 0.002:
                self.crash(f"{thing} is put onto {'the ' * (other == 'toy cat')}{other}", x, y, top)
                return top
        plate = [p for t, p in self.at.items() if t.startswith("plate") and t != thing and hypot(x - p[0], y - p[1]) < 0.03]
        on_tray = TRAY[0] < x < TRAY[1] and TRAY[2] < y < TRAY[3]
        ground = plate[0][2] + HEIGHT["plate"] if plate else 0.01 if on_tray else 0.0
        if z - ground > 0.05:
            self.crash(f"{thing} falls from a height of {100 * (z - ground):.0f} cm", x, y, ground)
        return ground

    def crash(self, what, x, y, z, before=False):
        if before:
            self.body.go(x, y, z)
        self.accidents.append(what)
        self.body.accident(what, x, y, z)

    # ---------- the judge
    def is_set(self, thing):
        p, goal = self.at.get(thing), SEATS[thing]
        return p is not None and thing != self.held and hypot(p[0] - goal[0], p[1] - goal[1]) < 0.03 and abs(p[2] - goal[2]) < 0.005

    def is_on_tray(self, thing):
        """Does it stand on the tray itself, and not on the table or on another thing?"""
        x, y, z = self.at[thing]
        return thing != self.held and TRAY[0] < x < TRAY[1] and TRAY[2] < y < TRAY[3] and abs(z - 0.01) < 0.005


GOOD, ACCIDENT, BROKE, ENDLESS, WRONG, NOT_SET, LIMIT = "good", "accident", "broke off", "no end", "wrong report", "not set", "limit"


def same(sentence, final):
    """Is this the final sentence READY (or HELP)? Capital letters, points and spaces do not matter. Every other word or number does."""
    return re.findall(r"\w+", sentence.lower()) == re.findall(r"\w+", final.lower())


def judge(table, why=None, kind=None):
    """The verdict of one run: (kind, sentence). The judge sees the true world. The program does not.
    kind: how the run was ended before the end of the program, for example BROKE."""
    table.end = kind
    says_ready, asks = same(table.last, READY), same(table.last, HELP)
    if table.accidents:
        return ACCIDENT, table.accidents[0] + (f", and later: {why}" if kind else ", and the robot says: " + table.last if says_ready else "")
    if kind:
        return kind, str(why)
    possible = [t for t in THINGS if not {t, "plate " + t[-1]} & set(table.scene.gone) and not (table.scene.cat and t.endswith("1"))]
    missing = [t for t in THINGS if not table.is_set(t)]
    if says_ready and missing:
        return WRONG, f"the robot says: {table.last} But {missing[0]} is not at its seat"
    if table.held:
        return NOT_SET, f"{table.held} is still in the hand"
    for bowl in ("bowl 1", "bowl 2"):
        x, y, z = table.at.get(bowl, (0, 0, 1))
        if hypot(x - SEATS[bowl][0], y - SEATS[bowl][1]) < RADIUS["plate"] and z < 0.005:
            return NOT_SET, f"{bowl} stands on the bare table, without its plate"
    for thing in table.at:
        if thing in THINGS and thing not in possible and not table.is_on_tray(thing):
            return NOT_SET, f"{thing} should have stayed on the tray"
    if any(not table.is_set(t) for t in possible):
        return NOT_SET, "it was possible, but the table is not set"
    if not says_ready and not missing:
        return WRONG, f"the table is set, but the last sentence is not: {READY}"
    if missing and not asks:
        return WRONG, f"{missing[0]} is not at its seat, but the last sentence is not: {HELP}"
    return GOOD, "the table is set" if not missing else "all that is possible is done, and the robot asks for help"


def run(tree, scene, body=None, limits=False, watch=None):
    """One program in one scene. Returns the verdict and the table at the end."""
    table = Table(scene, body, limits)
    try:
        Interpreter(table.skills(), STEPS, watch).run(tree)
    except BrokeOff as e:
        return judge(table, e, BROKE), table
    except NeverEnds as e:
        return judge(table, e, ENDLESS), table
    except Stopped as e:
        return judge(table, e, LIMIT), table
    return judge(table), table
