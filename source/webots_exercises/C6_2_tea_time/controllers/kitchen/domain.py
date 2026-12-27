"""The kitchen: places, things, and what the robot can do. This is the knowledge of the planner."""
from math import dist
from planner import Action

PLACES = {"table": (2.2, 0.9), "cupboard": (0.6, 0.6), "sink": (0.6, 2.0), "stove": (2.0, 2.7), "fridge": (3.7, 2.4)}   # metres
DOORS = ("cupboard", "fridge")


def cup_names(guests):
    return ["cup"] if guests == 1 else [f"cup{i + 1}" for i in range(guests)]


def start(guests=1):
    """Everything that is true in the beginning."""
    cups = cup_names(guests)
    return ({"robot at table", "hand empty", "cupboard closed", "fridge closed", "kettle at stove", "milk at fridge", "teabags at cupboard"}
            | {f"{c} at cupboard" for c in cups})


def actions(guests=1, elbow=False):
    """All actions that make sense in this kitchen. elbow: the robot can close a door with a full hand."""
    cups = cup_names(guests)
    out = []
    for a in PLACES:
        for b in PLACES:
            if a != b:
                out.append(Action(f"go {a} {b}", [f"robot at {a}"], [f"robot at {b}"], [f"robot at {a}"], dist(PLACES[a], PLACES[b])))
    for d in DOORS:
        out.append(Action(f"open {d}", [f"robot at {d}", f"{d} closed", "hand empty"], [f"{d} open"], [f"{d} closed"]))
        out.append(Action(f"close {d}", [f"robot at {d}", f"{d} open"] + ([] if elbow else ["hand empty"]), [f"{d} closed"], [f"{d} open"]))
    for t in cups + ["kettle", "milk"]:
        for p in PLACES:
            if t.startswith("cup") and p in ("stove", "fridge") or t == "kettle" and p in DOORS or t == "milk" and p in ("sink", "stove", "cupboard"):
                continue
            door = [f"{p} open"] if p in DOORS else []
            out.append(Action(f"take {t} {p}", [f"robot at {p}", f"{t} at {p}", "hand empty"] + door, [f"hand holds {t}"], [f"{t} at {p}", "hand empty"]))
            out.append(Action(f"put {t} {p}", [f"robot at {p}", f"hand holds {t}"] + door, [f"{t} at {p}", "hand empty"], [f"hand holds {t}"]))
    out.append(Action("take teabag cupboard", ["robot at cupboard", "teabags at cupboard", "cupboard open", "hand empty"], ["hand holds teabag"], ["hand empty"]))
    out.append(Action("fill kettle", ["robot at sink", "hand holds kettle"], ["kettle full"]))
    out.append(Action("boil kettle", ["robot at stove", "kettle at stove", "kettle full"], ["water hot"]))
    for c in cups:
        out.append(Action(f"drop teabag {c}", ["robot at table", f"{c} at table", "hand holds teabag"], [f"teabag in {c}", "hand empty"], ["hand holds teabag"]))
        out.append(Action(f"pour water {c}", ["robot at table", f"{c} at table", "hand holds kettle", "water hot"], [f"hot water in {c}"]))
        out.append(Action(f"pour milk {c}", ["robot at table", f"{c} at table", "hand holds milk", f"hot water in {c}"], [f"milk in {c}"]))
    return out


def read_plan(file, guests=1, elbow=False):
    """Reads a plan from a text file, one action in each line, for example: go table cupboard. What stands behind # is ignored."""
    known, steps = {a.name: a for a in actions(guests, elbow)}, []
    for line in open(file, encoding="utf-8-sig", errors="replace"):
        words = line.split("#")[0].strip(" \n\t.`*").lower().lstrip("0123456789.)- ").split()
        name = " ".join(words)
        if name:
            steps.append(known.get(name) or Action(name, ["the robot knows this action"], []))
    return steps
