"""What the control panel in the browser shows. You do not need to change this file."""
from corridor import GOAL, WALLS
from panel import Choice, Experiment, Map, Number, Panel, Plot, Track, Value, line

ONCE, LONG, SHORT = ("best_effort", 5), ("reliable", 100), ("reliable", 1)
START_AGAIN = ("reliable", 1)
FIVE = {"LOSS": 0.4, "START": START_AGAIN, "SCAN": SHORT, "COMMAND": SHORT}      # experiment 5
WAYS = {ONCE: "best effort", SHORT: "reliable, 1 may wait", LONG: "reliable, 100 may wait"}

panel = Panel(
    lecture="C1, part 2",
    title="The bad radio",
    text="A robot drives through a corridor to the green line. The program that steers it runs on a **laptop**. The laser scans go to the laptop by radio, "
         "the speed commands come back by radio. The radio loses packets, and it carries only 250 kB per second in each direction. The steering is correct. "
         "**You decide how bad the radio is**, and how each topic treats lost packets.",
    delivered={"LOSS": 0.0, "SCAN": ("best_effort", 5), "COMMAND": ("best_effort", 5), "START": ("best_effort", 1), "CAMERA": 0, "WATCHDOG": 0.5, "SPEED": 0.8,
               "LUCK": 1},
    parameters=[
        Number("LOSS", "How probable is it that a packet gets lost?", 0.0, 1.0, step=0.05, help="0.2 means: 20%, about one packet in five."),
        Choice("SCAN", "Laser scans, robot to laptop", WAYS, help="Best effort: sent once. Reliable: repeated until it arrives, the next ones wait."),
        Choice("COMMAND", "Speed commands, laptop to robot", WAYS),
        Choice("START", "The message “start!”, laptop to robot", {("best_effort", 1): "best effort", START_AGAIN: "reliable"}),
        Number("CAMERA", "Camera picture", 0, 60, step=1, unit="kB", help="10 pictures per second, in packets of 1.5 kB, over the same radio. 0: no camera."),
        Number("WATCHDOG", "Watchdog: stop after this time without a command", 0.1, 3.0, step=0.1, unit="s", off="no watchdog"),
        Number("SPEED", "Speed", 0.2, 1.5, step=0.1, unit="m/s"),
        Number("LUCK", "Luck", 1, 1000, step=1, help="Another number: other packets are lost. The same number: the same run again."),
    ],
    experiments=[
        Experiment("As delivered", "The radio is perfect. How old is a scan when the robot gets the command that belongs to it?", {},
                   answers=["0 ms", "About 40 ms", "About 400 ms"],
                   look="the lower curve. It shows how old the scan behind the last command is, at each moment.",
                   after="The curve is a saw: every 0.1 s a new command arrives, and until the next one the data get older."),
        Experiment("About one packet in five is lost", "Each message is sent only once. What can go wrong?",
                   [("LOSS = 0.2", {"LOSS": 0.2}), ("LOSS = 0.2, “start!” is reliable", {"LOSS": 0.2, "START": START_AGAIN})],
                   answers=["Nothing, the robot drives a little worse", "The robot touches the wall", "The robot does not start"],
                   after="Which message was lost in the first run, and why did nobody repeat it? It is luck: with other numbers for **LUCK** below, the robot starts in about 4 of 5 runs."),
        Experiment("More and more loss", "“Start!” is reliable from now on, scans and commands are sent once. Does the robot arrive with 40% and with 60% loss?",
                   [("LOSS = 0.4", {"LOSS": 0.4, "START": START_AGAIN}), ("LOSS = 0.6", {"LOSS": 0.6, "START": START_AGAIN})],
                   answers=["Both times", "Only with 40%", "Never"],
                   look="the speed. When it goes to 0, the watchdog has stopped the robot, because no command has come for 0.5 s. The age goes on rising then.",
                   after="Many messages are missing. But how old are those that arrive? The column “Typical age on arrival” says it."),
        Experiment("Repeat until it arrives", "The same 40%, but scans and commands are repeated until they arrive. Up to 100 may wait. Does the robot drive better?",
                   [("LOSS = 0.4, all reliable, 100 may wait", {"LOSS": 0.4, "START": START_AGAIN, "SCAN": LONG, "COMMAND": LONG})], answers=["Better", "The same", "Worse"],
                   look="the lower curve, and the path of the robot in the bends.",
                   after="Nearly every scan arrives, sooner or later. What does the program see when it steers: the corridor now, or the corridor some time ago?"),
        Experiment("A short queue", "The same again, but only the newest message may wait. Does this save the robot?",
                   [("LOSS = 0.4, all reliable, 1 may wait", FIVE)], answers=["Yes", "No"],
                   after="Compare the column “Oldest on arrival” with experiment 4. Why are the data still not as fresh on arrival as in experiment 3?"),
        Experiment("A camera on the same radio", "No packet is lost. A camera sends 10 pictures per second, first of 20 kB, then of 30 kB. The radio carries 250 kB per second. What happens?",
                   [("20 kB", {"CAMERA": 20}), ("30 kB", {"CAMERA": 30})], answers=["Both are no problem", "20 kB is no problem, 30 kB is", "Both are a problem"],
                   after="Calculate for both: 10 pictures (14 or 20 packets of 1.5 kB each) and 10 scans of 1.5 kB per second. What happens to the part that does not fit?"),
        Experiment("The same radio, other luck", "Experiment 5 again, but other packets are lost. Will the robot crash every time?",
                   [(f"LUCK = {n}", {**FIVE, "LUCK": n}) for n in (2, 3, 4, 5)], answers=["Every time", "Sometimes", "Never again"],
                   look="the column End in the table.", after="How many runs do you need before you can say “this works”? The lecture shows 200 runs for each setting."),
        Experiment("A test finds an error", "This part needs no simulator. The function must_stop in tests/safety.py passes two of four tests. Which two will it fail?", [],
                   task="In a terminal, in the folder **tests**: python3 test_safety.py. Then repair **must_stop(ranges, stop_at)** in safety.py. It gets a list of distances in metres "
                        "and the limit, and gives back True (stop now) or False. At the end write two tests of your own."),
    ],
    live=[Value("age", "Age of the scan behind the last command", "ms", 0), Value("speed", "Speed", "m/s", 1), Value("middle", "Distance from the middle", "cm", 0)],
    plots=[
        Map("The corridor from above", x=(-0.8, 10.6), y=(-2.1, 1.8), tracks=[Track("x", "y", "Robot", "act")],
            drawing=[line(w, "ink", 2) for w in WALLS] + [line([(GOAL, -1.42), (GOAL, -0.38)], "ok", 4)]),
        Plot("Age of the scan behind the last command", ["age"], unit="ms"),
    ],
    results=[Value("end", "End"), Value("time", "Time", "s", 1), Value("typical", "Typical age on arrival", "ms", 0), Value("oldest", "Oldest on arrival", "ms", 0),
             Value("worst", "Largest distance from the middle", "cm", 0), Value("stopped", "Stopped by the watchdog", "s", 1), Value("lost", "Packets lost", "", 0)],
    restart="reload",
)
