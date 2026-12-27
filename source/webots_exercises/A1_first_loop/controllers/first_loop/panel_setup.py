"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Map, Number, Panel, Plot, Switch, Track, Value

panel = Panel(
    lecture="A1",
    title="Your first loop",
    text="A TurtleBot3 measures the free way ahead with a laser, thinks for a moment, and drives or turns. "
         "It does this about 16 times per second. A test takes two simulated minutes. Press **Fast** to see the end sooner.",
    delivered={"STOP_AT": 0.5, "CRUISE": 4.0, "DELAY": 0, "RIGHT_WHEEL": 1.0, "BOXES": True, "ROOM": 0, "LIST_DEVICES": False, "SECONDS": 120},
    parameters=[
        Number("STOP_AT", "Turn if something is closer than", 0.1, 1.5, step=0.05, unit="m", live=True,
               help="The scanner sees nothing that is closer than 0.12 m."),
        Number("CRUISE", "Speed of the wheels", 0.0, 6.67, step=0.01, unit="rad/s", live=True, help="6.67 is as fast as the motors can turn."),
        Number("DELAY", "Use an old scan", 0, 60, step=1, unit="steps", live=True, help="One step is 0.064 seconds. 20 steps are 1.28 seconds."),
        Number("RIGHT_WHEEL", "Strength of the right wheel", 0.8, 1.0, step=0.01, live=True,
               help="1: as fast as the left wheel. 0.97: this wheel is 3 % slower than it should be."),
        Switch("BOXES", "Boxes in the room"),
        Number("ROOM", "Which room", 0, 10, step=1, help="0: the room of the lecture. 1 to 10: the boxes stand in other places."),
        Switch("LIST_DEVICES", "Print the names of all devices"),
        Number("SECONDS", "Length of the test", 10, 300, step=10, unit="s", help="The promise is checked after 120 seconds, also in a longer test."),
    ],
    experiments=[
        Experiment("Nothing changed", "Does it ever touch a box?", {}, answers=["Yes", "No"]),
        Experiment("Turn later", "It turns only 15 cm before a box. Braver, or just reckless?", {"STOP_AT": 0.15},
                   answers=["It drives as before, only closer", "It touches a box and goes on", "It gets stuck"],
                   after="Compare the 15 cm with the size of the robot: it is 14 cm long and 18 cm wide, and it has to turn on the spot."),
        Experiment("Fast, with fresh and with old data", "How much does delay matter?",
                   [("fresh data", {"CRUISE": 6.67, "STOP_AT": 0.3}), ("data from 1.28 s ago", {"CRUISE": 6.67, "STOP_AT": 0.3, "DELAY": 20})],
                   answers=["Not much", "It touches something with old data", "It gets stuck with old data"],
                   after="How far does the robot drive in 1.28 seconds? One turn of a wheel is 21 cm."),
        Experiment("One weak wheel", "The room is empty and the right wheel is 3 % slower. How far off the line is it after ten seconds?",
                   {"BOXES": False, "RIGHT_WHEEL": 0.97, "SECONDS": 10}, answers=["Less than 5 cm", "5 to 20 cm", "More than 20 cm"],
                   after="The program does not notice this error. Which sensor could?"),
        Experiment("What is on board?", "How many sensors does the robot have, and how many motors?", {"LIST_DEVICES": True, "SECONDS": 10},
                   look="the list under **What the program prints**."),
        Experiment("Ten rooms", "It turns at 25 cm. The promise: it drives at least 10 m in two minutes and touches nothing. In how many of ten rooms does it keep the promise?",
                   [(f"room {k}", {"STOP_AT": 0.25, "ROOM": k}) for k in range(1, 11)], answers=["In none", "In 1 to 5", "In 6 to 9", "In all ten"],
                   look="the column **Promise** in the table of results. Press **Fast** first.",
                   after="What would you have said after room 2 only? Then find a value of “Turn if something is closer than” that keeps the promise in all ten rooms."),
    ],
    live=[Value("ahead", "Free way ahead", "m", 2), Value("action", "The robot"), Value("way", "Distance driven", "m", 1)],
    plots=[
        Map("Seen from above", x=(-3.1, 3.1), y=(-3.1, 3.1), tracks=[Track("x", "y", "Robot", "act")]),
        Plot("Free way ahead", ["ahead"], unit="m", marks=[("STOP_AT", "STOP_AT")]),
    ],
    results=[Value("way", "Driven", "m", 1), Value("touched", "Touched something"), Value("stuck", "Stuck"), Value("promise", "Promise"),
             Value("right", "Right of the line", "cm", 0), Value("turned", "Turned to the right", "°", 0)],
    restart="reload",                                  # exactly the same start each time
)
