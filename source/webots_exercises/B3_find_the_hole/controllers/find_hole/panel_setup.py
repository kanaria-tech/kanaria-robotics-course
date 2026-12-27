"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Number, Panel, Plot, Track, Value, circle, text

SPIRAL = {"PATTERN": "spiral"}
CROOKED, BAD_CAMERA = {**SPIRAL, "TILT": 4.0}, {**SPIRAL, "CAMERA_ERROR": 4.0}
MAP = "The search from above"

panel = Panel(
    lecture="B3",
    title="Find the hole",
    text="A hand puts a pin of 20 mm into a hole of 20.6 mm, twenty times. The camera reports where the hole is, but it is typically "
         "2 mm wrong in each direction. The hand can press, move sideways and **feel how deep** the pin is. How many of the 20 pins go in?",
    delivered={"PATTERN": "none", "LINE_DISTANCE": 1.5, "SPEED": 20, "PRESS": 10, "STIFFNESS": 5000, "RADIUS": 5.0, "LOOKS": 1, "CAMERA_ERROR": 2.0, "TILT": 0.0,
               "WRIST": "stiff", "LUCK": 1},
    parameters=[
        Choice("PATTERN", "Search", {"none": "None", "spiral": "Spiral", "mine": "My own"},
               help="None: press where the camera says. My own: the function my_pattern() in the program."),
        Number("LINE_DISTANCE", "Distance between two lines of the spiral", 0.3, 4.0, step=0.1, unit="mm"),
        Number("SPEED", "Speed of the search, about", 5, 150, step=5, unit="mm/s", live=True),
        Number("PRESS", "Force downwards", 2, 60, step=1, unit="N"),
        Number("STIFFNESS", "Stiffness sideways", 200, 20000, step=100, unit="N/m",
               help="The hand is a spring: force = stiffness × error. A larger value gives more force for the same error."),
        Number("RADIUS", "End of the spiral: this far from the start", 3.0, 12.0, step=0.5, unit="mm"),
        Number("LOOKS", "Looks with the camera for each pin, at most", 1, 5, step=1,
               help="After a search without success the hand goes up, and the camera looks again."),
        Number("CAMERA_ERROR", "Typical error of the camera", 0.0, 6.0, step=0.1, unit="mm",
               help="Standard deviation, to the right and to the front, each. Single errors can be more than twice as large."),
        Number("TILT", "How crooked the pin sits in the hand", 0.0, 6.0, step=0.5, unit="°"),
        Choice("WRIST", "Wrist", {"stiff": "Stiff", "soft, turns at the hand": "Soft, turns at the hand",
                                  "soft, turns at the tip": "Soft, turns at the tip"},
               help="A soft wrist lets the pin turn about one point, the compliance centre. It lies in the hand, 100 mm above the tip, or at the tip."),
        Number("LUCK", "Set of camera errors", 1, 100, step=1,
               help="The same number gives the same first look at each of the 20 pins, whatever the other values are."),
    ],
    experiments=[
        Experiment("Trust the camera", "The hand presses where the camera says. How many of the 20 pins go in?",
                   [("no search", {})], answers=["0 to 4", "5 to 10", "11 to 20"],
                   look="the circles on the map. Each circle shows where a hole was, seen from the place that the camera reported. Filled and green: the pin is in.",
                   after="How close to the middle are the green circles?"),
        Experiment("Feel for the hole", "Now the pin moves on a spiral until it drops. How many go in?",
                   [("spiral", SPIRAL)], answers=["Fewer than 10", "10 to 15", "16 to 20"],
                   look="the depth. How does the program know that it has found the hole?",
                   after="Look at the holes that were not found. Where do they lie?"),
        Experiment("Narrow or wide lines", "What happens if the lines of the spiral are close together, or far apart?",
                   [("lines 0.5 mm apart", {**SPIRAL, "LINE_DISTANCE": 0.5}), ("lines 3 mm apart", {**SPIRAL, "LINE_DISTANCE": 3.0})],
                   answers=["Narrow: slow. Wide: holes are missed", "Both find all holes", "Wide lines find more holes"],
                   after="A resting pin drops in if it is up to about 1 mm beside the middle. Which distance of the lines would you choose?"),
        Experiment("In a hurry", "The same spiral, three times as fast. What happens?",
                   [("60 mm/s", {**SPIRAL, "SPEED": 60})], answers=["The same, only sooner", "Fewer holes are found", "More holes are found"],
                   after="The pin is over the hole for a short time only. How long is it, and how far does the pin sink in this time?"),
        Experiment("Which force?", "Is it better to press very gently, or very hard?",
                   [("press with 3 N", {**SPIRAL, "PRESS": 3}), ("press with 50 N", {**SPIRAL, "PRESS": 50})], answers=["Gently", "Hard", "Both are worse than 10 N"],
                   after="Friction holds the pin back. With 50 N the friction is about 15 N. How far does the sideways spring stretch for that?"),
        Experiment("Soft or stiff", "Sideways the hand is a spring. Is a soft one or a stiff one better for searching?",
                   [("500 N/m", {**SPIRAL, "STIFFNESS": 500}), ("20,000 N/m", {**SPIRAL, "STIFFNESS": 20000})],
                   answers=["Soft", "Stiff", "Something in between"],
                   after="Compare also the largest force sideways."),
        Experiment("The crooked pin", "The pin sits 4° crooked in the hand. Which wrist gets it in?",
                   [("stiff", CROOKED), ("soft, turns at the hand", {**CROOKED, "WRIST": "soft, turns at the hand"}),
                    ("soft, turns at the tip", {**CROOKED, "WRIST": "soft, turns at the tip"})],
                   answers=["The stiff one", "Soft, turns at the hand", "Soft, turns at the tip", "All of them"],
                   look="the depth at which the pin stops.",
                   after="Put a long pencil crooked into a narrow bottle. Where do you hold it, and what do your fingers do?"),
        Experiment("Search longer, or look again?", "A bad camera: 4 mm. What helps more?",
                   [("one look", BAD_CAMERA), ("search up to 10 mm", {**BAD_CAMERA, "RADIUS": 10.0}), ("up to three looks", {**BAD_CAMERA, "LOOKS": 3})],
                   answers=["Searching farther", "Looking again", "Nothing helps"],
                   look="the map. With three looks a pin can have up to three circles, one for each look.",
                   after="Compare the time for each pin. When would looking again not help at all?"),
        Experiment("The race", "Who gets at least 19 of 20 pins in, as the mean of ten sets, in the shortest time for each pin?", [],
                   task="The task stays the same for all: camera error 2 mm, pin not crooked, stiff wrist, one look. Choose the search, its lines, speed, force, "
                        "stiffness and radius, or write my_pattern() in the program. Find your values with the sets 1 to 10. Then test them once with "
                        "the sets 11 to 20: only this mean counts."),
    ],
    live=[Value("doing", "What the hand does"), Value("depth", "Depth of the pin", "mm", 1), Value("up", "Block pushes up", "N", 0),
          Value("side", "Block pushes sideways", "N", 0)],
    plots=[
        Map(MAP, x=(-8, 8), y=(-8, 8), unit="mm",
            tracks=[Track("x", "y", "Tip of the pin", "act")]),
        Plot("How deep is the pin?", ["depth"], unit="mm", y=(-8, 32), marks=[(2, "hole found"), (29.5, "in")]),
    ],
    results=[Value("inside", "In (of 20)", "", 0), Value("missed", "Not found", "", 0), Value("stuck", "Stuck", "", 0), Value("looks", "Looks", "", 0),
             Value("time", "Time for each pin", "s", 1), Value("force", "Largest force sideways, mean of 0.02 s", "N", 0)],
)


def fit_map(error_of_camera, catch):
    """Makes the map so large that the whole search and all holes of this run are on it. catch: radius of the circles (mm)."""
    farthest = max(abs(e) for pin in range(20) for look in range(panel["LOOKS"]) for e in error_of_camera(pin, look))
    size = round(max(panel["RADIUS"], panel["CAMERA_ERROR"] * farthest + catch) + 1.5, 1)
    for p in panel.plots:
        if p["title"] == MAP:
            p["xr"], p["yr"] = [-size, size], [-size, size]
    draw_map([], catch)


def draw_map(holes, catch):
    """A circle for each hole, seen from the place that the camera reported. holes: a list of (result, x, y) in mm."""
    size = next(p["xr"][1] for p in panel.plots if p["title"] == MAP)
    drawing = [circle(0, 0, 0.015 * size, "sense"), text(0, 0.93 * size, "Small dot in the middle: the place that the camera reported"),
               text(0, 0.86 * size, "Filled: in.  Empty: not found in this look.  With x: stuck")]
    for result, x, y in holes:
        drawing.append(circle(x, y, catch, {"in": "ok", "missed": "grey", "stuck": "think"}[result], filled=result == "in"))
        if result == "stuck":
            drawing.append(text(x, y, "x"))
    panel.draw(MAP, drawing)
