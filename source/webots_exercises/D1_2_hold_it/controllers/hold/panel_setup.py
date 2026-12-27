"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Line, Map, Number, Panel, Plot, Value
from tools import MAP, TURNED

BOTH = {"ANGLE": 1.0, "ARM": 1.0}
ALL = {**BOTH, "ROOM": 2.0}

panel = Panel(
    lecture="D1, part 2",
    title="Where do I hold it?",
    text="A hand with two fingers takes six flat things, one after the other. It closes, lifts and shakes. For each thing the program looks at "
         "many **random grasps**, gives marks to each one, and tries the grasp with the highest score. You decide what costs marks: a crooked finger "
         "(**angle**), a line far from the heavy middle, the centre of mass (**arm**), and what brings marks: distance to the next corner (**room**).",
    delivered={"ANGLE": 0.0, "ARM": 0.0, "ROOM": 0.0, "FRICTION": 0.5, "FORCE": 15.0, "ERROR": 0.0, "NUMBER": 400, "SET": 0},
    parameters=[
        Number("ANGLE", "Marks lost for each degree of the angle", 0.0, 10.0, step=0.1, help="0: the angle does not count."),
        Number("ARM", "Marks lost for each mm of the arm", 0.0, 10.0, step=0.1, help="0: the arm does not count."),
        Number("ROOM", "Marks won for each mm of room", 0.0, 10.0, step=0.1, help="Up to 20 mm. More room brings no more marks."),
        Number("FRICTION", "Friction between finger and thing", 0.05, 1.2, step=0.05, help="0.5 is about rubber on wood."),
        Number("FORCE", "Planned push of each finger", 1.0, 100.0, step=1.0, unit="N", help="10 N is about the weight of 1 kg."),
        Number("ERROR", "The hand arrives beside the plan", -20.0, 20.0, step=1.0, unit="mm", help="Above 0: nearer to you. Below 0: farther away."),
        Number("NUMBER", "Random grasps for each thing", 1, 2000, step=1),
        Number("SET", "Set of random grasps", 0, 1000, step=1, help="Another number: other random grasps."),
    ],
    experiments=[
        Experiment("Only the angle", "Without marks the first random grasp wins. Then only the angle counts. Which thing is still lost?",
                   [("no marks, as delivered", {}), ("only the angle", {"ANGLE": 1.0})],
                   answers=["The hammer", "The angle iron", "The slice of cake", "None"],
                   look="the orange line between the fingers, and the black dot, the heavy middle. The thin lines are 40 of the 400 random grasps.",
                   after="How far from its heavy middle was the lost thing taken? You find the numbers under **What the program prints**."),
        Experiment("Also the arm", "Will all six be held if both numbers count?", [("angle and arm", BOTH), ("only the arm", {"ARM": 1.0})],
                   answers=["Yes, with both", "Yes, the arm alone is enough", "No"],
                   after="What goes wrong if only the arm counts? Look at the angle iron."),
        Experiment("A hand with an error", "The hand arrives 8 mm beside the plan. Which things are lost, and does room help? If the hand finds no space, the map "
                   "shows the open fingers.",
                   [("8 mm, angle and arm", {**BOTH, "ERROR": 8.0}), ("8 mm, also room", {**ALL, "ERROR": 8.0}),
                    ("8 mm to the other side, angle and arm", {**BOTH, "ERROR": -8.0})],
                   answers=["Nothing changes", "Some are lost, and room helps", "Some are lost, and room does not help"],
                   after="Compare the places of the fingers. What did the marks for room change? And why is one run with an error not enough to judge a grasp?"),
        Experiment("More force", "Only the angle counts, as in experiment 1. Can force replace a good place?",
                   [(f"{f} N", {"ANGLE": 1.0, "FORCE": float(f)}) for f in (8, 30, 60)],
                   answers=["Yes, at the end all six are held", "No, the hammer is always lost"],
                   after="60 N is the weight of 6 kg on the area of a finger tip. For which of the six things is this a bad idea?"),
        Experiment("Slippery things", "Angle, arm and room count, and the friction gets smaller. Which thing is lost first?",
                   [(f"friction {m:g}", {**ALL, "FRICTION": m}) for m in (0.35, 0.2)],
                   answers=["The book", "The hammer and the cake", "The puck", "The nut"],
                   after="The friction cone has the angle whose tangent is the friction: 19° for 0.35 and 11° for 0.2. How crooked do the fingers press on the cake? "
                         "Read it under **What the program prints**."),
        Experiment("Other random grasps", "Experiment 1 again, only the angle counts, but with other random grasps. How many things are held?",
                   [(f"set {s}", {"ANGLE": 1.0, "SET": s}) for s in (1, 2, 3, 9)],
                   answers=["Always 5, as before", "Sometimes fewer"],
                   after="Repeat it with angle, arm and room. What can you say after one run, and what after ten?"),
        Experiment("The slippery slice of cake", "The sides of the cake lean by 18°. The cone has 19° with a friction of 0.35, and 17° with 0.3. When does more force help?",
                   [(f"friction {m:g}, {f} N", {"ANGLE": 1.0, "ARM": 0.1, "FRICTION": m, "FORCE": float(f)}) for m in (0.35, 0.3) for f in (15, 60)],
                   answers=["Always", "Only inside the cone, with 0.35", "Never"],
                   look="the cake. Here one mm of arm costs only 0.1 marks, so that the straightest grasp wins.",
                   after="What would you take instead of two fingers to lift a slice of cake?",
                   task="Can a score find this grasp by itself? The function **score** in hold.py may use the constant **FRICTION**: `degrees(atan(FRICTION))` "
                        "is the angle of the cone (first line of the file: `from math import atan, degrees`). Take 1,000 marks from every grasp outside the cone. "
                        "Run it with 1, 1 and 2 marks, friction 0.35 and 60 N, before and after your change. How crooked is the grasp on the cake?"),
    ],
    live=[Value("thing", "Now"), Value("turned", "Turned in the hand", "°", 0), Value("held", "Held so far", "of 6", 0)],
    plots=[Map(MAP, x=(-40, 40), y=(-24, 20), tracks=[], unit="cm"),
           Plot("How far has the thing turned in the hand?", [Line("turned", "turned", "act")], unit="°", y=(0, 120), marks=[(TURNED, "lost")])],
    results=[Value("held", "Held", "of 6", 0), Value("lost", "Lost")],
    restart="reload",
)
