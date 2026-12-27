"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Number, Panel, Plot, Switch, Value

BRAKES = {"GAP": 6.0, "SURPRISE": "hard braking"}
FAST = {"GAP": 4.5, "SURPRISE": "fast driver", "SHOW": 0}
THOUSAND = {"SHOW": 0, "COUNT": 1000}

panel = Panel(
    lecture="C9",
    title="Take the gap",
    text="A taxi without a driver waits at the end of the station road. The cars on the main road come from the left with about "
         "50 km/h and have priority. The taxi turns right as soon as the next car is far enough away: this is the **gap**. "
         "You see a few rides in Webots. Then the same rule is **calculated for many rides**, without pictures. "
         "Every ride has a number, and ride 7 always has the same traffic. So you can compare two rules fairly.",
    delivered={"GAP": 4.0, "RULE": "time", "VIEW": 120, "UNSEEN": False, "FOLLOWING": 1.5, "REACTION": 0.5, "OTHERS": "normal", "SURPRISE": "nothing",
               "FIRST": 1, "SHOW": 3, "COUNT": 500},
    parameters=[
        Number("GAP", "Smallest gap", 1.0, 12.0, step=0.1, unit="s", help="The next car from the left must need at least this time until it is here."),
        Choice("RULE", "Rule", {"time": "gap in seconds", "distance": "gap in metres", "own": "your own rule"},
               help="In metres: 4 s count as 55.6 m, the way of a car with 50 km/h, also if the car is faster. Your own rule: experiment 7."),
        Number("VIEW", "Range of our sensors", 20, 250, step=5, unit="m", help="The teal line on the road."),
        Switch("UNSEEN", "Expect a car where the view ends", help="The car that we imagine there drives 50 km/h."),
        Number("FOLLOWING", "Wished time to the car ahead", 0.2, 3.0, step=0.1, unit="s", help="The real time is longer, because the taxi also wants to brake gently."),
        Number("REACTION", "Our reaction time", 0.0, 2.0, step=0.1, unit="s", help="From the decision until the wheels obey."),
        Choice("OTHERS", "The other drivers are", {"alert": "alert (0.8 s)", "normal": "normal (1.5 s)", "distracted": "distracted (2.5 s)"},
               help="The time from the moment when our taxi is in the lane until the driver behind reacts."),
        Choice("SURPRISE", "Surprise", {"nothing": "nothing", "hard braking": "the car ahead brakes hard",
                                        "fast driver": "1 driver in 100 is far too fast"}),
        Number("FIRST", "Number of the first ride", 1, 9001, step=1000, help="Take another number to test a rule with traffic that it has never met."),
        Number("SHOW", "Rides that you see", 0, 10, step=1),
        Number("COUNT", "Rides that are calculated", 10, 5000, step=10, help="1,000 rides take about 10 seconds."),
    ],
    experiments=[
        Experiment("As delivered", "The next car must be at least 4 seconds away. Is this enough?", {},
                   answers=["Yes, for everybody", "No contact, but others must brake hard", "There will be contacts"],
                   look="the driver behind us: how hard does this car brake?",
                   after="Is a ride without contact already a good ride?"),
        Experiment("Bold or careful", "Compare 6 with 8 seconds: what changes for the driver behind, and for our waiting time?",
                   [("3 seconds", {"GAP": 3.0}), ("5 seconds", {"GAP": 5.0}), ("6 seconds", {"GAP": 6.0}), ("8 seconds", {"GAP": 8.0})],
                   answers=["Much less hard braking, hardly more waiting", "Much less hard braking, twice the waiting", "Hardly less hard braking, twice the waiting"],
                   look="hard braking and waiting in the table.",
                   after="Which gap would you choose if twenty cars wait behind you?"),
        Experiment("Short sight", "The rule asks for 6 seconds, but the car sees only 50 m. Does the careful rule protect us?",
                   [("sees 50 m", {"GAP": 6.0, "VIEW": 50}), ("sees 50 m, expects a car there", {"GAP": 6.0, "VIEW": 50, "UNSEEN": True}),
                    ("sees 85 m, expects a car there", {"GAP": 6.0, "VIEW": 85, "UNSEEN": True}), ("sees 85 m, expects nothing", {"GAP": 6.0, "VIEW": 85})],
                   answers=["Yes, the gap is large", "No"],
                   look="the two curves of the gap: what the rule uses, and the first car that we see.",
                   after="Compare the last two runs. What did help, the longer view or the imagined car? And what does the imagined car do at 50 m?"),
        Experiment("The others", "The same rule as delivered, but the other drivers look at their phones. What changes?",
                   [("alert", {"OTHERS": "alert"}), ("distracted", {"OTHERS": "distracted"})],
                   answers=["Nothing changes, our rule is the same", "Contacts appear"],
                   after="Our program did not change. Who made the ride safe before, we or the others?"),
        Experiment("Keep your distance", "The car ahead looks for a parking place, then an animal runs into the road, and the car brakes as hard as it can. "
                   "Our taxi wishes to follow with 1 second. Is this enough?",
                   [("1 s, we react after 0.5 s", dict(BRAKES, FOLLOWING=1.0)), ("1 s, we react after 1.5 s", dict(BRAKES, FOLLOWING=1.0, REACTION=1.5)),
                    ("2 s, we react after 1.5 s", dict(BRAKES, FOLLOWING=2.0, REACTION=1.5)), ("0.3 s, we react after 0.5 s", dict(BRAKES, FOLLOWING=0.3))],
                   answers=["Yes, 1 second is enough", "Only if we react quickly", "No, never"],
                   look="the two last columns: in how many rides the car ahead braked hard, and how many seconds we were behind it at this moment.",
                   after="The first two runs differ only in our reaction. Compare it with the time to the car ahead."),
        Experiment("Twenty good rides", "Now 1 driver in 100 is far too fast, and the rule counts metres. Do 20 rides show the problem?",
                   [("20 rides", dict(FAST, RULE="distance", COUNT=20)), ("4,000 rides", dict(FAST, RULE="distance", COUNT=4000)),
                    ("4,000 rides, gap in seconds", dict(FAST, RULE="time", COUNT=4000))],
                   answers=["Yes, at once", "Perhaps, with luck", "No"],
                   look="the table. These runs show no rides in Webots, they only count.",
                   after="How many rides would you ask for before the taxi may drive without you?"),
        Experiment("Your own rule", "Can your rule wait less than the rule with 6 seconds, without a contact and with hard braking in fewer than 1% of the rides?",
                   [("6 seconds", dict(THOUSAND, GAP=6.0)), ("your rule", dict(THOUSAND, RULE="own")),
                    ("6 seconds, fast drivers", dict(THOUSAND, GAP=6.0, SURPRISE="fast driver")), ("your rule, fast drivers", dict(THOUSAND, RULE="own", SURPRISE="fast driver"))],
                   answers=["Yes, easily", "Yes, but only a little", "No"],
                   task="Change the lines below `if RULE == \"own\"` in the function **go** of taxi.py and save the file. A first idea stands there already: test it. "
                        "A rule passes if **both** pairs of runs show: no contact, no taxi that gave up, hard braking below 1%, and less waiting than with 6 seconds.",
                   after="Now set \"Number of the first ride\" to 5001 and run both rules again. Does your rule also pass with traffic that it has never met?"),
    ],
    live=[Value("ride", "Ride number", "", 0), Value("wait", "Waiting time of this ride", "s", 1), Value("gap", "Gap that the rule uses (20: or more)", "s", 1),
          Value("speed", "Our speed", "km/h", 0)],
    plots=[
        Plot("Braking", [Line("behind", "driver behind us", "act"), Line("ours", "our taxi", "think")], unit="m/s²", y=(0, 8), marks=[(4, "hard")]),
        Plot("Gap until the taxi decides to go", [Line("gap", "gap that the rule uses", "think"), Line("real", "first car that we see: time until it is here", "sense")],
             unit="s", y=(0, 20), marks=[("GAP", "smallest gap")]),
    ],
    results=[Value("rides", "Rides", "", 0), Value("contacts", "With contact", "", 0), Value("hard", "Driver behind brakes hard", "%", 1),
             Value("wait", "Average waiting", "s", 1), Value("longest", "95% wait at most", "s", 1), Value("never", "Gave up after 180 s", "", 0),
             Value("late", "Left, but not finished", "", 0), Value("tested", "Car ahead braked hard", "rides", 0), Value("real", "Time to it then (median)", "s", 1)],
    restart="reload",
)
