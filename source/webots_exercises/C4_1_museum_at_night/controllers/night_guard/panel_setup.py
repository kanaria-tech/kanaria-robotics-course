"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Switch, Track, Value, box, line
from tools import MUSEUM, wall_cells, wrong_cells

PLAN = [line(wall, "grey", 1.5) for wall in MUSEUM]              # the real walls and things
MAP = "The museum from above. Amber: wrong wall squares"

panel = Panel(
    lecture="C4, part 1",
    title="The museum at night",
    text="A guard robot drives one round through a small museum of 8 × 6 m. It has no map. It counts its wheels, looks at the walls with a "
         "laser, and draws the map while it drives. Back at its start it says **“I know this place”** and repairs the whole round. You switch these "
         "abilities off, one by one.",
    delivered={"MATCH": True, "CLOSE_LOOP": True, "CELL": 0.05, "HIT": 0.85, "MISS": 0.40, "VISITOR": False, "SEED": 4},
    parameters=[
        Switch("MATCH", "Correct the wheels with the laser", help="Slides every scan onto the scan before. This is scan matching, the front end."),
        Switch("CLOSE_LOOP", "Recognise the start", help="Closes the loop and shares the error over the whole round. This is the back end."),
        Choice("CELL", "Side of one square", {0.05: "5 cm", 0.10: "10 cm", 0.20: "20 cm", 0.40: "40 cm"}),
        Number("HIT", "A beam ends here", 0.0, 4.0, step=0.05, unit="points", help="So many points more for “wall”. Every square has between −4 and 4 points."),
        Number("MISS", "A beam passes through", 0.0, 4.0, step=0.05, unit="points", help="So many points more for “free”."),
        Switch("VISITOR", "A visitor", help="Somebody walks about 1.3 m in front of the robot, from side to side."),
        Number("SEED", "Random numbers", 1, 1000, step=1, help="Another number: other random errors of wheels and laser."),
    ],
    experiments=[
        Experiment("As delivered", "How large is the error of the calculated place at the end of the round?", {},
                   answers=["Smaller than 10 cm", "10 to 50 cm", "Larger than 50 cm"],
                   look="the map in the Webots window, at the moment when the robot is back at its start.",
                   after="Which two things keep the error small? The next experiments switch them off."),
        Experiment("Without the loop", "The robot does not recognise its start. Can you see the difference in the map?",
                   [("CLOSE_LOOP = no", {"CLOSE_LOOP": False})],
                   answers=["Yes, the map is clearly wrong", "Hardly", "No, it is the same map"],
                   look="the corner of the start, in the lower left part of the map.",
                   after="A door is 80 cm wide, a robot 50 cm. How much space is left on each side? Compare this with the error."),
        Experiment("Only the wheels", "No laser for the movement, no loop. Where does the map go wrong first?",
                   [("MATCH = no, CLOSE_LOOP = no", {"MATCH": False, "CLOSE_LOOP": False})],
                   answers=["On the long straight ways", "In the corners", "Everywhere the same"],
                   look="the two ways on the map: the real one, and the one that the robot calculates.",
                   after="The wheels turn a little too far in every metre. Why does a small error of the direction become a large error of the place?"),
        Experiment("Wheels and loop", "Only the wheels, but the robot recognises its start. Can the loop alone save the map?",
                   [("MATCH = no", {"MATCH": False})],
                   answers=["Yes", "Only the end of the round", "No"],
                   look="the curve of the error, at the moment of “I know this place”.",
                   after="The curve makes a jump near the end of the round. How large was the error just before it?"),
        Experiment("A visitor", "Somebody walks in front of the robot. When does the visitor stay in the map as a ghost?",
                   [("MISS = 0.40, as delivered", {"VISITOR": True}), ("MISS = 0.05", {"VISITOR": True, "MISS": 0.05})],
                   answers=["In both runs", "Only with MISS = 0.40", "Only with MISS = 0.05", "Never"],
                   look="the squares behind the visitor in the Webots window.",
                   after="Who takes the points away again, after the visitor has gone on?"),
        Experiment("Other squares", "First: a passing beam counts more than a hit. Then: squares of 20 cm. What happens to the walls?",
                   [("MISS = 1.5", {"MISS": 1.5}), ("CELL = 0.20", {"CELL": 0.20})],
                   answers=["Both maps get thin walls", "First thin walls with holes, then thick ones", "First thick walls, then thin ones with holes"],
                   after="Look at the door posts in the first map. From which direction does the laser see them?"),
    ],
    live=[Value("error", "Error of the place", "cm", 0), Value("turned", "Error of the direction", "°", 1), Value("walls", "Wall squares in the map", "", 0)],
    plots=[
        Map(MAP, x=(-0.9, 8.9), y=(-1.3, 6.8), tracks=[Track("x", "y", "Truth", "sense"), Track("px", "py", "Calculated by the robot", "act")], drawing=PLAN),
        Plot("Error of the place", [Line("error", "error", "act")], unit="cm"),
    ],
    results=[Value("closed", "Loop closed"), Value("end", "Error at the end", "cm", 0), Value("turned", "Direction error at the end", "°", 1),
             Value("average", "Average error on the way", "cm", 0), Value("walls", "Wall squares", "", 0), Value("wrong", "Wrong ones", "%", 0)],
)


def draw_map_on_panel(grid, cell):
    """At the end: the wall squares that the robot has drawn (black), and the wrong ones (amber). Neighbours in a row become one box."""
    drawing, wrong = list(PLAN), set(wrong_cells(grid, cell)[0])
    for cells, colour in ((set(wall_cells(grid)) - wrong, "ink"), (wrong, "power")):
        for i, j in sorted(cells):
            if (i - 1, j) not in cells:
                n = 1
                while (i + n, j) in cells:
                    n += 1
                drawing.append(box(round((i + n / 2) * cell, 3), round((j + 0.5) * cell, 3), round(n * cell, 3), cell, colour))
    panel.draw(MAP, drawing)
