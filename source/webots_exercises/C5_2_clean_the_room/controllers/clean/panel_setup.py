"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Number, Panel, Plot, Switch, Track, Value
from tools import MAP, furniture

NEAREST = {"PLAN": "nearest", "DIRECTION": 0}

panel = Panel(
    lecture="C5, part 2",
    title="Clean the room",
    text="A round robot with a brush of **30 cm** cleans a room of 5 × 4 m with a cupboard and a chest. The floor is a screen: light green was cleaned "
         "once, darker and blue again and again, grey is dirty. As delivered, the robot has **no plan**: it drives straight on, and if something is in the way it turns "
         "to a random direction that is free. A perfect robot, without turns and without a second visit, would need **113 seconds**. Press **Fast** at the top if you do not want to wait.",
    delivered={"PLAN": "random", "DIRECTION": 90, "SPACING": 0.30, "EDGES": False, "POSITION_ERROR": 0.0, "SECONDS": 300, "LUCK": 4},
    parameters=[
        Choice("PLAN", "Plan", {"random": "By chance", "lanes": "Lanes, one after the other", "yours": "Lanes, in the order of your next_lane()", "nearest": "Lanes, the nearest one first"}),
        Choice("DIRECTION", "Direction of the lanes", {90: "From bottom to top", 0: "From left to right"}, help="This and the next three values are only for lanes."),
        Number("SPACING", "From one lane to the next", 0.10, 0.50, step=0.01, unit="m", help="The brush is 0.30 m wide."),
        Switch("EDGES", "At the end along all walls", help="Only if the battery is not empty."),
        Number("POSITION_ERROR", "Error of the position", 0.0, 0.10, step=0.01, unit="m",
               help="Each lane lies up to this far beside its place, because the robot does not know its position exactly."),
        Number("SECONDS", "Battery", 60, 1800, step=60, unit="s"),
        Number("LUCK", "Luck", 0, 1000, step=1, help="Another number: other turns by chance, and other errors of the position. Lanes without an error do not change."),
    ],
    experiments=[
        Experiment("By chance", "How much of the floor is clean when the battery is empty after 300 seconds? And when is it 90%?",
                   [("300 s", {}), ("1200 s", {"SECONDS": 1200})],
                   answers=["About half", "About 80%", "More than 90%"],
                   look="the curve of the clean floor.",
                   after="Look at the run with 1200 s. How long did the first half of the floor take, and how long the step from 80% to 90%? Why?"),
        Experiment("In lanes", "Each lane is driven once, and the lanes lie side by side. How many seconds does the robot need?",
                   [("from bottom to top", {"PLAN": "lanes"}), ("from left to right", {"PLAN": "lanes", "DIRECTION": 0})],
                   answers=["Up to 150 s", "150 to 200 s", "More than 200 s"],
                   look="the way from the end of one lane to the beginning of the next one.",
                   after="Where does the robot lose the time? Nothing is wrong with the lanes."),
        Experiment("The nearest lane first", "The same lanes, but the robot always takes the nearest one next. How many seconds does this save?",
                   [("your next_lane()", {"PLAN": "yours", "DIRECTION": 0}), ("our solution", NEAREST)],
                   answers=["About 10 s", "About 50 s", "More than 100 s"],
                   task="Write the function **next_lane(todo, x, y)** in clean.py. It gets the list of the lanes that are left and the place of the robot. "
                        "It gives back the lane whose nearest end is nearest to the robot, and this end first. Do not change the list. Save the file, then run your function.",
                   after="Compare with \"from left to right\" of experiment 2. Is the nearest lane always the best choice? Look at the end of the way."),
        Experiment("Along the walls", "The brush does not reach a strip at the walls. What does one round along all walls cost, and what does it bring?",
                   [("along the walls", {**NEAREST, "EDGES": True})],
                   answers=["Less than 20 s", "About 50 s", "More than 100 s"],
                   after="Compare with \"our solution\" of experiment 3. In which building would you pay for the last percent?"),
        Experiment("Fewer lanes", "The lanes are 35 cm apart, and the brush is 30 cm wide. What do you see on the floor?",
                   [("35 cm", {**NEAREST, "SPACING": 0.35})],
                   answers=["Nothing, the robot is only faster", "A few dirty places", "Dirty strips between the lanes"],
                   after="Compare with \"our solution\" of experiment 3. How many seconds did the robot save? What does the column \"Dirty in the middle\" say?"),
        Experiment("A wrong position", "Each lane may lie 4 cm beside its place. How far apart may the lanes be, so that no strip stays dirty?",
                   [("30 cm", {**NEAREST, "POSITION_ERROR": 0.04}), ("26 cm", {**NEAREST, "POSITION_ERROR": 0.04, "SPACING": 0.26}),
                    ("26 cm, other luck", {**NEAREST, "POSITION_ERROR": 0.04, "SPACING": 0.26, "LUCK": 3}),
                    ("22 cm", {**NEAREST, "POSITION_ERROR": 0.04, "SPACING": 0.22})],
                   answers=["30 cm", "26 cm", "22 cm"],
                   look="the orange strips between the lanes, after the run. \"Dirty in the middle\" counts places more than 32 cm away from walls and furniture.",
                   after="Try more numbers for **Luck**, with 26 cm and with 22 cm. How many runs do you need before you trust a spacing?"),
    ],
    live=[Value("clean", "Clean", "%", 0), Value("driven", "Driven", "m", 0), Value("turns", "Turns", "", 0)],
    plots=[
        Map(MAP, x=(-0.1, 5.1), y=(-0.4, 4.1), tracks=[Track("x", "y", "Way of the robot", "ink")], drawing=furniture()),
        Plot("Clean floor", ["clean"], unit="%", y=(0, 100), marks=[(90, "90%")]),
    ],
    results=[Value("clean", "Clean", "%", 1), Value("time", "Time", "s", 0), Value("dirty", "Dirty in the middle", "cm²", 0), Value("driven", "Driven", "m", 0),
             Value("ninety", "90% clean after", "s", 0), Value("turns", "Turns", "", 0)],
)
