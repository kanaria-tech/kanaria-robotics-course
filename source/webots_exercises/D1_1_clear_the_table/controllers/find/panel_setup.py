"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Map, Number, Panel, Value
from tools import MAP, THINGS

OF = f"of {len(THINGS)}"
BEST = {"GAP": 0.008, "TOLERANCE": 0.003, "TOP": 0.006}

panel = Panel(
    lecture="D1, part 1",
    title="Clear the table",
    text="A depth camera takes **one** picture of a table with seven things. The program looks for the table, takes it away, and puts "
         "neighbouring points into groups. A suction arm then comes down once for each group and carries what it holds into a box. "
         "Two cubes stand only 12 mm apart, and the bank card is 4 mm thick.",
    delivered={"GAP": 0.015, "TOLERANCE": 0.010, "TOP": None, "TRIES": 50, "TILT_ERROR": 0.0, "SEED": 1, "SMALLEST": 25},
    parameters=[
        Number("GAP", "Gap between two things", 0.002, 0.05, step=0.001, unit="m",
               help="0.008 m are 8 mm. The side of small cubes: points in neighbouring cubes belong together."),
        Number("TOLERANCE", "Tolerance: closer to the plane is table", 0.001, 0.03, step=0.001, unit="m", help="0.003 m are 3 mm."),
        Number("TOP", "Touch the middle of the highest points", 0.001, 0.1, step=0.001, unit="m", off="touch the middle of all points",
               help="0.006: only the points of the highest 6 mm of each group count."),
        Number("TRIES", "Guesses for the table", 1, 200, step=1),
        Number("TILT_ERROR", "Error in the angle of the camera", -5.0, 5.0, step=0.5, unit="°",
               help="The camera looks down by 47°. With 1° the program calculates with 48°."),
        Number("SEED", "Random numbers", 1, 1000, step=1, help="Another number: other guesses for the table."),
        Number("SMALLEST", "Smallest group", 10, 200, step=5, unit="points", help="Smaller groups are thrown away."),
    ],
    experiments=[
        Experiment("The gap", "The two cubes stand 12 mm apart. With which gap do they come apart?",
                   [("15 mm, as delivered", {}), ("8 mm", {"GAP": 0.008}), ("5 mm", {"GAP": 0.005}), ("30 mm", {"GAP": 0.030})],
                   answers=["Only with 5 mm", "With 8 and with 5 mm", "With all but 30 mm", "Never"],
                   look="the colours of the dots: one colour, one group. After five groups the colours begin again. A cross marks each place that the arm touches.",
                   after="How many groups are on the tin can with 5 mm? The camera sees its top and its front."),
        Experiment("The tolerance", "The bank card is 4 mm thick. Which tolerance brings more things into the box?",
                   [("3 mm", {"GAP": 0.008, "TOLERANCE": 0.003}), ("1 mm", {"GAP": 0.008, "TOLERANCE": 0.001})],
                   answers=["1 mm, more precise is better", "3 mm", "No difference"],
                   after="The camera has noise of about 1 mm. What does the program see on an empty piece of the table?"),
        Experiment("Where to touch", "The camera looks from the front, so it also sees front sides. Now only the highest 6 mm of each group count. "
                   "Which thing is saved by this?", BEST, answers=["The milk carton", "The ball", "The bank card", "None"],
                   after="Look at the crosses. How far are they from the middle of the things now?"),
        Experiment("Few guesses", "The number behind the guesses starts other random numbers. How often does it go well?",
                   [(f"{n} guess{'es' if n > 1 else ''}, random numbers {s}", {**BEST, "TRIES": n, "SEED": s}) for n in (3, 1) for s in (1, 2, 3)],
                   answers=["Always", "Most of the time with 3, seldom with 1", "Never"],
                   after="With random numbers 1, one guess is enough. Would you leave a robot alone with this program?"),
        Experiment("A wrong camera angle", "The program does not know exactly how the camera hangs. How many degrees of error can you afford?",
                   [(f"{t:g}°", {**BEST, "TILT_ERROR": t}) for t in (0.5, 1.0, 2.0, 3.0)],
                   answers=["Half a degree", "1 degree", "2 degrees", "3 degrees"],
                   look="the coloured dots and the grey things below them. The things are drawn where they really are.",
                   after="There are seven groups at all four angles, and they look right. How would you find this mistake on a real robot?"),
        Experiment("The second step", "With random numbers 6 the bank card is lost. Do more guesses bring it back?",
                   [("50 guesses, random numbers 6", {**BEST, "SEED": 6}), ("200 guesses, random numbers 6", {**BEST, "TRIES": 200, "SEED": 6})],
                   answers=["Yes", "No"],
                   after="A plane that is tilted a little also collects points of the card, and wins the vote. The second step repairs this.",
                   task="Now write the second step of topic D1.1. At the end of **find_table** in find.py, instead of `return best`: make a list of "
                        "**all** points that are closer to the best plane than TOLERANCE, and return `plane_near(this list)`. Add plane_near to the "
                        "import from tools at the top. Save the file and run both again."),
    ],
    live=[Value("above", "Points above the table", "", 0), Value("groups", "Groups", "", 0), Value("box", "In the box", OF, 0)],
    plots=[Map(MAP, x=(-40, 40), y=(-25, 25), tracks=[], unit="cm")],
    results=[Value("groups", "Groups", "", 0), Value("box", "In the box", OF, 0), Value("farthest", "Farthest touch from the middle of a thing", "mm", 0),
             Value("missed", "Touched nothing", "", 0), Value("rest", "Still on the table")],
    restart="reload",
)
