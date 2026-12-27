"""What the control panel in the browser shows. You do not need to change this file."""
from corridor import BOX, WALLS
from panel import Experiment, Map, Number, Panel, Plot, Switch, Track, Value, circle, line, text

MAP = "The way of the robot, and at the end the map"


def drawing(points=()):
    """The corridor. points: places on the map of the mapper, x and y in metres."""
    walls = [line(w, "ink", 3) for w in WALLS] + [line(w, "power", 3) for w in BOX]
    return [circle(x, y, 0.02, "sense") for x, y in points] + walls + [text(4.2, 4.65, "box")]


panel = Panel(
    lecture="C1, part 1",
    title="The mail robot",
    text="Five small programs, the **nodes**, drive a robot along a corridor, around a corner and up to a box. They do not know each other, "
         "they only send messages. You slow one node down, you stop another one, and you watch what the robot does. "
         "The board in Webots shows the five nodes, teal while they work, and the map that the mapper draws from the laser scans.",
    delivered={"STOP_AT": 0.6, "SPEED": 1.0, "VISION_TIME": 0.0, "VISION_ALONE": False, "LASER_DIES_AT": None, "WATCHDOG": None, "USE_STAMP": True},
    parameters=[
        Number("STOP_AT", "Stop at this distance from an obstacle", 0.2, 1.5, step=0.05, unit="m", help="Measured from the laser in the middle of the robot, with the 20 beams around straight ahead. The robot itself needs 0.17 m. While it turns, the navigator does not check."),
        Number("SPEED", "Speed", 0.3, 3.0, step=0.1, unit="m/s"),
        Number("VISION_TIME", "Time of the vision node for one picture", 0.0, 2.0, step=0.1, unit="s", help="One picture per second. With more than 1 s the work never ends. The node shares its worker with the navigator."),
        Switch("VISION_ALONE", "The vision node gets a worker of its own"),
        Number("LASER_DIES_AT", "The laser driver dies at", 0.5, 12.0, step=0.5, unit="s", off="never"),
        Number("WATCHDOG", "Watchdog: stop after so much silence", 0.05, 2.0, step=0.05, unit="s", off="no watchdog", help="The base driver stops the wheels when no command has come for this time."),
        Switch("USE_STAMP", "The mapper uses the time stamp of the scan", help="Yes: it asks where the robot was when the laser measured. No: it takes the newest position."),
    ],
    experiments=[
        Experiment("As delivered", "The navigator says stop when the free way ahead is less than 0.6 m. Where does the robot stop?", {},
                   answers=["0.6 m before the box", "Nearer than 0.6 m", "It touches the box"],
                   look="the five nodes on the board in Webots, and the curve below the map: it falls to 0 with every new command.",
                   after="A scan is 0.16 s old when it arrives, and a new one comes every 0.1 s. How far does the robot drive in this time?"),
        Experiment("A slow neighbour", "The vision node now needs 0.6 s for one picture. It reads signs and has nothing to do with driving. Does it matter?",
                   {"VISION_TIME": 0.6}, answers=["No, the robot drives as before", "It stops later", "It crashes"],
                   look="the curve below the map. It shows how long the wheels have had no new command.",
                   after="The two nodes have no topic in common. What else do they share?"),
        Experiment("A worker of its own", "The vision node is as slow as before, but it has its own worker. What does this change?",
                   {"VISION_TIME": 0.6, "VISION_ALONE": True}, answers=["Nothing, it still crashes", "The robot drives as in experiment 1"],
                   after="Compare the curve with experiment 2. Where have the pauses gone?"),
        Experiment("The laser driver dies", "After 6 seconds the laser driver stops for ever. What does the robot do?",
                   {"LASER_DIES_AT": 6.0}, answers=["It stops at once", "It drives on", "The navigator reports an error"],
                   look="the free way ahead. Does this number still change after 6 seconds?",
                   after="Which node could notice that no scan comes any more? Which command did the base driver still have?"),
        Experiment("A watchdog", "The same failure, but the base driver stops the wheels after 0.3 s without a command. Where does the robot stop?",
                   [("LASER_DIES_AT = 6.0, WATCHDOG = 0.3", {"LASER_DIES_AT": 6.0, "WATCHDOG": 0.3}), ("The laser lives, WATCHDOG = 0.05", {"WATCHDOG": 0.05})],
                   answers=["Before the box, as in experiment 1", "On the way", "It crashes again"],
                   after="A watchdog of 0.05 s reacts sooner. Run it with a laser that works. What goes wrong, and what does the curve show?"),
        Experiment("The wrong moment", "The mapper takes the newest position of the robot for every scan. What happens to the drive, and what to the map?",
                   {"USE_STAMP": False}, answers=["Both are bad", "The drive is as before, the map is bad", "Nothing changes"],
                   look="the teal dots on the map, when the run is finished. Where do they leave the walls?",
                   after="Why there? What does the robot do at this place, and how old is a scan?"),
        Experiment("Ask the recording, then the robot", "Would the robot stop earlier with a limit of 1.2 m? Where?",
                   {"STOP_AT": 1.2}, answers=["1.2 m before the box", "Much earlier"],
                   task="First ask an old drive: start **python3 replay.py** in a terminal, in the folder of the exercise. It needs no Webots and no robot. Then run it here.",
                   after="Compare the place with the answer of the replay. What does the robot see in the corner?"),
        Experiment("How fast?", "With STOP_AT = 0.6 m, how fast may the robot drive so that it never touches the box?",
                   [(f"{v} m/s", {"SPEED": v}) for v in (1.6, 1.9, 2.2, 2.5)], answers=["Up to 1.6 m/s", "Up to 1.9 m/s", "Up to 2.2 m/s"],
                   task="Calculate first: the scan is 0.16 s old, the next one comes up to 0.1 s later, and the robot itself needs 0.17 m.",
                   after="Some speeds above your number also work here. Would you rely on them? What must happen for the worst case?"),
    ],
    live=[Value("speed", "Speed", "m/s", 1), Value("ahead", "Free way ahead in the last scan", "m", 2), Value("silence", "Time since the last command", "s", 2)],
    plots=[
        Map(MAP, x=(-1.0, 5.4), y=(-1.6, 5.8), tracks=[Track("x", "y", "Robot", "act")], drawing=drawing()),
        Plot("Time since the last command", ["silence"], unit="s", marks=[("WATCHDOG", "watchdog")]),
    ],
    results=[Value("end", "End"), Value("time", "Time of stop or crash", "s", 1), Value("gap", "Distance to the box", "cm", 0),
             Value("waited", "Longest wait for the worker", "ms", 0),
             Value("error", "Average error of the map", "cm", 1), Value("wrong", "Map more than 10 cm wrong", "%", 0)],
    restart="reload",
)
