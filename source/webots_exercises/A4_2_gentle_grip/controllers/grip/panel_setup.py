"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Value
from tools import MAP

panel = Panel(
    lecture="A4, part 2",
    title="Gentle grip",
    text="A hand with two fingers lifts five things, one after the other. Too little force: the thing **slips** out of the hand. "
         "Too much force: it **breaks**. You choose the rule that decides how hard each finger presses.",
    delivered={"RULE": "constant", "FORCE": 10.0, "SAFETY": 1.5, "START": 1.0, "GAIN": 3000.0, "ACCELERATION": 2.0, "LESS_FRICTION": 0.0},
    parameters=[
        Choice("RULE", "Rule for the force", {"constant": "constant", "formula": "formula", "reflex": "reflex"},
               help="Constant: the same force for all. Formula: calculated from mass and friction. Reflex: more force while the thing slips."),
        Number("FORCE", "Force", 0.0, 400.0, step=1.0, unit="N", help="Only for the rule “constant”."),
        Number("SAFETY", "Safety factor", 0.5, 4.0, step=0.1, help="Only for “formula”: this many times the smallest force."),
        Number("START", "First force", 0.0, 20.0, step=0.5, unit="N", help="Only for “reflex”. With less than 1 N the fingers close too slowly."),
        Number("GAIN", "Force for each metre of slip", 0.0, 100000.0, step=500.0, unit="N/m", help="Only for “reflex”."),
        Number("ACCELERATION", "Acceleration of the hand", 0.5, 20.0, step=0.5, unit="m/s²", help="How quickly the hand speeds up when it starts upwards."),
        Number("LESS_FRICTION", "The table is wrong by", 0.0, 0.5, step=0.05, help="0.2: the real things have 20% less friction than the table of the robot says."),
    ],
    experiments=[
        Experiment("As delivered: 10 newtons for all", "How many of the five things survive?", {}, answers=["1", "3", "5"],
                   look="the hand, and the board behind it.", after="One thing breaks and one is dropped. Which of them needs more force, and which needs less?"),
        Experiment("Another force for all", "Can one force lift all five?", [{"FORCE": 4.0}, {"FORCE": 70.0}], answers=["Yes, between 10 and 70 N", "Yes, but above 70 N", "No"],
                   after="Look at the rows of the cup and of the steel block on the map. Is there a force that is right for both?"),
        Experiment("The formula", "The robot takes mass and friction from a table and calculates the smallest force. Is exactly this force enough? What if the real friction is 20% less?",
                   [("SAFETY 1.0", {"RULE": "formula", "SAFETY": 1.0}), ("SAFETY 1.0, 20% less friction", {"RULE": "formula", "SAFETY": 1.0, "LESS_FRICTION": 0.2}),
                    ("SAFETY 1.5, 20% less friction", {"RULE": "formula", "SAFETY": 1.5, "LESS_FRICTION": 0.2}), ("SAFETY 2.0, 20% less friction", {"RULE": "formula", "SAFETY": 2.0, "LESS_FRICTION": 0.2})],
                   answers=["Enough in both cases", "Enough only if the table is right", "Never enough"],
                   after="What does the safety factor protect against? Why can it not be as large as you like?"),
        Experiment("A quick hand", "10 newtons for all, but the hand starts with 8 m/s² instead of 2. How many survive now?", [("8 m/s²", {"RULE": "constant", "FORCE": 10.0, "ACCELERATION": 8.0})],
                   answers=["1", "3", "5"], after="Calculate the smallest force for the wooden block again, now with 8 m/s²."),
        Experiment("The reflex", "Now the hand knows neither mass nor friction. It only feels the slip. Can it still lift all five?",
                   [(f"GAIN {gain:,}", {"RULE": "reflex", "GAIN": float(gain)}) for gain in (1000, 3000, 10000)], answers=["Yes, with each GAIN", "Only with a large GAIN", "No"],
                   look="the curve of the force: it grows only while the thing slips.", after="How far must the steel block slip before the force is large enough? Divide the missing force by GAIN."),
        Experiment("The reflex in a hurry", "The reflex with GAIN 3,000, but the hand starts with 8 m/s². How many of the five survive now?", [("GAIN 3,000 with 8 m/s²", {"RULE": "reflex", "GAIN": 3000.0, "ACCELERATION": 8.0})],
                   answers=["5", "4", "3 or less"], after="Experiment 5 with GAIN 3,000 is the same hand with 2 m/s². What happened to the cup?"),
        Experiment("The late reflex", "A real sensor needs time. The hand now feels the slip 48 milliseconds late. Is there a GAIN that still saves all five?", [],
                   task="Write three lines in **grip.py**. In the loop at the end, before gripper.lift(...): late = [0.0] * 12. As first lines in the function: "
                        "late.append(slip_speed) and slip_speed = late.pop(0). These are 12 steps of 4 milliseconds. Save the file, press "
                        "**Back to the values in the program**, choose “reflex” and try several values of GAIN."),
    ],
    live=[Value("thing", "In the hand"), Value("force", "Ordered force per finger", "N", 2), Value("slip", "Slipped", "mm", 0)],
    plots=[
        Plot("The hand over time", [Line("force", "ordered force in N", "power"), Line("slip", "slip in mm", "think")]),
        Map(MAP, x=(-4.0, 9.2), y=(-2.5, 7.1), tracks=[], unit="doubling", bar=1),
    ],
    results=[Value("fine", "Fine (of 5)", "", 0), Value("broken", "Broken"), Value("dropped", "Dropped"), Value("slip", "Largest slip of the fine ones", "mm", 0),
             Value("forces", "Largest ordered force: cup / egg / wood / bottle / steel")],
    restart="reload",
)
