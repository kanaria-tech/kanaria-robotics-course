"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Map, Number, Panel, Plot, Value
from tools import MAP


def button(**changed):
    """The text of the button names the values that it changes."""
    return ", ".join(f"{name} = {value}" for name, value in changed.items()), changed


panel = Panel(
    lecture="A5, part 1",
    title="The robot with the tall load",
    text="A robot carries a load on a mast, drives to the green line and brakes. If it brakes too hard, its **back wheels lift**. "
         "If it is also fast, it **falls over**. The formula of the lecture says how hard it may brake.",
    delivered={"HEIGHT": 0.8, "LOAD": 5.0, "SHIFT": 0.0, "SPEED": 1.5, "BRAKE": 3.0, "SLOPE": 0},
    parameters=[
        Number("HEIGHT", "Height of the load", 0.3, 1.2, step=0.05, unit="m", help="The middle of the load above the ground."),
        Number("LOAD", "Mass of the load", 1.0, 20.0, step=0.5, unit="kg", help="The robot itself has 12 kg."),
        Number("SHIFT", "Load moved forwards", -0.15, 0.15, step=0.01, unit="m", help="Minus: moved backwards."),
        Number("SPEED", "Speed", 0.5, 3.0, step=0.05, unit="m/s"),
        Number("BRAKE", "Braking", 1.0, 12.0, step=0.1, unit="m/s²", help="The wheels are told to slow down with this."),
        Number("SLOPE", "Slope, downhill", -15, 20, step=1, unit="°", help="Minus: the robot drives uphill."),
    ],
    experiments=[
        Experiment("Is the formula right?", "The formula says that the back wheels lift above 4.9 m/s². The simulator does not know the formula. What will it show?",
                   [button(BRAKE=4.5), button(BRAKE=5.5)], answers=["Both stand", "4.5 stands, 5.5 lifts", "Both lift"], look="the back wheels, at the moment when the robot brakes.",
                   after="The simulator only calculates forces and contacts. Try BRAKE = 4.8, 4.9 and 5.0 with your own values: how exact is the formula?"),
        Experiment("A higher load", "The robot always brakes with 4 m/s². At which height of the load do the back wheels lift?",
                   [button(BRAKE=4.0, HEIGHT=0.3), button(BRAKE=4.0, HEIGHT=0.8), button(BRAKE=4.0, HEIGHT=1.2)], answers=["At 0.3 m", "At 0.8 m", "Only at 1.2 m", "Never"],
                   after="Look at the three marks on the map. Which side of the violet curve are they on?"),
        Experiment("Lifting or falling?", "The robot brakes with 10 m/s², twice the limit. Do the wheels only lift, or does the robot fall?",
                   [button(BRAKE=10.0, SPEED=1.5), button(BRAKE=10.0, SPEED=2.5)], answers=["It falls both times", "It falls only from 2.5 m/s", "It never falls"],
                   look="the tilt.", after="The formula gives the same limit for both. What does the faster robot have more of?"),
        Experiment("Move the load", "The load moves 12 cm backwards, and the robot brakes with 5.5 m/s² as in experiment 1. Does this help?", [button(SHIFT=-0.12, BRAKE=5.5)],
                   answers=["Yes, it stands now", "No, the wheels lift again", "It falls backwards"], after="Compare the limit by the formula with the one of experiment 1. Which of the two lengths has changed?"),
        Experiment("Downhill", "The track goes down by 10°, and the robot brakes with 4.5 m/s². The formula still says 4.9. Do you believe it?", [button(SLOPE=10, BRAKE=4.5)],
                   answers=["Yes, it stands", "The wheels lift", "It falls over"], after="For which situation was the formula made?"),
        Experiment("Repair the formula", "The slope stays at 10°. What is missing in the formula?", [button(SLOPE=10, BRAKE=3.0), button(SLOPE=10, BRAKE=3.4), button(SLOPE=20, BRAKE=1.4)],
                   task="Repair the last line of **limit()** in brake.py, save the file and press the first two buttons. A hint: downhill, a part of the weight already pulls forwards. "
                        "The violet curve must go between the two marks. The third button is the harder test, on a slope of 20°. Your formula changes only the prediction, not the braking.",
                   after="Does your formula agree with all three runs? A slope does two things: it pulls the robot forwards, and it presses it less against the ground."),
        Experiment("Find the speed", "The robot brakes with 10 m/s² on the flat floor. From which speed on does it fall?", [button(BRAKE=10.0, SPEED=1.5)],
                   task="Press the button once. Then change only **SPEED** under **Your own values**, between 1.5 and 2.5 m/s. All marks are at the same place of the map, so compare the runs in the table. How exactly can you find the limit?"),
    ],
    live=[Value("speed", "Speed", "m/s", 2), Value("tilt", "Tilt", "°", 1), Value("wheels", "Back wheels")],
    plots=[Plot("Tilt of the robot (only up to 40°)", ["tilt"], unit="°", y=(-10, 40)), Map(MAP, x=(1.2, 13.0), y=(-5.0, 13.6), tracks=[], unit="square", bar=1)],
    results=[Value("end", "End"), Value("limit", "Limit by the formula", "m/s²", 1), Value("tilt", "Largest tilt (90: it lies)", "°", 1), Value("reached", "Speed at the green line", "m/s", 2),
             Value("stopped", "Braking distance", "cm", 0)],
    restart="reload",
)
