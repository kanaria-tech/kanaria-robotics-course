"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Numbers, Panel, Plot, Track, Value

PAPER = "The paper from above (thick grey line: the plan)"

panel = Panel(
    lecture="A2, part 1",
    title="Teach an arm to draw",
    text="An arm with two joints draws a heart. The program knows the picture. **Inverse kinematics** gives it the two angles that "
         "bring the pen to each point. The links are 20 cm and 15 cm long, so the arm reaches 35 cm from its shoulder.",
    delivered={"ELBOW": 1, "CENTRE": (0.22, 0.0), "SECONDS": 20.0, "L1": 0.20, "L2": 0.15},
    parameters=[
        Choice("ELBOW", "Which of the two answers?", {1: "1 (elbow on the right)", -1: "-1 (elbow on the left)"}),
        Numbers("CENTRE", "Middle of the drawing", parts=[("x, forwards", 0.10, 0.36, 0.01), ("y, to the left", -0.12, 0.12, 0.01)], unit="m",
                help="Seen from the shoulder. The paper stays where it is."),
        Number("SECONDS", "Time for the drawing", 0.5, 40.0, step=0.5, unit="s"),
        Number("L1", "Length of link 1 in the program", 0.15, 0.25, step=0.005, unit="m", help="The real link always has 0.20 m."),
        Number("L2", "Length of link 2 in the program", 0.10, 0.20, step=0.005, unit="m", help="The real link always has 0.15 m."),
    ],
    experiments=[
        Experiment("The other elbow", "For each point of the heart there are two answers. What changes if the program takes the other one?",
                   [("as delivered", {}), ("the other answer", {"ELBOW": -1})],
                   answers=["Both change", "Only the drawing changes", "Only the arm looks different"],
                   look="the arm in the 3D view, and the drawing on the paper.",
                   after="Which of the two would you take if a cup stood on the left side of the table?"),
        Experiment("Further away", "The drawing moves 8 cm away from the arm. Which part of the heart gets lost?",
                   {"CENTRE": (0.30, 0.0)}, answers=["The tip", "The two round ends", "Nothing"],
                   look="the edge of the reach on the map, and what the pen does there.",
                   after="The pen waits at the edge while the plan goes on. How far apart are they when the plan comes back?"),
        Experiment("Faster", "The same heart in 5, 2 and 1 seconds. When does it lose its shape?",
                   [("5 seconds", {"SECONDS": 5.0}), ("2 seconds", {"SECONDS": 2.0}), ("1 second", {"SECONDS": 1.0})],
                   answers=["At 5 seconds", "At 2 seconds", "Only at 1 second", "Never"],
                   look="the shape on the map, and the distance below it. A pen that is late, but on the right line, has a distance, too.",
                   after="Look at the fastest joint in the table. The motors can do 3 rad/s."),
        Experiment("A wrong length", "The program now has 21 cm for link 1. The real link still has 20 cm. What distance will the program compute, and what will you see on the paper?",
                   {"L1": 0.21}, answers=["A large distance, and a bad drawing", "A small distance, and a good drawing", "A small distance, and a heart in the wrong place"],
                   look="the two lines on the map: the pen as the program computes it, and the pen seen from outside.",
                   after="The program checks its work with the same length that it used for the plan. Who could find the mistake?"),
        Experiment("Your own drawing", "A letter, a star, a flower: will it fit into the reach of the arm?", [],
                   task="Write your picture into the function **drawing(s)** in **draw.py** and save the file. Press **Back to the values in the program**, then **Run with these "
                        "values**. The function gets **s**, which goes from 0 to 1, and gives back a point (x, y) in metres. The pen draws one line, without lifting. "
                        "The README has an example for letters."),
    ],
    live=[Value("error", "Plan to pen, by the program", "mm", 1), Value("real", "Plan to pen, from outside", "mm", 1), Value("joint", "Faster joint", "rad/s", 1)],
    plots=[
        Map(PAPER, x=(-20, 20), y=(-7, 43), unit="cm",
            tracks=[Track("pen_x", "pen_y", "Pen, seen from outside", "think"), Track("hand_x", "hand_y", "Pen, computed by the program", "sense")]),
        Plot("Distance between plan and pen", [Line("real", "Pen, seen from outside", "think"), Line("error", "Pen, computed by the program", "sense")], unit="mm"),
    ],
    results=[Value("error", "Largest distance, by the program", "mm", 1), Value("real", "Largest distance, from outside", "mm", 1),
             Value("without", "Points without an answer", "%", 2), Value("joint", "Fastest joint while drawing", "rad/s", 1)],
    restart="reload",
)
