"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Line, Map, Number, Panel, Plot, Several, Switch, Track, Value, circle, line, text

BEACONS = {"USE_BEACONS": True}                  # the program of experiment 2
MAP = "The laps from above. Violet: the 95% ellipse"
ROOM = [circle(-3, -2, 0.07, "think"), circle(3, -2, 0.07, "think"), circle(3, 2, 0.07, "think"), circle(-3, 2, 0.07, "think"),
        text(-2.8, -2, "0"), text(2.8, -2, "1"), text(2.8, 2, "2"), text(-2.8, 2, "3")]

panel = Panel(
    lecture="C3, part 2",
    title="How sure are you?",
    text="A robot drives laps for one minute. A Kalman filter estimates where it is, and draws a **95% ellipse**: the truth should be inside in "
         "about 95% of the time. The filter counts the turns of the wheels. It can also listen to four radio beacons in the corners. Each tells "
         "only a distance, wrong by about 10 cm. The robot does not steer with the estimate, so all runs have the same path.",
    delivered={"USE_BEACONS": False, "WHEEL_NOISE": 0.05, "RANGE_NOISE": 0.10, "GATE": 0, "LISTEN_TO": [0, 1, 2, 3], "REFLECTIONS": False, "SEED": 4},
    parameters=[
        Switch("USE_BEACONS", "Listen to the beacons", live=True, help="Off: only the wheels."),
        Number("WHEEL_NOISE", "Expected error of the wheels", 0.001, 0.5, step=0.001, live=True,
               help="0.05: the filter expects 5 cm of error after 1 m, and 3° in the direction. This changes the filter, not the wheels."),
        Number("RANGE_NOISE", "Expected error of one distance", 0.01, 2.0, step=0.01, unit="m", live=True,
               help="This changes the filter, not the beacons. Their real error is 0.10 m (one sigma)."),
        Number("GATE", "Gate: ignore distances beyond", 0.0, 10.0, step=0.5, unit="sigma", live=True, help="0: no gate, the filter uses every distance."),
        Several("LISTEN_TO", "Beacons that the filter uses", {0: "0", 1: "1", 2: "2", 3: "3"}, live=True),
        Switch("REFLECTIONS", "Reflections", help="About one signal in eight takes a detour. It adds 0.6 to 2 m to the distance, on top of the usual error."),
        Number("SEED", "Random numbers", 1, 1000, step=1, help="Another number: other random errors of the beacons."),
    ],
    experiments=[
        Experiment("As delivered", "The filter uses only the wheels. Does the ellipse grow or shrink?", {},
                   answers=["It grows", "It keeps its size", "It shrinks"],
                   look="the two curves below the map: the real error, and half of the length of the ellipse.",
                   after="The error is more than a metre at the end. Is this a bad filter?"),
        Experiment("Listen to the beacons", "Each distance is wrong by about 10 cm. How wrong is the place, on average?", BEACONS,
                   answers=["More than 10 cm", "About 10 cm", "Less than 10 cm"],
                   after="More than 600 distances arrive in one minute. What connects them?"),
        Experiment("Too much trust, too little trust", "The filter gets a wrong number for the beacons: 1 cm, then 1 m. Which of the two is worse?",
                   [{**BEACONS, "RANGE_NOISE": 0.01}, {**BEACONS, "RANGE_NOISE": 1.0}],
                   answers=["1 cm: too much trust", "1 m: too little trust"],
                   look="the size of the ellipse, and whether the truth is inside.",
                   after="With which of the two would you drive a robot through a door?"),
        Experiment("“My wheels are perfect”", "The filter expects almost no error of the wheels. Does it still listen to the beacons?",
                   {**BEACONS, "WHEEL_NOISE": 0.001}, answers=["Yes, as before", "Yes, even more", "Hardly"],
                   after="How large is P after some time? And then K? `print(K)` in `update()` shows it."),
        Experiment("Only one beacon", "One distance is a circle. Is one beacon enough? Run it with three different series of random errors.",
                   [(f"random numbers {n}", {**BEACONS, "LISTEN_TO": [0], "SEED": n}) for n in (4, 3, 6)],
                   answers=["Yes", "No", "It depends on luck"],
                   after="Which of the three runs would you show to somebody who wants to buy this robot?"),
        Experiment("Reflections", "Some distances are now far too long. Can the filter live with a few of them?", {**BEACONS, "REFLECTIONS": True},
                   answers=["Yes, there are only a few", "No, they pull it away"],
                   after="Does the ellipse show that something is wrong?"),
        Experiment("Reflections and a gate", "The filter now ignores a distance that is more than three sigma away. What does this change?",
                   {**BEACONS, "REFLECTIONS": True, "GATE": 3}, answers=["Only the error", "Only the ellipse", "Error and ellipse fit again"],
                   after="When would a gate be dangerous? Try 0.5 for the gate, without reflections."),
    ],
    live=[Value("error", "Error now", "cm", 0), Value("length", "Half length of the ellipse", "cm", 0), Value("inside", "The truth is")],
    plots=[
        Map(MAP, x=(-3.8, 3.8), y=(-2.9, 2.9), tracks=[Track("x", "y", "Truth", "sense"), Track("sx", "sy", "Estimate", "act")], drawing=ROOM),
        Plot("How wrong, and how wrong may it be?", [Line("error", "real error", "act"), Line("length", "half length of the ellipse", "think")], unit="cm"),
    ],
    results=[Value("average", "Average error", "cm", 0), Value("worst", "Worst error", "cm", 0), Value("inside", "Truth in the ellipse", "%", 0),
             Value("verdict", "The uncertainty")],
)


def draw_ellipses(ellipses):
    """Each ellipse is a list of points (x, y) in metres."""
    panel.draw(MAP, ROOM + [line(points, "think", 1.5) for points in ellipses])
