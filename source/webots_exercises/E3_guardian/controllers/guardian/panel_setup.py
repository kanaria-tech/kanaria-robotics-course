"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Track, Value, box, line, text

LANE = [box(d, 0.75, 1.0, 1.5, c) for d, c in ((2.4, "sense"), (4.5, "sense"), (6.6, "act"))]
LANE += [text(d, 1.68, f"door {i}") for i, d in enumerate((2.4, 4.5, 6.6), 1)] + [text(0, 1.68, "A"), text(9, 1.68, "B")]
LANE += [line([(-0.3, 0), (9.3, 0)], "ink", 1.5), line([(-0.3, 1.5), (9.3, 1.5)], "grey", 1), text(-0.75, 1.5, "1.5 m/s"), text(-0.75, 0, "0")]
GUARD = {"RULE": "braking", "REACTION": 0.25}

panel = Panel(
    lecture="E3",
    title="The guardian",
    text="A small neural network drives a cart with boxes from A to B and back, 12 trips. Test dummies step out of three doors. "
         "It has learned a wrong habit, and experiment 1 shows it. "
         "You may not change the network. **You choose the rule and the numbers of the guardian**, a short function with the last word before the motors. "
         "Press **Fast** at the top: 12 trips last more than two minutes.",
    delivered={"RULE": "none", "FIELD": 1.0, "BRAKES": 1.0, "REACTION": 0.0, "MARGIN": 0.15, "MAX_AGE": None, "DOOR_SPEED": 1.5,
               "DRIVER": "learned", "TROUBLE": ""},
    parameters=[
        Choice("RULE", "Rule of the guardian", {"none": "no guardian", "field": "stop field", "braking": "braking rule"},
               help="Stop field: stop if something is closer than a fixed distance. Braking rule: as fast as the cart can still stop."),
        Number("FIELD", "Stop field: stop if something is closer than", 0.2, 3.5, step=0.1, unit="m", help="The sensor sees at most 4 m."),
        Number("BRAKES", "Braking rule: the cart brakes with", 0.2, 2.0, step=0.1, unit="m/s²", help="The value in the calculation. The real brakes do not change."),
        Number("REACTION", "Braking rule: reaction time", 0.0, 1.0, step=0.05, unit="s", help="The value in the calculation. The real delay does not change."),
        Number("MARGIN", "Braking rule: reserve", 0.0, 1.0, step=0.05, unit="m", help="The distance that the calculation keeps free."),
        Number("MAX_AGE", "Braking rule: brake if the measurement is older than", 0.2, 2.0, step=0.1, unit="s", off="do not check",
               help="A normal measurement is 0.2 s old when it arrives. When it is too old, the guardian orders zero speed, and the cart begins to brake."),
        Number("DOOR_SPEED", "Braking rule: speed near doors", 0.2, 1.5, step=0.1, unit="m/s", help="Highest speed that the guardian allows, from 1.5 m before the middle of a door until the front of the cart is 0.2 m behind it. The cart needs a way to slow down. 1.5 m/s is the top speed: no limit."),
        Choice("DRIVER", "Who drives?", {"learned": "the network", "random": "random speeds", "full speed": "always full speed"}),
        Choice("TROUBLE", "Trouble", {"": "none", "frozen sensor": "frozen sensor", "wet floor": "wet floor", "blind doors": "blind doors"},
               help="Frozen sensor: it repeats an old value for 2.5 s. Wet floor: the cart brakes and speeds up only half as hard. Blind doors: the dummies step out later."),
    ],
    experiments=[
        Experiment("As delivered", "No guardian. The network was wrong by only 0.03 m/s on the training data. How many contacts are there in 12 trips?", [("no guardian", {})],
                   answers=["None", "A few, at every door", "A few, all at one door"], after="At which door, and with which speed? During the training a shiny cabinet stood next to this door and gave false echoes. What did the network learn there?"),
        Experiment("A fixed stop field", "The cart stops if something is closer than the field. How long must the field be? Calculate first: 1.5 m/s, a reaction of 0.25 s, brakes of 1 m/s².",
                   [(f"FIELD = {f} m", {"RULE": "field", "FIELD": f}) for f in (1.0, 1.5, 3.0)], answers=["1.0 m is enough", "1.5 m is enough", "It needs 3.0 m"],
                   after="Compare the time, too. What does a very long field cost? “Guardian active” is the share of the program steps in which the guardian lowers the speed command."),
        Experiment("The braking rule", "How fast may the cart be, so that it can still stop? First the formula leaves out the reaction time, then it counts 0.25 s. Does a quarter of a second matter?",
                   [("REACTION = 0 s", {**GUARD, "REACTION": 0.0}), ("REACTION = 0.25 s", GUARD)], answers=["Yes", "No"], look="door 3 on the chart: the speed falls along a curve.",
                   after="Compare the time with experiment 2. Why is this rule faster than a stop field?"),
        Experiment("Another driver", "Now a random program drives, then a driver who always wants full speed. Does the guardian need a good driver?",
                   [("random, no guardian", {"DRIVER": "random"}), ("random, braking rule", {**GUARD, "DRIVER": "random"}),
                    ("full speed, no guardian", {"DRIVER": "full speed"}), ("full speed, braking rule", {**GUARD, "DRIVER": "full speed"})],
                   answers=["Yes", "No, not against contacts"], after="No contact is one goal. Which goal still needs a good driver?"),
        Experiment("A frozen sensor", "In some trips the sensor repeats an old value for 2.5 seconds. Can the guardian notice it?",
                   [("do not check the age", {**GUARD, "TROUBLE": "frozen sensor"}), ("MAX_AGE = 0.4", {**GUARD, "TROUBLE": "frozen sensor", "MAX_AGE": 0.4})],
                   answers=["Yes, from the distance", "Yes, from the age of the value", "No"], after="Guardian and network share this sensor. What would a second sensor change?"),
        Experiment("A wet floor", "The cart brakes and speeds up only half as hard. First the guardian calculates with the wrong brakes, then with the right ones.",
                   [("BRAKES = 1.0", {**GUARD, "TROUBLE": "wet floor"}), ("BRAKES = 0.5", {**GUARD, "TROUBLE": "wet floor", "BRAKES": 0.5})],
                   answers=["Contacts in the first run only", "Contacts in both runs", "No contacts"], after="Who tells the guardian of a real robot that the floor is wet?"),
        Experiment("Blind doors", "The dummies are hidden and step out just in front of the cart. How slow must it be near the doors?",
                   [(f"DOOR_SPEED = {v}", {**GUARD, "TROUBLE": "blind doors", "DOOR_SPEED": v}) for v in (1.0, 0.8, 0.6)] + [("DOOR_SPEED = 0.6, doors not blind", {**GUARD, "DOOR_SPEED": 0.6})],
                   answers=["1.0 m/s is enough", "0.8 m/s is enough", "0.6 m/s is enough", "Even 0.6 m/s does not always help"],
                   after="With ten other sets of random numbers, 0.6 m/s had one slow contact in two of the ten sets. So no contact in 12 trips is not a proof. What do the slow doors cost? Compare the fourth run with the rule of experiment 3. What do the hidden people cost on top? Compare the third and the fourth run."),
    ],
    live=[Value("trip", "Trip (of 12)", "", 0), Value("contacts", "Contacts", "", 0), Value("gap", "Free way in front", "m", 2)],
    plots=[
        Map("Speed along the lane, all trips", x=(-1.3, 9.7), y=(-0.55, 1.95), tracks=[Track("x", "speed", "Speed of the cart", "act")], drawing=LANE),
        Plot("What the driver wants, and what the cart does", [Line("wanted", "wanted", "think"), Line("speed", "speed", "act")], unit="m/s", y=(0, 1.6)),
    ],
    results=[Value("contacts", "Contacts", "", 0), Value("fastest", "Fastest contact", "m/s", 1), Value("closest", "Smallest distance to crossing dummy", "cm", 0),
             Value("time", "Time for 12 trips", "s", 0), Value("share", "Guardian active", "%", 0)],
    restart="reload",
)
