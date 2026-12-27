"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Number, Panel, Plot, Value, box, circle, line, text
from tools import SHELVES, STATIONS

MAP = "The hall from above, at the end of the run"
PLACES = [box(x / 2, y / 2, 0.46, 0.46, "sense") for x, y in SHELVES] + [box(-0.35, y / 2, 0.4, 0.7, "power") for _, y in STATIONS]


def from_above(hall):
    """The map: signs of the one-way roads, robots with their numbers, and the cells that waiting robots want to enter."""
    drawing = list(PLACES)
    for (x, y), (u, v) in hall.signs:
        i, j, k, m = (x + u) / 4, (y + v) / 4, 0.07 * (u - x), 0.07 * (v - y)
        drawing.append(line([(i - k - m, j - m + k), (i + k, j + m), (i - k + m, j - m - k)], "ink", 1.5))
    for r in hall.fleet.robots:
        x, y = r.cell[0] / 2, r.cell[1] / 2
        drawing += [circle(x, y, 0.2, "act" if r.wants else "ok"), text(x, y, str(r.number + 1))]
    for r in hall.fleet.robots:
        if r.wants:                            # an arrow to the cell that it wants to enter, a little to the right of the middle
            x, y = r.cell[0] / 2, r.cell[1] / 2
            i, j = r.wants[0] - r.cell[0], r.wants[1] - r.cell[1]
            at = lambda f, side: (x + f * i + side * j, y + f * j - side * i)
            drawing += [line([at(0.18, 0.08), at(0.36, 0.08)], "act", 4), line([at(0.29, 0.0), at(0.38, 0.08), at(0.29, 0.16)], "act", 3)]
    panel.draw(MAP, drawing)


BOOKED = {"PATHS": "booked"}
OLD = {"ONE_WAY": "old"}
panel = Panel(
    lecture="E1, part 2",
    title="A small warehouse",
    text="Robots fetch boxes from the shelves and bring them to the five packing tables on the left. Twelve orders are always waiting on the list. "
         "The aisles are as wide as **one** robot. **You are the fleet manager:** you choose who fetches which box, and the traffic rule. "
         "How many boxes arrive in 600 steps? In one step a robot drives one cell of half a metre. Loading and unloading take three steps, and the step of the arrival is the first one.",
    delivered={"ROBOTS": 8, "JOBS": "nearest", "PATHS": "blind", "ONE_WAY": False, "ORDERS": 4},
    parameters=[
        Number("ROBOTS", "Number of robots", 1, 24, step=1),
        Choice("JOBS", "Who gets the next box?", {"turn": "in turn", "nearest": "nearest", "auction": "auction", "best": "best sum"},
               help="In turn: the oldest order first. Nearest: each free robot takes the nearest box. Auction: the lowest bid wins. Best sum: the shortest ways for all free robots together."),
        Choice("PATHS", "How do the robots drive?", {"blind": "blind", "booked": "booked"},
               help="Blind: the shortest way, and wait if a robot stands in the next cell. While its packing table is in use, a robot also stays out of the cell in front of it. The robots move one after the other, number 1 first. Booked: every cell is reserved for a certain step."),
        Choice("ONE_WAY", "One-way signs", {False: "no signs", True: "signs", "old": "old signs"}, help="Old signs: the signs of last year. They have a mistake."),
        Number("ORDERS", "Random number for the orders", 1, 100, step=1, help="Another number: other orders. The same values in all five lines: the same run again."),
    ],
    experiments=[
        Experiment("As delivered", "Eight robots, no booked cells and no one-way signs. What happens?", [("8 robots, no rules", {})],
                   answers=["All boxes arrive, slowly", "Robots often wait, but it works", "The hall stands still for ever"],
                   look="the robots in the aisles. After the run, an arrow on the map shows the cell that each waiting robot wants to enter.",
                   after="Who waits for whom? Find two robots that stand face to face."),
        Experiment("Road signs", "Every road gets one direction. Are signs enough?", [("ONE_WAY = signs", {"ONE_WAY": True})],
                   answers=["Yes", "No, it stands still again", "It works, but only a few boxes arrive"], look="the arrows on the map.",
                   after="Signs make the ways longer. Why do so many boxes arrive?"),
        Experiment("Booked cells", "No signs. Each robot books every cell of its trip before it starts. More or fewer boxes than with signs?", [("PATHS = booked", BOOKED)],
                   answers=["More", "About the same", "Fewer"], look="the violet lines on the board in Webots: the booked ways.", after="Find one robot that drives around another one. Who booked first?"),
        Experiment("Sixteen robots", "Twice as many robots. Which rule brings the most boxes?",
                   [("ROBOTS = 16, signs", {"ROBOTS": 16, "ONE_WAY": True}), ("ROBOTS = 16, booked", {**BOOKED, "ROBOTS": 16}),
                    ("ROBOTS = 16, signs and booked", {**BOOKED, "ROBOTS": 16, "ONE_WAY": True})],
                   answers=["Signs", "Booked cells", "Both together"], after="Twice as many robots. Twice as many boxes?"),
        Experiment("More and more robots", "Booked cells, no signs. Draw the curve on paper first: robots to the right, boxes upwards. Where does it become flat?",
                   [(f"ROBOTS = {n}", {**BOOKED, "ROBOTS": n}) for n in (1, 4, 8, 12, 16, 24)], answers=["It is a straight line", "It becomes flatter", "It falls at the end"],
                   after="Compare the cells driven for each box, too. What limits the number of boxes in this hall?"),
        Experiment("Who gets the box?", "Eight robots, booked cells. Which rule is the fastest, and which one is the fairest?",
                   [(f"JOBS = {k}", {**BOOKED, "JOBS": k}) for k in ("turn", "nearest", "best")], answers=["The same rule is both", "Two different rules"],
                   look="the columns “Longest wait” and “Oldest open order”. In a narrow window, move the table to the left.", after="Which box waits, if a robot always takes the nearest one?"),
        Experiment("Write a better bid", "An auction gives out the jobs. As delivered, a robot bids only its way to the box. Can you be fast **and** fair?",
                   [("the auction with my bid", {**BOOKED, "JOBS": "auction"})],
                   task="Open **controllers/fleet/fleet.py** and change the function **bid(robot, box)**. It gives back a number, and the lowest one wins. First improvement: a busy robot "
                        "says when it will be free (**robot.free_in**, estimated steps, without waiting and detours). Second improvement: an old order gets a discount (**box.age**, in steps). Save the file, then press the button.",
                   after="Look at both columns, “Longest wait” and “Oldest open order”. The first one counts only the boxes that arrived. Does your bid help the box that waits the longest?"),
        Experiment("Which sign is missing?", "The signs of last year have a mistake. Two robots can still meet face to face, but where? And in which runs does the hall stand still?",
                   [("Old signs, 8 robots", OLD), ("Old signs, 8 robots, ORDERS = 9", {**OLD, "ORDERS": 9}), ("Old signs, 16 robots", {**OLD, "ROBOTS": 16})],
                   answers=["In all three", "Only with 16 robots", "In two of the three"],
                   look="the arrows on the map. Between which two rows is an arrow missing?",
                   after="The first run looks fine, and the same arrows are missing. How many tests does a hall need before you trust it?"),
    ],
    live=[Value("step", "Step (of 600)", "", 0), Value("boxes", "Boxes delivered", "", 0), Value("waiting", "Robots that wait now", "", 0)],
    plots=[
        Map(MAP, x=(-0.8, 6.8), y=(-0.3, 6.3), tracks=[], drawing=PLACES),
        Plot("Boxes delivered (Webots shows 5 steps in 1 second)", ["boxes"], unit="boxes"),
    ],
    results=[Value("boxes", "Boxes", "", 0), Value("stuck", "Hall stands still since step", "", 0), Value("ring", "Robots that block each other", "", 0),
             Value("wait", "Longest wait", "steps", 0), Value("open", "Oldest open order", "steps", 0), Value("driven", "Cells driven for each box", "", 1)],
)
