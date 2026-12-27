"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Number, Panel, Plot, Value
from tools import BREAKS, CLEANS

FORCE = {"MODE": "force"}

panel = Panel(
    lecture="B2, part 2",
    title="Wipe the glass",
    text="A tool wipes a pane of glass of 80 cm. The drawing says that the glass is flat. In reality it is up to 4 mm higher in one half "
         "and a little lower in the other. The dirt needs at least **8 N**. Above **60 N** the glass breaks.",
    delivered={"MODE": "position", "STIFFNESS": 20000, "PUSH": 2, "FORCE": 15, "DAMPING": 200, "SPEED": 0.10, "END": 0.78},
    parameters=[
        Choice("MODE", "How the force is calculated", ["position", "force"],
               help="position: a virtual spring pulls the tool to a goal. force: always the same force. Both have a brake."),
        Number("STIFFNESS", "Stiffness of the spring", 0, 30000, step=100, unit="N/m", help="Only for the mode \"position\"."),
        Number("PUSH", "Goal of the spring below the drawing", 0, 60, step=1, unit="mm", help="Only for the mode \"position\"."),
        Number("FORCE", "Force", 0, 100, step=1, unit="N", help="Only for the mode \"force\"."),
        Number("DAMPING", "Brake for up and down", 0, 500, step=5, unit="Ns/m", help="200 means: at 0.1 m/s the brake pushes with 20 N."),
        Number("SPEED", "Speed along the glass", 0.02, 1.0, step=0.01, unit="m/s"),
        Number("END", "End of the way", 0.30, 0.90, step=0.01, unit="m", help="The glass ends at 0.80 m."),
    ],
    experiments=[
        Experiment("As delivered", "The spring has 20,000 N/m, its goal lies 2 mm below the drawing. The glass is up to 4 mm higher than drawn. Does it survive?",
                   [("As delivered", {}), ("PUSH = 0", {"PUSH": 0})],
                   answers=["Yes, both times", "Only with PUSH = 0", "No, it breaks both times"],
                   look="the force. The upper line is the limit of the glass.",
                   after="Force = stiffness × way. How much is 20,000 N/m × 0.006 m? And how much is it with PUSH = 0?"),
        Experiment("A softer spring", "2,000 N/m, and the goal lies 8 mm below the drawing. Calculate the force where the glass is as drawn, and where it is 4 mm higher.",
                   [("2,000 N/m, 8 mm", {"STIFFNESS": 2000, "PUSH": 8})], answers=["8 N and 12 N", "16 N and 24 N", "40 N and 60 N"]),
        Experiment("A very soft spring", "With 500 N/m an error of 4 mm changes the force by only 2 N. Is it enough to be soft?",
                   [("500 N/m, 30 mm", {"STIFFNESS": 500, "PUSH": 30}), ("500 N/m, 2 mm", {"STIFFNESS": 500, "PUSH": 2})],
                   answers=["Yes, both clean the glass", "Only with 30 mm", "Only with 2 mm"],
                   after="How far must a spring of 500 N/m be stretched for 15 N?"),
        Experiment("Force control", "Now the program always orders 15 N. Nobody tells it a height. Who decides the height of the tool?",
                   [("15 N", FORCE)], answers=["The drawing", "The glass", "The program"],
                   look="the height of the tool. The glass draws its shape.",
                   after="The force is not exactly 15 N. Which part of the formula adds and takes force while the tool goes up and down?"),
        Experiment("Faster", "Force control again, but five times as fast along the glass. Does the force stay as even as before?",
                   [("SPEED = 0.5", {**FORCE, "SPEED": 0.5})], answers=["Yes", "No, it changes more", "No, the glass breaks"]),
        Experiment("Too far", "The glass ends at 0.80 m, the way at 0.86 m. Force control goes on pushing. How fast does the tool hit the table?",
                   [("END = 0.86", {**FORCE, "END": 0.86}), ("END = 0.86, DAMPING = 10", {**FORCE, "END": 0.86, "DAMPING": 10})],
                   answers=["It stops at the edge", "Slowly, both times", "Slowly, then with more than 1 m/s"],
                   after="In free air the largest speed is FORCE / DAMPING. Why does the tool not reach this speed with DAMPING = 10?"),
        Experiment("The spring over the edge", "The same way with the soft spring of experiment 3 (500 N/m, 30 mm). Does the tool fall onto the table?",
                   [("500 N/m, 30 mm, END = 0.86", {"STIFFNESS": 500, "PUSH": 30, "END": 0.86})], answers=["Yes, slowly", "Yes, fast", "No"],
                   after="What does the spring have that force control does not have?"),
        Experiment("Fast and even", "Force control with SPEED = 0.5: can you bring the smallest and the largest force in the table to 13 and 17 N?",
                   [("Start: SPEED = 0.5", {**FORCE, "SPEED": 0.5})],
                   task="Set the mode \"force\" and SPEED = 0.5 below, the rest as in the program. Changing one more number is enough. "
                        "What happens to the first touch of the glass? Then set END = 0.86, too: how does the fall change?"),
        Experiment("A border", "Force control with END = 0.86, and the tool must not fall onto the table. How deep does it go with a border at 10 mm below the drawing?",
                   [("END = 0.86", {**FORCE, "END": 0.86}), ("END = 0.86, DAMPING = 10", {**FORCE, "END": 0.86, "DAMPING": 10})],
                   answers=["Both stop at about 10 mm", "Deeper with DAMPING = 10", "Both fall onto the table"],
                   task="First write the border into **wipe.py** and save the file. The function **press(planned, height, speed)** gets the planned height, "
                        "the measured height (both in metres, the glass of the drawing has the height 0) and the speed up or down (in m/s). It returns the force in newtons, upwards positive. "
                        "If **height** is less than -0.010, do not push any more: return only the brake. Then press the buttons. They set MODE and END and put all other settings back."),
    ],
    live=[Value("force", "Contact force", "N", 0), Value("height", "Height above the drawing", "mm", 1), Value("cleaned", "Clean", "%", 0)],
    plots=[
        Plot("Contact force", [Line("force", "force", "act")], unit="N", y=(0, 75), marks=[(CLEANS, "clean"), (BREAKS, "breaks")]),
        Plot("Height of the tool", [Line("height", "tool", "think")], unit="mm", y=(-10, 10), marks=[(0, "drawing")]),
    ],
    results=[Value("end", "End"), Value("touch", "First touch", "N", 0), Value("smallest", "Smallest force", "N", 0), Value("largest", "Largest force", "N", 0),
             Value("average", "Average", "N", 0), Value("clean", "Clean", "%", 0)],
    restart="reload",
)
