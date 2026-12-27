"""Planners for C6, part 2, that are not in the exercise. They work with the actions of the exercise C6_2_tea_time.

heuristics : four hints for the same A* search          stages : a recipe with stages, each stage is a small search
matters    : which sentences must still be true          pddl   : the kitchen in the language PDDL
tree_tick  : a behaviour tree, built backwards from the goal
shelf      : task and motion planning with samples, in a shelf seen from above
"""
import heapq
import math
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + "/webots_exercises/C6_2_tea_time/controllers/kitchen"]
from domain import PLACES, actions, cup_names, start
from planner import Action, check, plan

INF = 1e9


# ------------------------------------------------------------------ hints: how far is it at least, if nothing is ever removed?
def relaxed(state, acts, combine):
    """Price of every sentence if actions remove nothing. combine = max or sum over the needs of an action."""
    price, by, todo = {f: 0 for f in state}, {}, True
    while todo:
        todo = False
        for a in acts:
            if all(n in price for n in a.needs):
                p = 1 + combine([price[n] for n in a.needs] or [0])
                for f in a.adds:
                    if p < price.get(f, INF):
                        price[f], by[f], todo = p, a, True
    return price, by


def h_goals(goal, acts):
    return lambda s: len(goal - s)


def h_max(goal, acts):
    return lambda s: max(relaxed(s, acts, max)[0].get(g, INF) for g in goal)


def h_add(goal, acts):
    return lambda s: sum(relaxed(s, acts, sum)[0].get(g, INF) for g in goal)


def h_ff(goal, acts):
    """Number of different actions in a plan that ignores what is removed (the idea of the planner FF, with the prices of h_add)."""
    def h(s):
        price, by = relaxed(s, acts, sum)
        if any(g not in price for g in goal):
            return INF
        used, open_, seen = set(), list(goal), set()
        while open_:
            f = open_.pop()
            if f in by and f not in seen:
                seen.add(f)
                used.add(by[f])
                open_ += by[f].needs
        return len(used)
    return h


def astar(first, goal, acts, hint, weight=1, limit=10**9):
    """As in planner.py, but with any hint. weight > 1: trust the hint more, and the plan may be longer than necessary."""
    first, goal, n = frozenset(first), frozenset(goal), 0
    know = {}
    guess = lambda s: know.setdefault(s, hint(s)) if s not in know else know[s]
    queue, best, before, done = [(weight * guess(first), 0, first)], {first: 0}, {first: None}, set()
    while queue:
        _, _, s = heapq.heappop(queue)
        if s in done:
            continue
        done.add(s)
        if goal <= s:
            steps = []
            while before[s]:
                s, a = before[s]
                steps.append(a)
            return steps[::-1], len(done)
        if len(done) >= limit:
            return None, len(done)
        for a in acts:
            if a.possible(s):
                t, g = a.result(s), best[s] + 1
                if g < best.get(t, INF):
                    best[t], before[t] = g, (s, a)
                    if guess(t) < INF:
                        n += 1
                        heapq.heappush(queue, (g + weight * guess(t), n, t))
    return None, len(done)


def reachable(first, acts, limit=10**7):
    """All states that the robot could ever reach, layer by layer. Returns the size of every layer."""
    seen, layer, sizes = {frozenset(first)}, [frozenset(first)], [1]
    while layer:
        new = []
        for s in layer:
            for a in acts:
                if a.possible(s):
                    t = a.result(s)
                    if t not in seen:
                        seen.add(t)
                        new.append(t)
        layer = new
        if new:
            sizes.append(len(new))
        if len(seen) > limit:
            return sizes, False
    return sizes, True


# ------------------------------------------------------------------ stages
def in_stages(first, stages, acts):
    state, steps, looked = frozenset(first), [], []
    for goal in stages:
        p, n = plan(state, goal, acts)
        good, state = check(p, state, goal)
        assert good
        steps += p
        looked.append(n)
    return steps, looked, state


def tea_stages(guests, first="cups"):
    """The recipe of a person: a cup with a teabag for each guest, hot water, pour. first: what comes first, "cups" or "water"."""
    cups = cup_names(guests)
    water = [["water hot", "kettle at stove", "hand empty"]]
    ready = [[f"{c} at table", f"teabag in {c}"] for c in cups]
    return (water + ready if first == "water" else ready + water) + [[f"hot water in {c}" for c in cups]]


def dead_ends(first, goal, acts):
    """States that can be reached, but from which the goal cannot be reached any more. Returns (all states, dead ends as a set)."""
    seen, todo, before = {frozenset(first)}, [frozenset(first)], {}
    while todo:
        s = todo.pop()
        for a in acts:
            if a.possible(s):
                t = a.result(s)
                before.setdefault(t, []).append(s)
                if t not in seen:
                    seen.add(t)
                    todo.append(t)
    alive = [s for s in seen if frozenset(goal) <= s]
    good = set(alive)
    while alive:
        for s in before.get(alive.pop(), []):
            if s not in good:
                good.add(s)
                alive.append(s)
    return seen, seen - good


# ------------------------------------------------------------------ which sentences does the rest of the plan need?
def matters(steps, goal):
    """For every moment of the plan: the sentences that must be true now, so that the rest works. Calculated from the end."""
    need, out = frozenset(goal), []
    out.append(need)
    for a in reversed(steps):
        need = (need - a.adds) | a.needs
        out.append(need)
    return out[::-1]


# ------------------------------------------------------------------ a behaviour tree, built backwards from the goal
ORDER = ("cup at", "water hot", "kettle full", "kettle at", "hand", "cupboard", "fridge", "robot at")      # of the questions: the place of the robot is the last one


def tree_tick(sentence, state, acts, asked=()):
    """One tick of the tree Fallback(is it true?, ReactiveSequence(the needed sentences of an action, the action), the same for other actions).
    No node remembers anything: every tick begins at the top. Returns None if the sentence is true, the next action, or "stuck"."""
    if sentence in state:
        return None                                                      # the question is answered with yes
    if sentence in asked:
        return "stuck"                                                   # to make it true, it would have to be true already
    here = next(s for s in state if s.startswith("robot at "))
    able = [a for a in acts if sentence in a.adds and (here in a.needs or not a.name.startswith("go "))]
    able.sort(key=lambda a: (sum(n not in state for n in a.needs if not n.startswith("robot at ")), here not in a.needs))      # first what fits best now
    for act in able:
        for need in sorted(act.needs, key=lambda n: next((i for i, w in enumerate(ORDER) if n.startswith(w)), 0)):
            answer = tree_tick(need, state, acts, asked + (sentence,))
            if answer is not None:
                break                                                    # ReactiveSequence: this child is not ready, the ones to its right are not asked
        else:
            return act
        if answer != "stuck":
            return answer
    return "stuck"


def tree_run(sentence, state, acts, limit=60):
    """Ticks the tree until the sentence is true. Returns the names of the actions, or None if the tree does not get there."""
    steps = []
    while sentence not in state:
        act = tree_tick(sentence, state, acts)
        if act == "stuck" or len(steps) >= limit:
            return None
        assert act.possible(state)
        state = act.result(state)
        steps.append(act.name)
    return steps


# ------------------------------------------------------------------ PDDL
def pddl(guests=1, goal=None, elbow=False):
    """The same kitchen as text in PDDL. Sentences become (at cup table), (hand-empty) and so on."""
    cups, extra = cup_names(guests), "" if elbow else " (hand-empty)"
    dom = f"""(define (domain tea-kitchen)
  (:requirements :strips :typing :equality :negative-preconditions :action-costs)
  (:types place thing - object  door - place  cup - thing)
  (:constants table sink stove - place  cupboard fridge - door  kettle milk - thing)
  (:predicates (robot-at ?p - place) (at ?t - thing ?p - place) (may-stand ?t - thing ?p - place) (hand-empty) (holds ?t - thing)
               (closed ?d - door) (open ?d - door) (reachable ?p - place) (holds-teabag) (kettle-full) (water-hot)
               (teabag-in ?c - cup) (hot-water-in ?c - cup) (milk-in ?c - cup))
  (:functions (total-cost) - number)
  (:action go :parameters (?a ?b - place)
    :precondition (and (robot-at ?a) (not (= ?a ?b)))
    :effect (and (robot-at ?b) (not (robot-at ?a)) (increase (total-cost) 1)))
  (:action open-door :parameters (?d - door)
    :precondition (and (robot-at ?d) (closed ?d) (hand-empty))
    :effect (and (open ?d) (reachable ?d) (not (closed ?d)) (increase (total-cost) 1)))
  (:action close-door :parameters (?d - door)
    :precondition (and (robot-at ?d) (open ?d){extra})
    :effect (and (closed ?d) (not (open ?d)) (not (reachable ?d)) (increase (total-cost) 1)))
  (:action take :parameters (?t - thing ?p - place)
    :precondition (and (robot-at ?p) (at ?t ?p) (reachable ?p) (hand-empty))
    :effect (and (holds ?t) (not (at ?t ?p)) (not (hand-empty)) (increase (total-cost) 1)))
  (:action put :parameters (?t - thing ?p - place)
    :precondition (and (robot-at ?p) (holds ?t) (reachable ?p) (may-stand ?t ?p))
    :effect (and (at ?t ?p) (hand-empty) (not (holds ?t)) (increase (total-cost) 1)))
  (:action take-teabag :parameters ()
    :precondition (and (robot-at cupboard) (open cupboard) (hand-empty))
    :effect (and (holds-teabag) (not (hand-empty)) (increase (total-cost) 1)))
  (:action drop-teabag :parameters (?c - cup)
    :precondition (and (robot-at table) (at ?c table) (holds-teabag))
    :effect (and (teabag-in ?c) (hand-empty) (not (holds-teabag)) (increase (total-cost) 1)))
  (:action fill-kettle :parameters ()
    :precondition (and (robot-at sink) (holds kettle))
    :effect (and (kettle-full) (increase (total-cost) 1)))
  (:action boil-kettle :parameters ()
    :precondition (and (robot-at stove) (at kettle stove) (kettle-full))
    :effect (and (water-hot) (increase (total-cost) 1)))
  (:action pour-water :parameters (?c - cup)
    :precondition (and (robot-at table) (at ?c table) (holds kettle) (water-hot))
    :effect (and (hot-water-in ?c) (increase (total-cost) 1)))
  (:action pour-milk :parameters (?c - cup)
    :precondition (and (robot-at table) (at ?c table) (holds milk) (hot-water-in ?c))
    :effect (and (milk-in ?c) (increase (total-cost) 1))))
"""
    stand = [f"(may-stand {c} {p})" for c in cups for p in ("table", "cupboard", "sink")]
    stand += [f"(may-stand kettle {p})" for p in ("table", "sink", "stove")] + [f"(may-stand milk {p})" for p in ("table", "fridge")]
    want = [f"{w} in {c}" for c in cups for w in ("teabag", "hot water")] if goal is None else goal      # an empty goal stays empty
    prob = f"""(define (problem tea-for-{guests})
  (:domain tea-kitchen)
  (:objects {' '.join(cups)} - cup)
  (:init (robot-at table) (hand-empty) (closed cupboard) (closed fridge) (reachable table) (reachable sink) (reachable stove)
         (at kettle stove) (at milk fridge) {' '.join(f'(at {c} cupboard)' for c in cups)}
         {' '.join(stand)}
         (= (total-cost) 0))
  (:goal (and {' '.join(pddl_fact(g) for g in want)}))
  (:metric minimize (total-cost)))
"""
    return dom, prob


def pddl_fact(sentence):
    """A sentence of our kitchen in PDDL: "cup at table" -> (at cup table), "hot water in cup" -> (hot-water-in cup), "hand empty" -> (hand-empty)."""
    for word in (" at ", " in "):
        if word in sentence:
            a, b = sentence.split(word)
            return f"(robot-at {b})" if a == "robot" else f"(at {a} {b})" if word == " at " else f"({a.replace(' ', '-')}-in {b})"
    a, b = sentence.rsplit(" ", 1)
    if a == "hand holds":
        return "(holds-teabag)" if b == "teabag" else f"(holds {b})"
    return f"({b} {a})" if b in ("open", "closed") else f"({sentence.replace(' ', '-')})"


def pddl_name(step):
    """The name of a step in a PDDL plan, for example "take cup cupboard" or "pour-water cup", as our program calls it."""
    word, *rest = step.split()
    short = {"open-door": "open", "close-door": "close", "take-teabag": "take teabag cupboard", "drop-teabag": "drop teabag", "fill-kettle": "fill kettle",
             "boil-kettle": "boil kettle", "pour-water": "pour water", "pour-milk": "pour milk"}
    return " ".join([short.get(word, word), *rest])


# ------------------------------------------------------------------ task and motion planning in a shelf, seen from above
class Shelf:
    """A shelf 60 cm wide and 30 cm deep, open at the front (y = 0). Things are circles. A hand 9 cm wide comes in on a straight
    line from the front and pulls the thing out on the same line, until hand and thing have left the shelf completely. A grip is
    one angle. All lengths in centimetres."""

    WIDE, DEEP, HAND = 60.0, 30.0, 9.0

    def __init__(self, things):
        self.things = dict(things)               # name: (x, y, radius)

    def touches(self, name, angle, things=None):
        """What does the hand (or the thing in it) touch on its complete way, from this angle? "wall": a wall, or a front corner of the shelf."""
        things = things or self.things
        x, y, r = things[name]
        half = max(self.HAND / 2, r)
        dx, dy, length = math.sin(angle), -math.cos(angle), (y + half) / math.cos(angle)     # until it is completely outside

        def distance(a, b):
            """from the point (a, b) to the way of the middle of the hand"""
            along = max(0.0, min(length, (a - x) * dx + (b - y) * dy))
            return math.hypot(a - x - dx * along, b - y - dy * along)

        front = x + y * math.tan(angle)                                        # here the middle of the hand passes the opening
        inside = half <= min(x, front) and max(x, front) <= self.WIDE - half and y + half <= self.DEEP
        corners = min(distance(0, 0), distance(self.WIDE, 0)) >= half          # the side walls end here. A slanted way comes nearest to them outside
        out = [] if inside and corners else ["wall"]
        return out + [n for n, (a, b, q) in things.items() if n != name and distance(a, b) < q + half]

    def fits(self, name, place, things=None):
        """Does the thing stand free at this place?"""
        r = self.things[name][2]
        return all(math.hypot(place[0] - a, place[1] - b) > r + q + 0.5 for n, (a, b, q) in (things or self.things).items() if n != name)


def shelf_random(rng, number=5):
    """The cup stands in the back row, other things somewhere else."""
    things = {"cup": (rng.uniform(12, 48), rng.uniform(20, 25), 4.0)}
    while len(things) < number:
        r = rng.choice([3.5, 4.5, 5.5])
        x, y = rng.uniform(r, 60 - r), rng.uniform(r, 30 - r)
        if all(math.hypot(x - a, y - b) > r + q + 0.5 for a, b, q in things.values()):
            things["ABCDEFGH"[len(things) - 1]] = (x, y, r)
    return Shelf(things)


class TaskAndMotion:
    """Take the cup out of the shelf. The task planner knows sentences ("B is in the way of cup"), the geometry samples grips and places.
    talk=False: the geometry only says no, and nobody tells the task planner why."""

    def __init__(self, shelf, rng, grips=20, places=60, talk=True, depth=3):
        self.shelf, self.rng, self.grips, self.places, self.talk, self.depth = Shelf(shelf.things), rng, grips, places, talk, depth
        self.steps, self.samples, self.back, self.facts, self.log = [], 0, 0, [], []
        angle = self.reach("cup", [])
        self.plan = None if angle is None else self.steps + [("take", "cup", angle)]

    def reach(self, name, promised):
        """Finds an angle from which the thing can be taken. Moves other things away if necessary. promised: (thing, angle) that must stay free."""
        tries = []
        for k in range(self.grips):
            angle = 0.0 if k == 0 else self.rng.uniform(-math.radians(50), math.radians(50))
            self.samples += 1
            hit = self.shelf.touches(name, angle)
            tries.append((len(hit), k, angle, hit))
            if not hit:
                break
        self.log.append((name, [(a, h) for _, _, a, h in tries], dict(self.shelf.things)))
        busy = {n for n, _ in promised} | {name, "wall"}
        for number, _, angle, hit in sorted(tries):
            if number == 0:
                return angle
            if not self.talk or busy & set(hit) or len(promised) >= self.depth:
                continue
            before, steps = dict(self.shelf.things), list(self.steps)
            if all(self.clear(b, promised + [(name, angle)]) for b in hit) and not self.shelf.touches(name, angle):
                return angle
            self.shelf.things, self.steps = before, steps                # that was no good: go back
            self.back += 1
        return None

    def clear(self, name, promised):
        """Puts a thing that is in the way of promised[-1] somewhere else."""
        self.facts.append(f"{name} is in the way of {promised[-1][0]}")
        grip = self.reach(name, promised)
        if grip is None:
            return False
        r = self.shelf.things[name][2]
        for _ in range(self.places):
            self.samples += 1
            new = (self.rng.uniform(r, Shelf.WIDE - r), self.rng.uniform(r, Shelf.DEEP - r), r)
            if self.shelf.fits(name, new):
                trial = dict(self.shelf.things, **{name: new})
                blocks = any(name in self.shelf.touches(t, a, trial) for t, a in promised)
                if not blocks and not self.shelf.touches(name, grip, trial):  # the hand can put it down from the same angle
                    self.shelf.things = trial
                    self.steps.append(("move", name, grip, new[:2]))
                    return True
        return False


def replay(shelf, plan):
    """An independent look at a finished plan, with other geometry than in touches(): the hand and the thing in it are a disc that moves in steps
    of 1 mm until it is completely in front of the shelf. At every step the distances to all other things, to the three walls and to the two
    front corners are measured."""
    now = dict(shelf.things)

    def way_is_free(name, angle):
        x, y, r = now[name]
        half = max(Shelf.HAND / 2, r)
        while y > -half:
            if y >= 0 and (x < half - 1e-6 or x > Shelf.WIDE - half + 1e-6 or y > Shelf.DEEP - half + 1e-6):
                return False
            if y < 0 and min(x * x, (Shelf.WIDE - x) ** 2) + y * y < (half - 1e-6) ** 2:
                return False
            if any((a - x) ** 2 + (b - y) ** 2 < (q + half - 0.01) ** 2 for n, (a, b, q) in now.items() if n != name):
                return False
            x, y = x + 0.1 * math.sin(angle), y - 0.1 * math.cos(angle)
        return True

    for what, name, angle, *place in plan:
        if not way_is_free(name, angle):
            return False
        if what == "move":
            now[name] = (*place[0], now[name][2])
            if not way_is_free(name, angle):
                return False
    return plan[-1][:2] == ("take", "cup")


def move_anything(shelf, rng, grips=20, places=60, moves=5):
    """For comparison: the geometry only says "no way to the cup". The robot moves some other thing, chosen by chance, and tries again.
    Returns the plan, or None."""
    now, steps = Shelf(shelf.things), []
    angles = lambda: [0.0] + [rng.uniform(-math.radians(50), math.radians(50)) for _ in range(grips - 1)]
    for moved in range(moves + 1):
        free = next((a for a in angles() if not now.touches("cup", a)), None)
        if free is not None:
            return steps + [("take", "cup", free)]
        others = [n for n in now.things if n != "cup"]
        rng.shuffle(others)
        for name in others:
            grip = next((a for a in angles() if not now.touches(name, a)), None)
            if grip is None:
                continue
            r = now.things[name][2]
            for _ in range(places):
                new = (rng.uniform(r, Shelf.WIDE - r), rng.uniform(r, Shelf.DEEP - r), r)
                if now.fits(name, new) and not now.touches(name, grip, dict(now.things, **{name: new})):
                    now.things[name] = new
                    steps.append(("move", name, grip, new[:2]))
                    break
            else:
                continue
            break
        else:
            return None                                                  # nothing can be moved
    return None
