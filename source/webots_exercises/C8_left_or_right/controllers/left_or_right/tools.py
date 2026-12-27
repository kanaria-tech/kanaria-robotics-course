"""The museum, the best rule, and 10,000 evenings without the simulator. You do not need to change this file."""
from math import atan2, cos, exp, hypot, log, pi, sin
from random import Random

EVENINGS = 10000
MISLED = 0.10                   # NEW_PLACE = False: chance of an evening on which a reflection makes every look of this place wrong
SPEED = 0.9                     # m/s, only for the eye. The bill counts the prices, not the time of the simulation
HALLS = {"north": (4.0, 4.75, -pi / 2), "south": (4.0, 1.25, pi / 2)}          # the robot looks at the wall of the office
SIDES = {"west": (1.30, 3.0), "east": (6.20, 3.0)}                             # these ways are free: no wall, no exhibit
PLACES = (0.0, -0.75, 0.55, -0.35, 0.85)                                       # beside the middle of the hall
EXHIBITS = {"north": (4.2, 5.65), "south": (4.0, 0.3)}
GUARD = 0.55                    # m: the guard stands so far east of the robot. After his answer the robot always drives west, away from him
MOST = 200                      # a rule that never stops looking is stopped here, and the robot asks (or gives up)


def reflection(eye, new_place):
    """NEW_PLACE = False: the chance of an evening on which every look is wrong, and how often a look is right on the other evenings.
    Together the first look of an evening is right with the chance EYE. If EYE is above 0.90, bad evenings are rarer than MISLED."""
    bad = 0.0 if new_place else min(MISLED, 1 - eye)
    return bad, eye / (1 - bad)


def percent(p):
    """0.941 -> 94.1%. Near 0 and 1 it takes more digits: something that is only nearly sure must not look like 100%."""
    rest, digits = 100 * round(min(p, 1 - p), 12), 1
    while rest and round(rest, digits) == 0:
        digits += 1
    return f"{100 * p:.{digits}f}%"


def sure(belief):
    """The same for a belief. It never is 0% or 100%, only the computer rounds it to that after very many equal answers."""
    return percent(belief) if 1e-8 < belief < 1 - 1e-8 else "over 99.99999%" if belief > 0.5 else "under 0.00001%"


# ---------------------------------------------------------------- rules
def steady(rule):
    """Asks the rule only once for each belief and number of looks, and keeps the answer. So the evening in the museum, the 10,000
    evenings and the calculation use the same answers. The 12 digits: 0.2 and 0.20000000000000007 are the same belief."""
    known = {}

    def ask(belief, looks):
        key = (round(belief, 12), looks)
        if key not in known:
            known[key] = rule(*key)
        return known[key]
    ask.goes = getattr(rule, "goes", None)
    return ask


def last_word(action, prices):
    """What the robot really does when it stops looking. After MOST looks it asks. If nobody is there, it gives up."""
    if action not in ("look", "right", "left", "ask", "leave"):
        raise ValueError(f'the rule answered {action!r}. Allowed: "look", "right", "left", "ask", "leave"')
    if action == "look":
        action = "ask"
    return "leave" if action == "ask" and prices["ask"] is None else action


def bill_of(action, wrong, looks, prices):
    return looks * prices["look"] + (prices["wrong"] if wrong else 0) + (prices[action] if action in ("ask", "leave") else 0)


KNOWN = {}


def best_rule(eye, start, prices):
    """The cheapest rule for these prices, if each look can make its own mistake. Only two numbers count: the lead (how many more
    answers "statue" than "vase"?) and the number of looks. It is calculated from the end. After MOST looks the robot must decide.
    One look before: what is cheaper, to decide now, or one more look and then the best that follows? And so on, back to the start."""
    key = (eye, start) + tuple(prices[k] for k in ("look", "wrong", "ask", "leave"))
    if key in KNOWN:
        return KNOWN[key]
    look, wrong, ask, leave = key[2:]
    eye = min(max(eye, 0.0001), 0.9999)
    weight, first = log(eye / (1 - eye)), log(start / (1 - start))          # each answer moves the logarithm of the odds by "weight"
    leads = range(-MOST, MOST + 1)
    odds = [min(700.0, max(-700.0, first + weight * n)) for n in leads]
    north, south = [1 / (1 + exp(-o)) for o in odds], [1 / (1 + exp(o)) for o in odds]
    ends = []
    for n, s in zip(north, south):
        ways = [("right", s * wrong), ("left", n * wrong), ("ask", ask), ("leave", leave)]
        ends.append(min((w for w in ways if w[1] is not None), key=lambda w: w[1]))
    statue = [n * eye + s * (1 - eye) for n, s in zip(north, south)]
    price, plan = [e[1] for e in ends], [[e[0] for e in ends]]
    for _ in range(MOST):
        after, price, todo = price, [e[1] for e in ends], [e[0] for e in ends]
        for i in range(1, 2 * MOST):
            more = look + statue[i] * after[i + 1] + (1 - statue[i]) * after[i - 1]
            if more < price[i] - 1e-9:
                price[i], todo[i] = more, "look"
        plan.append(todo)
    plan.reverse()                                                          # plan[looks][MOST + lead]

    def rule(belief, looks):
        b = min(max(belief, 1e-15), 1 - 1e-15)
        lead = round((log(b / (1 - b)) - first) / weight) if weight else 0
        return plan[min(looks, MOST)][MOST + min(MOST, max(-MOST, lead))]

    def goes(looks):
        """The first beliefs that can happen at which this rule goes to the right and to the left. None: it never goes there."""
        todo = plan[min(looks, MOST)]
        right, left = [north[i] for i in range(1, 2 * MOST) if todo[i] == "right"], [north[i] for i in range(1, 2 * MOST) if todo[i] == "left"]
        return min(right) if right else None, max(left) if left else None
    rule.goes, rule.price = goes, price[MOST]
    KNOWN[key] = rule
    return rule


# ---------------------------------------------------------------- one evening without the simulator
def evening(rule, new_belief, eye, start, new_place, prices, chance):
    """Returns the bill, what the robot did, whether it was wrong, how many looks, and its last belief in its choice (None: it did not choose)."""
    north = chance.random() < start
    bad, good = reflection(eye, new_place)
    right = 0.0 if not new_place and chance.random() < bad else good
    belief, looks = start, 0
    action = rule(belief, looks)
    while action == "look" and looks < MOST:
        statue = north == (chance.random() < right)
        belief, looks = new_belief(belief, "statue" if statue else "vase"), looks + 1
        action = rule(belief, looks)
    action = last_word(action, prices)
    wrong = action in ("right", "left") and (action == "right") != north
    return bill_of(action, wrong, looks, prices), action, wrong, looks, {"right": belief, "left": 1 - belief}.get(action)


def all_evenings(rule, new_belief, eye, start, new_place, prices):
    """The same without chance: follows every possible evening with its probability and adds up. Evenings with the same lead and the
    same number of looks have the same belief, so they are followed together."""
    sums = {"bill": 0.0, "looks": 0.0, "wrong": 0.0, "right": 0.0, "left": 0.0, "ask": 0.0, "leave": 0.0, "says": 0.0}
    for north, p_north in ((True, start), (False, 1 - start)):
        bad, good = reflection(eye, new_place)
        for right, p_right in ((good, 1 - bad), (0.0, bad)):
            statue = right if north else 1 - right                      # chance of the answer "statue"
            now = {0: (p_north * p_right, start)}                      # lead of "statue": its probability and the belief there
            for looks in range(MOST + 1):
                then = {}
                for lead, (p, belief) in now.items():
                    action = rule(belief, looks)
                    if action == "look" and looks < MOST:
                        for d, q, answer in ((1, statue, "statue"), (-1, 1 - statue, "vase")):
                            if p * q > 1e-15:
                                before = then.get(lead + d) or (0.0, new_belief(belief, answer))
                                then[lead + d] = (before[0] + p * q, before[1])
                        continue
                    action = last_word(action, prices)
                    wrong = action in ("right", "left") and (action == "right") != north
                    sums["bill"] += p * bill_of(action, wrong, looks, prices)
                    sums["looks"] += p * looks
                    sums["wrong"] += p * wrong
                    sums[action] += p
                    sums["says"] += p * {"right": belief, "left": 1 - belief}.get(action, 0.0)
                now = then
    return sums


# ---------------------------------------------------------------- the museum in Webots
class Museum:
    """An animation: the program puts the robot from place to place along free ways. There is no motor, no laser, no detection of
    people and no protective stop in it. A real robot needs them."""

    def __init__(self, robot, panel, eye, start, new_place, prices, luck):
        self.robot, self.panel, self.eye, self.start, self.new_place, self.prices = robot, panel, eye, start, new_place, prices
        self.dt = int(robot.getBasicTimeStep())
        self.me = robot.getSelf()
        self.chance = Random(luck)
        self.north = self.chance.random() < start
        self.hall = "north" if self.north else "south"
        bad, good = reflection(eye, new_place)
        self.right = 0.0 if not new_place and self.chance.random() < bad else good
        self.x, self.y, self.angle = HALLS[self.hall]
        self.towers = {h: robot.getFromDef(h.upper() + "_BELIEF") for h in HALLS}
        self.beam, self.guard, self.alarm = (robot.getFromDef(n) for n in ("LOOK", "PERSON", "ALARM"))
        self.looks, self.belief, self.action, self.wrong = 0, start, "", False
        self.right_from = self.left_from = None
        self.place()
        self.step()

    # ---- small helpers
    def step(self, seconds=0.0):
        for _ in range(max(1, round(1000 * seconds / self.dt))):
            if self.robot.step(self.dt) == -1:
                raise SystemExit
            self.panel.show(x=self.x, y=self.y, belief=self.belief, north=sure(self.belief), scale=8.9, height=0.4 + 5.2 * self.belief,
                            right=self.right_from, left=self.left_from, looks=self.looks)

    def place(self):
        self.me.getField("translation").setSFVec3f([self.x, self.y, 0])
        self.me.getField("rotation").setSFRotation([0, 0, 1, self.angle])

    def turn(self, goal):
        while True:
            d = (goal - self.angle + pi) % (2 * pi) - pi
            self.angle += max(-0.16, min(0.16, d))
            self.place()
            self.step()
            if abs(d) < 0.16:
                break

    def go(self, x, y):
        self.turn(atan2(y - self.y, x - self.x))
        way = SPEED * self.dt / 1000
        while hypot(x - self.x, y - self.y) > way:
            self.x += way * cos(self.angle)
            self.y += way * sin(self.angle)
            self.place()
            self.step()
        self.x, self.y = x, y
        self.place()

    def label(self, number, words, y, colour=0xFFFFFF, size=0.09):
        self.robot.setLabel(number, words, 0.02, y, size, colour, 0.0, "Arial")

    # ---- what the robot does
    def look(self):
        """Turn to the exhibit and take a picture. The answer comes from a random number: right with the chance EYE."""
        if self.new_place:
            self.go(HALLS[self.hall][0] + PLACES[self.looks % len(PLACES)], self.y)
        ex, ey = EXHIBITS[self.hall]
        self.turn(atan2(ey - self.y, ex - self.x))
        self.beam.getField("translation").setSFVec3f([0, 0, 0])
        self.step(0.45)
        self.beam.getField("translation").setSFVec3f([0, 0, -5])
        self.looks += 1
        return "statue" if self.north == (self.chance.random() < self.right) else "vase"

    def show(self, rule, belief, looks, answer=""):
        """The two violet towers on the office, and the words in the picture."""
        self.belief = belief
        self.right_from, self.left_from = self.limits(rule, looks)
        for hall, p in (("north", belief), ("south", 1 - belief)):
            self.towers[hall].getField("translation").setSFVec3f([4.0, 3.45 if hall == "north" else 2.55, 0.62 - 0.75 + 0.75 * p])
        self.label(1, f"Belief   north {sure(belief)}   south {sure(1 - belief)}", 0.02)
        self.label(2, f"Look {looks}: {answer}" if answer else "No look yet", 0.09)
        if not looks:
            print(f"The robot stands in the {self.hall} hall, but it does not know this.")
        else:
            print(f"Look {looks}: {answer:6s}  belief in the north hall {sure(belief)}")
        self.step(0.3)

    def limits(self, rule, looks):
        """From which belief on does this rule go to the right, and to the left? Two lines beside the curve on the panel."""
        if rule.goes:
            return rule.goes(looks)
        grid = [1 / (1 + exp(-k / 10)) for k in range(-140, 141)]
        found = []
        try:
            for action, beliefs in (("right", grid), ("left", grid[::-1])):
                k = next((k for k, b in enumerate(beliefs) if rule(b, looks) == action), None)
                if k:                                           # the border lies between two beliefs of the list: halve the gap again and again
                    no, yes = beliefs[k - 1], beliefs[k]
                    for _ in range(40):
                        middle = (no + yes) / 2
                        no, yes = (no, middle) if rule(middle, looks) == action else (middle, yes)
                    found.append(yes)
                else:
                    found.append(None if k is None else beliefs[0])
        except Exception:                                       # noqa: a rule that is not finished yet
            return None, None
        return tuple(found)

    def do(self, action):
        if action == "look":
            print(f"{MOST} looks are enough: the robot stops looking.")
        self.action = action = last_word(action, self.prices)
        if action == "ask":
            self.label(3, "The robot asks the guard", 0.16, 0xF2A93B)
            self.guard.getField("translation").setSFVec3f([self.x + GUARD, self.y, 0])
            self.step(1.5)
            self.label(3, f"The guard: “You are in the {self.hall} hall.”", 0.16, 0xF2A93B)
            self.step(1.0)
        if action == "leave":
            self.label(3, "The robot gives up. The box waits for the morning", 0.16, 0xC9D2DA)
            self.robot.getFromDef("BOX").getField("translation").setSFVec3f([0.42, 0, 0.12])
            self.step(1.5)
            return
        self.turn(HALLS[self.hall][2])                          # back to the wall of the office: right and left are meant from there
        go_right = self.north if action == "ask" else action == "right"
        side = "west" if go_right == self.north else "east"
        x, y = SIDES[side]
        if action != "ask":
            self.label(3, f"Sure enough: it turns {action}", 0.16, 0xF2A93B)
        self.go(x, HALLS[self.hall][1])
        self.go(x, y)
        self.wrong = side == "east"
        if self.wrong:
            self.label(3, "Alarm! This is the east wing", 0.16, 0xFF6A4D)
            for k in range(6):
                self.alarm.getField("intensity").setSFFloat(9.0 if k % 2 == 0 else 0.0)
                self.step(0.25)
        else:
            self.label(3, "The box is in the workshop", 0.16, 0x7BE0A3)
            self.step(0.8)

    # ---- the bill
    def report(self, rule, new_belief, best):
        """This evening, the average of all evenings with the same rule (calculated, and played 10,000 times), and the best rule."""
        prices, action = self.prices, self.action
        bill = bill_of(action, self.wrong, self.looks, prices)
        count = "1 look" if self.looks == 1 else f"{self.looks} looks"
        did = {"right": "right", "left": "left", "ask": "asked", "leave": "gave up"}[action] + (", ALARM" if self.wrong else "")
        print(f"This evening: {count}, then {did}. Bill {bill:.0f} s")
        museum = (rule, new_belief, self.eye, self.start, self.new_place, prices)
        chance = Random(2026)                                   # always the same 10,000 evenings, so that two rules can be compared
        runs = [evening(*museum, chance) for _ in range(EVENINGS)]
        mean = sum(r[0] for r in runs) / EVENINGS
        error = 2 * (sum((r[0] - mean) ** 2 for r in runs) / (EVENINGS - 1) / EVENINGS) ** 0.5
        alarm, asked, left = (percent(sum(k) / EVENINGS) for k in ([r[2] for r in runs], [r[1] == "ask" for r in runs], [r[1] == "leave" for r in runs]))
        print(f"{EVENINGS:,} evenings played with this rule: {mean:.1f} s on average (plus or minus {error:.1f}), {sum(r[3] for r in runs) / EVENINGS:.1f} looks,"
              f" alarm on {alarm}, asked on {asked}, gave up on {left}")
        s = all_evenings(*museum)
        went = s["right"] + s["left"]
        print(f"Calculated, without chance: {s['bill']:.1f} s with this rule, {best.price:.1f} s with the best rule for independent looks")
        print(f"  {s['looks']:.1f} looks on average, alarm on {percent(s['wrong'])}, asks on {percent(s['ask'])}, gives up on {percent(s['leave'])}")
        if went > 1e-12:
            print(f"  When it goes, it says it is {sure(s['says'] / went)} sure, and it is right in {percent(1 - s['wrong'] / went)}")
        self.step()
        return {"evening": f"{count}, {did}", "bill": bill, "exact": s["bill"], "played": f"{mean:.1f} ± {error:.1f}", "looks": s["looks"],
                "alarm": percent(s["wrong"]), "asked": percent(s["ask"] + s["leave"]), "says": sure(s["says"] / went) if went > 1e-12 else None,
                "correct": percent(1 - s["wrong"] / went) if went > 1e-12 else None, "best": best.price}
