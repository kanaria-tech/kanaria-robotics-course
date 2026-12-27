"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Number, Panel, Plot, Switch, Track, Value
from tools import MAP, drawing

panel = Panel(
    lecture="C5, part 1",
    title="Through the labyrinth",
    text="A robot with a radius of **13 cm** plans a way from the teal disc to the green disc, then it drives. The floor of the hall has 60 × 40 "
         "= 2,400 cells and is a screen. It shows every cell that the search looks at, the plan, and in white where the robot really drove. "
         "As delivered, the search is **Dijkstra**, and the plan may pass a wall as closely as the cells allow. No margin here protects people.",
    delivered={"MARGIN": 0.0, "HEURISTIC": "none", "WEIGHT": 1.0, "FEAR": 0.0, "DIAGONAL": True, "SURPRISE": False},
    parameters=[
        Number("MARGIN", "Margin at the walls", 0.0, 0.8, step=0.01, unit="m",
               help="A cell is blocked if its centre is closer to a wall than this."),
        Choice("HEURISTIC", "The guess of the search", {"none": "None (Dijkstra)", "euclid": "Straight line (euclid)", "octile": "Octile", "manhattan": "Manhattan"}),
        Number("WEIGHT", "Weight of the guess", 0.0, 10.0, step=0.1, help="Multiplies the guess. Without a guess it changes nothing."),
        Number("FEAR", "Extra price near the walls", 0.0, 50.0, step=0.5,
               help="With 5, a cell right beside a wall costs five times as much as a free one, and 25 cm from a wall almost twice as much. "
                    "From 30 cm on there is no extra price."),
        Switch("DIAGONAL", "Diagonal steps", help="No: only up, down, left and right."),
        Switch("SURPRISE", "A box in the narrow door", help="The box is not on the map. The robot sees it from 60 cm away."),
    ],
    experiments=[
        Experiment("How large must the margin be?", "The robot has a radius of 13 cm. Which of these margins is the first one that works?",
                   [("no margin", {}), ("10 cm", {"MARGIN": 0.10}), ("15 cm", {"MARGIN": 0.15}), ("20 cm", {"MARGIN": 0.20})],
                   answers=["No margin", "10 cm", "15 cm", "20 cm"],
                   look="the amber plan, and the way that the robot really drove, at the corners of the walls.",
                   after="With 15 cm the plan passes every corner at 15 cm, and the robot needs 13 cm. Where does it lose the other two centimetres?"),
        Experiment("Even safer", "The narrow door is 50 cm wide. What happens to it when the margin grows?",
                   [("25 cm", {"MARGIN": 0.25}), ("30 cm", {"MARGIN": 0.30}), ("70 cm", {"MARGIN": 0.70})],
                   answers=["The robot always takes the door", "The door closes with 25 cm", "The door closes with 30 cm"],
                   after="How much longer is the way when the door is closed? And what is wrong with 70 cm?"),
        Experiment("Four guesses", "The margin is 20 cm. Which guess needs the fewest cells, and is the way still as short?",
                   [("none", {"MARGIN": 0.20}), ("euclid", {"MARGIN": 0.20, "HEURISTIC": "euclid"}),
                    ("octile", {"MARGIN": 0.20, "HEURISTIC": "octile"}), ("manhattan", {"MARGIN": 0.20, "HEURISTIC": "manhattan"})],
                   answers=["Euclid, just as short", "Octile, just as short", "Manhattan, just as short", "Manhattan, but longer"],
                   after="Diagonal steps are allowed. Which of the guesses can be too high? Then nobody promises you the shortest way."),
        Experiment("In a hurry", "The guess counts more than the way so far. How much longer does the way become?",
                   [("weight 1.5", {"MARGIN": 0.20, "HEURISTIC": "octile", "WEIGHT": 1.5}), ("weight 2", {"MARGIN": 0.20, "HEURISTIC": "octile", "WEIGHT": 2.0}),
                    ("weight 5", {"MARGIN": 0.20, "HEURISTIC": "octile", "WEIGHT": 5.0})],
                   answers=["Not longer", "Up to 1 m longer", "More than 1 m longer"],
                   after="The search saves milliseconds. How many seconds does the robot need for the longer way?"),
        Experiment("Keep away from walls", "Cells near a wall cost more. How much longer is the way, and how much farther from the walls?",
                   [("extra price 2", {"MARGIN": 0.20, "HEURISTIC": "octile", "FEAR": 2.0}), ("extra price 5", {"MARGIN": 0.20, "HEURISTIC": "octile", "FEAR": 5.0}),
                    ("extra price 20", {"MARGIN": 0.20, "HEURISTIC": "octile", "FEAR": 20.0})],
                   answers=["Much longer, hardly farther away", "A little longer, clearly farther away", "The same way as before"],
                   after="Compare with the run \"octile\" of experiment 3. Which of the two plans would you give to a robot that does not know exactly where it is?"),
        Experiment("A box in the door", "Somebody has put a box into the narrow door, and it is not on the map. What does the robot do?",
                   {"MARGIN": 0.20, "HEURISTIC": "octile", "SURPRISE": True},
                   answers=["It crashes into the box", "It stops and stays there", "It plans again and takes another way"],
                   look="the floor at the moment when the robot sees the box.",
                   after="The second search begins again from zero. How many cells did the two searches look at together? Compare with the long way of experiment 2."),
    ],
    live=[Value("cells", "Cells the search looked at", "", 0), Value("gap", "Gap now", "cm", 0), Value("driven", "Driven", "m", 1)],
    plots=[
        Map(MAP, x=(-0.1, 6.1), y=(-0.4, 4.1), tracks=[Track("x", "y", "Where the robot really drove", "ink")], drawing=drawing()),
        Plot("Gap between the edge of the robot and the nearest wall or box", ["gap"], unit="cm", marks=[(0, "it touches")]),
    ],
    results=[Value("end", "End"), Value("time", "Drive", "s", 1), Value("cells", "Cells looked at", "", 0), Value("gap", "Smallest gap", "cm", 0),
             Value("planned", "Planned way in m"), Value("driven", "Driven", "m", 2)],
)
