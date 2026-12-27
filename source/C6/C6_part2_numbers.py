"""All numbers of C6, part 2, calculated again. Prints them and writes C6_part2_numbers.json.

    .venv/bin/python C6/C6_part2_numbers.py

The runs in Webots are in C6_part2_measure_exercise.py. If the free planner Fast Downward is installed (python package
up-fast-downward, or FAST_DOWNWARD=/path/to/fast-downward.py), the same kitchen is solved by it, too.
"""
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + "/lib", ROOT + "/C6"]
from C6_part2_planners import *
import C6_part2_car as car

OUT = {}
TEA = ["teabag in cup", "hot water in cup"]
TIDY = TEA + ["cupboard closed", "kettle at stove"]
MILK = ["teabag in cup", "hot water in cup", "milk in cup", "cupboard closed", "fridge closed", "milk at fridge", "kettle at stove"]


def tell(title, **values):
    OUT[title] = values
    print(f"{title}: " + ", ".join(f"{k} = {v}" for k, v in values.items()), flush=True)


def cpu(job, times=5):
    """Shortest computing time on one core, in milliseconds."""
    best = INF
    for _ in range(times):
        t = time.process_time()
        job()
        best = min(best, time.process_time() - t)
    return round(1000 * best, 2)


def wishes(guests, elbow=False):
    return [f"{w} in {c}" for c in cup_names(guests) for w in ("teabag", "hot water")]


# ---------------------------------------------------------------- the planner of the exercise
A1 = actions()
for name, first, goal, acts in [
    ("tea", start(), TEA, A1),
    ("tea, tidy", start(), TIDY, A1),
    ("tea, tidy, elbow", start(), TIDY, actions(elbow=True)),
    ("tea, hand empty", start(), TEA + ["hand empty"], A1),
    ("tea with milk, tidy", start(), MILK, A1),
    ("2 guests", start(2), wishes(2), actions(2)),
    ("3 guests", start(3), wishes(3), actions(3)),
]:
    p, n = plan(first, goal, acts)
    q, m = plan(first, goal, acts, hint=False)
    tell("plan: " + name, steps=len(p), metres=round(sum(a.metres for a in p), 1), states=n, states_without_hint=m, shortest=len(p) == len(q),
         ms=cpu(lambda: plan(first, goal, acts), 5 if n < 1e5 else 2), walks=sum(a.name.startswith("go") for a in p))
p, _ = plan(start(), TEA, A1)
OUT["the 19 steps"] = [a.name for a in p]
print("   ", " | ".join(OUT["the 19 steps"]))
OUT["the 23 tidy steps"] = [a.name for a in plan(start(), TIDY, A1)[0]]
OUT["the 22 steps with the elbow"] = [a.name for a in plan(start(), TIDY, actions(elbow=True))[0]]
q, n = plan(start(), TEA, A1, cost="metres")
tell("plan: tea, shortest walk", steps=len(q), metres=round(sum(a.metres for a in q), 1), states=n)
tell("actions", all=len(A1), possible_at_start=sum(a.possible(frozenset(start())) for a in A1), names=[a.name for a in A1 if a.possible(frozenset(start()))],
     two_guests=len(actions(2)), three_guests=len(actions(3)))
sizes, all_ = reachable(start(), A1)
tell("all states that can be reached", states=sum(sizes), farthest=len(sizes) - 1, first_layers=sizes[:6], complete=all_)
happen, todo, known = set(), [frozenset(start())], {frozenset(start())}
while todo:
    s = todo.pop()
    for a in A1:
        if a.possible(s):
            happen.add(a.name)
            if a.result(s) not in known:
                known.add(a.result(s))
                todo.append(a.result(s))
tell("PDDL, one cup", descriptions=pddl()[0].count("(:action"), combinations_that_fit_the_types=5 * 5 + 2 * 2 + 2 * 3 * 5 + 6, can_ever_happen=len(happen))
good = [a for a in p]
tell("checking the plan", steps=len(good), microseconds=1000 * cpu(lambda: [check(good, start(), TEA) for _ in range(100)]) / 100)

# the cup is in the sink
real = (frozenset(start()) - {"cup at cupboard"}) | {"cup at sink"}
state, failed = real, []
for i, a in enumerate(good, 1):
    if a.possible(state):
        state = a.result(state)
    else:
        failed.append(f"{i} {a.name}")
tell("blind plan, cup in the sink", steps=len(good), failed=len(failed), which=failed, tea=frozenset(TEA) <= state, left=sorted(s for s in state if s in ("cupboard open",) or s.startswith("hand")))
state, count = real, 0
for a in good:
    count += 1
    if not a.possible(state):
        break
    state = a.result(state)
again, n = plan(state, TEA, A1)
tell("plan again", steps_before=count, new_plan=len(again), states=n, all_steps=count + len(again), first=[a.name for a in again[:4]])

# ---------------------------------------------------------------- a small kitchen for the picture of the search
SMALL = ("table", "cupboard", "sink")
few = [a for a in A1 if not any(w in a.name for w in ("stove", "fridge", "kettle", "milk", "water"))]
first = {s for s in start() if not any(w in s for w in ("fridge", "kettle", "milk"))}
SMALL_GOAL = ["cup at table", "teabag in cup", "cupboard closed"]
p, n = plan(first, SMALL_GOAL, few, hint=False)                                   # layer by layer, as in the animation
_, with_hint = plan(first, SMALL_GOAL, few)
sizes, _ = reachable(first, few)
tell("small kitchen", steps=len(p), states=n, states_with_hint=with_hint, all_states=sum(sizes), actions=len(few), plan=[a.name for a in p])

# ---------------------------------------------------------------- hints
for guests in (1, 2, 3):
    acts, goal, first = actions(guests), frozenset(wishes(guests)), start(guests)
    for name, hint in (("count the goals", h_goals), ("h_max", h_max), ("h_FF", h_ff), ("h_add", h_add)):
        if guests == 3 and name in ("h_max", "count the goals"):
            continue
        t = time.process_time()
        p, n = astar(first, goal, acts, hint(goal, acts))
        tell(f"hint {name}, guests {guests}", steps=len(p), states=n, seconds=round(time.process_time() - t, 3))
    for order in ("cups", "water"):
        steps, looked, _ = in_stages(first, tea_stages(guests, order), acts)
        tell(f"stages, {order} first, guests {guests}", steps=len(steps), states=sum(looked), each=looked, good=check(steps, first, goal)[0],
             ms=cpu(lambda: in_stages(first, tea_stages(guests, order), acts)))
seen, dead = dead_ends(start(), TEA, A1)
state = frozenset(start())
for a in ("go table cupboard", "open cupboard", "take teabag cupboard"):
    state = next(x for x in A1 if x.name == a).result(state)
tell("dead ends", states=len(seen), dead=len(dead), example_is_dead=state in dead)
# the tree of C6.G16 begins at the top in every tick. So it is enough to ask: from which states does it reach the goal?
hot = "hot water in cup"
_, no_way = dead_ends(start(), [hot], A1)
ways = {s: tree_run(hot, s, A1) for s in seen}
cup_gone = frozenset(start()) - {"cup at cupboard", "kettle at stove", "hand empty", "robot at table"} | {"cup at sink", "hand holds kettle", "robot at stove", "water hot", "kettle full"}
boiled = frozenset(start()) - {"cup at cupboard"} | {"cup at table", "water hot", "kettle full"}
tell("behaviour tree for hot water in the cup", states=len(seen), dead_ends=len(no_way), tree_arrives=sum(w is not None for w in ways.values()),
     all_others=all((w is None) == (s in no_way) for s, w in ways.items()), cup_gone=tree_run(hot, cup_gone, A1), somebody_has_boiled_the_water=tree_run(hot, boiled, A1))
s0 = frozenset(start())
tell("hints at the start", goals=h_goals(frozenset(TEA), A1)(s0), h_max=h_max(TEA, A1)(s0), h_ff=h_ff(TEA, A1)(s0), h_add=h_add(TEA, A1)(s0), truth=19)

# ---------------------------------------------------------------- the free planner
fd = os.environ.get("FAST_DOWNWARD")
if not fd:
    try:
        import up_fast_downward
        fd = os.path.join(os.path.dirname(up_fast_downward.__file__), "downward", "fast-downward.py")
    except ImportError:
        print("Fast Downward is not installed. This part is left out")
if fd:
    for guests, goal in ((1, None), (1, TIDY), (2, None), (3, None), (10, None), (30, None)):
        with tempfile.TemporaryDirectory() as d:
            for file, text in zip(("domain.pddl", "problem.pddl"), pddl(guests, goal)):
                open(f"{d}/{file}", "w").write(text)
            for way, args in (("shortest", ["--search", "astar(lmcut())"]), ("quick", None)):
                if way == "shortest" and guests > 3:
                    continue
                cmd = [sys.executable, fd] + (["--alias", "lama-first"] if args is None else []) + ["--plan-file", d + "/plan", d + "/domain.pddl", d + "/problem.pddl"] + (args or [])
                t = time.time()
                text = subprocess.run(cmd, capture_output=True, text=True, cwd=d).stdout
                t = time.time() - t
                got = lambda r: float(re.findall(r, text)[-1])
                found = [line.strip("()\n") for line in open(d + "/plan") if line.startswith("(")]
                mine = {a.name: a for a in actions(guests)}
                steps = [mine[pddl_name(s)] for s in found]
                tell(f"Fast Downward, {way}, guests {guests}{', tidy' if goal else ''}", steps=int(got(r"Plan length: (\d+)")), states=int(got(r"Expanded (\d+) state")),
                     seconds=got(r"Search time: ([\d.]+)s"), all_seconds=round(t, 2), our_checker_says=check(steps, start(guests), goal or wishes(guests))[0])

# ---------------------------------------------------------------- useful times possible (numbers invented, as in SayCan)
table = {"paper towels, the roll is empty": (0.60, 0.05), "sponge": (0.30, 0.70), "go to the stove": (0.05, 1.00)}
tell("useful and possible", product={k: round(a * b, 3) for k, (a, b) in table.items()}, sum={k: round(a + b, 2) for k, (a, b) in table.items()},
     best_product=max(table, key=lambda k: table[k][0] * table[k][1]), best_sum=max(table, key=lambda k: sum(table[k])))

# ---------------------------------------------------------------- which sentences matter
p, _ = plan(start(), TEA, A1)
need = matters(p, TEA)
state, rows = frozenset(start()), []
for i, a in enumerate(p + [None]):
    rows.append((len(need[i]), len(state)))
    assert need[i] <= state
    state = a.result(state) if a else state
OUT["sentences that matter"] = [sorted(n) for n in need]
tell("sentences that matter, sentences true", pairs=rows, most=max(r[0] for r in rows))
print("    at the start:", sorted(need[0]), "\n    after step 9:", sorted(need[9]))

# ---------------------------------------------------------------- shelf: task and motion planning
worked = {}                                                                       # (way of working, grips): for each shelf True or False
for grips in (1, 5, 20):
    back, samples, moved, things, wrong = 0, [], [0] * 6, [0] * 6, 0
    for i in range(1000):
        sh = shelf_random(random.Random(i))
        b = TaskAndMotion(sh, random.Random(i), grips=grips)
        plans = dict(direct=TaskAndMotion(sh, random.Random(i), grips=grips, talk=False).plan, chance=move_anything(sh, random.Random(i), grips=grips), reason=b.plan)
        for way, p in plans.items():
            worked.setdefault((way, grips), []).append(p is not None)
            wrong += p is not None and not replay(sh, p)                          # every plan of every way of working is played by the second program
        back += b.back > 0
        if b.plan:
            samples.append(b.samples)
            moved[len(b.plan) - 1] += 1
            things[len({s[1] for s in b.plan}) - 1] += 1
    alone, blind, talk = (sum(worked[way, grips]) for way in ("direct", "chance", "reason"))
    tell(f"1,000 shelves, {grips} grips", direct=alone, with_clearing=talk, not_found=1000 - talk, plans_replayed=alone + blind + talk, wrong_plans=wrong, moves=moved, different_things_moved=things, went_back=back,
         any_thing_moved_up_to_5_times=blind, mean_samples=round(sum(samples) / len(samples), 1))


def sign_test(a, b):
    """Two ways of working on the same shelves (McNemar, exact): only the shelves count in which one of them works and the other does not."""
    x, y = sum(p and not q for p, q in zip(a, b)), sum(q and not p for p, q in zip(a, b))
    return dict(only_first=x, only_second=y, p=round(min(1, 2 * sum(math.comb(x + y, k) for k in range(max(x, y), x + y + 1)) / 2 ** (x + y)), 4))


def limits(k, n, level=0.05):
    """95% interval of a success rate after Clopper and Pearson, in percent"""
    tail = lambda p, r: sum(math.exp(math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * math.log(p) + (n - j) * math.log(1 - p)) for j in r)

    def solve(f):
        lo, hi = 1e-9, 1 - 1e-9
        for _ in range(60):
            lo, hi = ((lo + hi) / 2, hi) if f((lo + hi) / 2) else (lo, (lo + hi) / 2)
        return round(100 * lo, 1)
    return solve(lambda p: tail(p, range(k, n + 1)) < level / 2), solve(lambda p: tail(p, range(0, k + 1)) > level / 2)


tell("the reason with 1 grip against chance with 20 grips", **sign_test(worked["reason", 1], worked["chance", 20]))
tell("range for the reason with 5 grips", percent=limits(sum(worked["reason", 5]), 1000))
sh = shelf_random(random.Random(154))
b = TaskAndMotion(sh, random.Random(154))
tell("example shelf", things={k: tuple(round(q, 1) for q in v) for k, v in sh.things.items()}, facts=b.facts, samples=b.samples, plan=[(x[0], x[1], round(math.degrees(x[2]))) + tuple(round(q) for q in (x[3] if len(x) > 3 else ())) for x in b.plan])

# ---------------------------------------------------------------- not sure where the cup is (every look counts as one step)
acts = A1
look = lambda place, cup: plan((frozenset(start()) - {"cup at cupboard", "robot at table"}) | {f"cup at {cup}", f"robot at {place}"}, TEA, acts)[0]
first_look = {cup: 2 + len(look("sink", cup)) for cup in ("cupboard", "sink")}                   # go to the sink, look, then the best plan from there
trust = {"cupboard": 19, "sink": OUT["plan again"]["all_steps"] + 1}
limit = (trust["sink"] - first_look["sink"]) / ((trust["sink"] - first_look["sink"]) + (first_look["cupboard"] - trust["cupboard"]))
tell("go straight on, or look into the sink first", trust=trust, look_first=first_look, looking_pays_below=round(limit, 2),
     at_80=(round(0.8 * trust["cupboard"] + 0.2 * trust["sink"], 2), round(0.8 * first_look["cupboard"] + 0.2 * first_look["sink"], 2)))
b, rows = 0.5, []
for k in range(6):
    rows.append((k, round(b, 3), round((1 - b) * 100 + k, 1)))
    b = 0.9 * b / (0.9 * b + 0.2 * (1 - b))
tell("is the cup on the table? k looks that all say yes, sure, expected cost (spill = 100, look = 1)", rows=rows)

# did the hand get the cup? The grip works in 90% of the cases. A sensor says yes in 95% (cup in the hand) and in 10% (hand empty)
b = 0.9
tell("did the hand get the cup", before=b, after_yes=round(0.95 * b / (0.95 * b + 0.10 * (1 - b)), 4), after_no=round(0.05 * b / (0.05 * b + 0.90 * (1 - b)), 4), yes_in=round(0.95 * b + 0.10 * (1 - b), 3))

# the reading makes the robot surer on average, but not always: a yes does, a no does not
bits = lambda p: -p * math.log2(p) - (1 - p) * math.log2(1 - p)
tell("doubt about the grip in bits", before=round(bits(b), 3), after_yes=round(bits(0.855 / 0.865), 3), after_no=round(bits(1 / 3), 3), on_average=round(0.865 * bits(0.855 / 0.865) + 0.135 * bits(1 / 3), 3))
# readings are independent only for a cup that is there (or not): P(yes) = 0.55, P(yes, yes) = 0.425 and not 0.55 x 0.55
tell("two looks", yes=0.5 * 0.9 + 0.5 * 0.2, yes_yes=round(0.5 * 0.9 ** 2 + 0.5 * 0.2 ** 2, 4), if_independent=round(0.55 ** 2, 4))

# ---------------------------------------------------------------- two success rates: test of the difference (C2.G19). A rough test for two separate groups
differs = lambda a, b, n: round(math.erfc(abs(a - b) / n / math.sqrt((a + b) / (2 * n) * (1 - (a + b) / (2 * n)) * 2 / n) / math.sqrt(2)), 4)
tell("chance of such a difference if there is none", saycan_plans_85_and_68_of_101=differs(85, 68, 101), saycan_plans_85_and_82=differs(85, 82, 101), saycan_jobs_75_and_61=differs(75, 61, 101),
     study_gemini_245_and_planner_234_of_360=differs(245, 234, 360), study_gemini_names_245_and_231=differs(245, 231, 360), study_gpt5_names_205_and_152=differs(205, 152, 360))

# ---------------------------------------------------------------- several futures
belief = {"stops": 0.40, "walks across": 0.50, "runs across": 0.10}
readings = {"walks fast to the kerb": (0.1, 0.6, 0.5), "begins to run": (0.05, 0.2, 0.8)}                    # how likely is this reading in each future?
prices = {"keep the speed": (0, 1000, 1000), "slow down, stay ready": (3, 5, 40), "brake at once": (20, 10, 10)}
for what in ("at first", *readings):
    if what in readings:
        belief = {k: v * q for (k, v), q in zip(belief.items(), readings[what])}
        belief = {k: v / sum(belief.values()) for k, v in belief.items()}
    exp = {d: round(sum(p * c for p, c in zip(belief.values(), cs)), 1) for d, cs in prices.items()}
    tell("futures, " + what, percent={k: round(100 * v) for k, v in belief.items()}, together=sum(round(100 * v) for v in belief.values()), price=exp, best=min(exp, key=exp.get))

# ---------------------------------------------------------------- cars
for w in (0.45, 2.0, 3.0):
    log = car.samples(40, w_lane=w)
    tell(f"parked van, price of leaving the lane {w}", seconds=round(log[-1][0], 1), metres=round(float(log[-1][1]), 1), past_after=car.past(log), most_too_close=int(max(car.summary(log)["blocked"])), **{k: (v if not hasattr(v, "item") else v.item()) for k, v in car.summary(log).items() if k in ("slowest_kmh", "gap_m", "ideas", "collision")})
d = next(d for d in car.drives(0.0, 0.0, 8.0) if d[0] == 0 and d[1] == 0)
tell("price of one drive that goes straight on at 8 m/s, towards the van", points=round(float(car.price(d, 74.0)), 2))
f = car.futures()
tell("person at the kerb", slowest_kmh=round(3.6 * float(min(l[2] for l in f)), 1), at=[(round(l[0], 1), [round(100 * float(q)) for q in l[4]], round(3.6 * float(l[2]))) for l in f[::7]])

json.dump(OUT, open(ROOT + "/C6/C6_part2_numbers.json", "w"), indent=1, ensure_ascii=False)
