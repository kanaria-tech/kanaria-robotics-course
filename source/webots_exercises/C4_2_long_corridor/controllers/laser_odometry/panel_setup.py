"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Switch, Track, Value, box, line
from tools import BUILDING, PILLAR_WALLS

MAP = "The building from above. At the end: the map of the cart"
AS_BEFORE = "same as before"

panel = Panel(
    lecture="C4, part 2",
    title="The long corridor",
    text="A cart drives from the left room through a smooth corridor of 12 m into the right room. It has **no wheel sensors**. It compares laser "
         "scans to find out how far it has moved: pair the points, move the scan, repeat. How long will the corridor be on its map?",
    delivered={"REFERENCE": "last scan", "GUESS": "none", "MAX_DIST": 0.6, "EVERY": 1, "PILLARS": False, "ROUNDS": 20, "SEED": 2},
    parameters=[
        Choice("REFERENCE", "Compare the scan with", {"last scan": "the last scan", "map": "a map of all scans so far"},
               help="The map keeps selected points: at most 12 in a square of 20 cm."),
        Choice("GUESS", "First guess for the movement", {"none": "none: I did not move", AS_BEFORE: "same as before", "wheels": "wheels"},
               help="ICP starts here and then moves the scan. The wheel sensors are made up by the program."),
        Number("MAX_DIST", "Largest gap of a pair", 0.05, 3.0, step=0.05, unit="m", help="Points that are farther apart are no pair."),
        Number("EVERY", "Use every ... scan", 1, 8, step=1, help="1: a scan after every 0.4 s of driving. 4: only after 1.6 s."),
        Switch("PILLARS", "Pillars in the corridor", help="Five pillars, 25 cm long and 18 cm deep."),
        Number("ROUNDS", "Repeat “pair and move”", 0, 40, step=1, unit="times", help="0: the laser corrects nothing, the first guess is the result."),
        Number("SEED", "Random numbers", 1, 1000, step=1, help="Another number: other random errors of laser and wheels."),
    ],
    experiments=[
        Experiment("As delivered", "The corridor is 12 m long. How long will it be on the map of the cart?", {},
                   answers=["Shorter than 6 m", "Between 6 and 11 m", "About 12 m", "Longer than 13 m"],
                   look="the two curves in the plot, while the cart is in the corridor.",
                   after="The console prints the average gap of the pairs in the corridor and in the rooms. Does ICP notice that something is wrong?"),
        Experiment("Same as before", "The cart now guesses: I move as in the step before. In the middle of the corridor it drives slower. What happens?",
                   {"GUESS": AS_BEFORE},
                   answers=["The corridor is still too short", "Now it is right", "Now it is too long"],
                   look="the calculated place between x = 10 m and x = 13 m. The cart drives slower there, as if a cleaner were at work.",
                   after="Which sensor would tell the cart that it has become slower?"),
        Experiment("Pillars", "Five pillars stand at the walls of the corridor. They are only 18 cm deep. Is that enough?",
                   {"GUESS": AS_BEFORE, "PILLARS": True},
                   answers=["Yes, the corridor is right now", "It gets better", "No difference"],
                   after="How many of the 240 beams hit a pillar, and how many hit the smooth walls?"),
        Experiment("A memory", "The scan is compared with a map: selected points of all scans so far, not only of the last one. Is that better?",
                   {"GUESS": AS_BEFORE, "PILLARS": True, "REFERENCE": "map"},
                   answers=["Better", "The same", "Worse"],
                   after="With the last scan, the small errors of all steps add up. Why does a pillar in the map stop this?"),
        Experiment("Fewer scans", "Only one scan in 1.6 seconds. What happens?",
                   {"GUESS": AS_BEFORE, "PILLARS": True, "REFERENCE": "map", "EVERY": 4},
                   answers=["No difference", "The path gets worse", "The cart is lost already in the first room"],
                   look="where the calculated way leaves the true one.",
                   after="How far does the cart drive between two scans? Compare this with the largest gap of a pair."),
        Experiment("Wheels", "Wheel sensors give the first guess. In the second run the laser corrects nothing. Who measures the corridor better?",
                   [("Wheels and laser", {"GUESS": "wheels"}), ("Wheels alone", {"GUESS": "wheels", "ROUNDS": 0})],
                   answers=["Wheels and laser", "Wheels alone", "Both the same"],
                   after="Compare also the error at the last scan and the absolute error (ATE) of the second run. Why are they so different?"),
    ],
    live=[Value("x", "True place (x)", "m", 1), Value("px", "Calculated place (x)", "m", 1), Value("gap", "Average gap of the pairs", "cm", 1)],
    plots=[
        Map(MAP, x=(-1.0, 26.0), y=(-1.4, 7.4), tracks=[Track("x", "y", "Truth", "sense"), Track("px", "py", "Calculated by the cart", "act")]),
        Plot("Place x along the building (dotted: the corridor)", [Line("x", "true", "sense"), Line("px", "calculated", "act")], unit="m",
             marks=[(5, ""), (17, "")]),
    ],
    results=[Value("corridor", "Corridor on the map", "m", 2), Value("end", "Error at the last scan", "m", 2),
             Value("ate", "Absolute error (ATE)", "m", 2), Value("rpe", "Relative error (RPE)", "%", 0),
             Value("inside", "Gap of the pairs in the corridor", "cm", 1)],
)


def building(pillars):
    return [line(wall, "grey", 1.5) for wall in BUILDING + (PILLAR_WALLS if pillars else [])]


def draw_building(pillars):
    panel.draw(MAP, building(pillars))


def draw_points(points, pillars, side=0.05):
    """At the end: the map of the cart, as squares of 5 cm. Neighbours in a row become one box."""
    squares = {(int(x // side), int(y // side)) for x, y in points}
    drawing = building(pillars)
    for i, j in sorted(squares):
        if (i - 1, j) not in squares:
            n = 1
            while (i + n, j) in squares:
                n += 1
            drawing.append(box(round((i + n / 2) * side, 3), round((j + 0.5) * side, 3), round(n * side, 3), side, "ink"))
    panel.draw(MAP, drawing)
