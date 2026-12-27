"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Map, Number, Panel, Plot, Switch, Track, Value, circle, line, text

MAP = "Seen from above"
BALES = [circle(x, y, r, "power") for x, y, r in ((-1.6, 0.35, 0.6), (1.9, -1.1, 0.5), (2.2, 1.7, 0.5))]
FENCES = [line([(-8.2, y), (10.2, y)], "grey", 3) for y in (-3.85, 3.85)]
FIELD = [line([(6, -3.7), (6, 3.7)], "power", 5), text(6.9, 3.3, "goal")] + FENCES + BALES



def runs(*changes):
    """One button for each change."""
    return [(", ".join(f"{k} = {'yes' if v is True else v}" for k, v in c.items()) or "10 robots, 3 guides", c) for c in changes]


panel = Panel(
    lecture="E1, part 1",
    title="A flock with a bad radio",
    text="Ten robots cross a field together. Every robot runs the **same program**. It hears only the messages of the robots in range, about five per second. "
         "The **guides** (orange) know that the goal is in the east. The others do not know it. They follow their neighbours. "
         "How many cross the yellow line, 12 metres away, within 60 seconds?",
    delivered={"SEPARATION": 1.6, "ALIGNMENT": 0.8, "COHESION": 0.4, "SPACE": 0.9, "GUIDES": 3, "RADIO_RANGE": 2.5, "LOSS": 0.0, "FORGET": 1.0, "BOSS": False,
               "BROKEN": None, "START": 1},
    parameters=[
        Number("SEPARATION", "Separation: keep away from close robots", 0.0, 4.0, step=0.1, live=True),
        Number("ALIGNMENT", "Alignment: drive like the neighbours", 0.0, 2.0, step=0.1, live=True),
        Number("COHESION", "Cohesion: stay near the middle of the neighbours", 0.0, 2.0, step=0.1, live=True),
        Number("SPACE", "Closer than this is too close", 0.4, 2.0, step=0.1, unit="m", live=True),
        Number("GUIDES", "Guides: robots that know the direction", 0, 10, step=1),
        Number("RADIO_RANGE", "Range of the radio", 0.5, 10.0, step=0.1, unit="m"),
        Number("LOSS", "Part of the messages that get lost", 0.0, 1.0, step=0.05, help="0.8 means: 80%, on average four of five messages."),
        Number("FORGET", "Older news is thrown away", 0.2, 5.0, step=0.1, unit="s"),
        Switch("BOSS", "Robot 0 decides for all", help="It hears where the others are and sends the orders. It has the same radio as all others. Then only the messages from and to robot 0 are used."),
        Number("BROKEN", "Number of the robot that breaks after 12 seconds", 0, 9, step=1, off="no robot breaks"),
        Number("START", "Start number", 1, 100, step=1,
               help="Another number: slightly different places at the start, and other messages get lost. The same number: the same places and the same losses. "
                    "If robots touch each other, the result can still differ a little."),
    ],
    experiments=[
        Experiment("As delivered", "Do all ten arrive within 60 seconds?", runs({}), answers=["All ten, in less than 40 s", "All ten, later", "Only the three guides", "None"],
                   look="the seven teal robots. Only the three orange ones know where the goal is.",
                   after="How does a teal robot know where to drive?"),
        Experiment("Without one rule", "Which of the three rules do the ten robots need most to arrive?",
                   runs({"SEPARATION": 0.0}, {"ALIGNMENT": 0.0}, {"COHESION": 0.0}), answers=["Separation", "Alignment", "Cohesion"],
                   after="Compare the bumps and the distance from the middle, too. What is the job of each rule?"),
        Experiment("Other guides", "How many of ten must know the way?",
                   runs({"GUIDES": 0}, {"GUIDES": 1}, {"GUIDES": 5}), answers=["One is enough", "At least three", "At least half"],
                   after="A guide has no louder voice and gives no orders. What would happen if one guide is wrong?"),
        Experiment("A weak radio", "The radio reaches 1.5 m instead of 2.5 m. What happens to the group?",
                   runs({"RADIO_RANGE": 1.5}, {"RADIO_RANGE": 1.5, "START": 2}, {"RADIO_RANGE": 1.5, "START": 4}),
                   answers=["Nothing special", "It falls into pieces", "It stands still"],
                   look="the lower curve, and the violet lines on the small board in the Webots window.",
                   after="Only the start number was different. How many runs do you need before you can say how good this radio is?"),
        Experiment("A boss", "Robot 0 hears where the others are and sends each one an order. Is the group faster? And who may break?",
                   runs({"BOSS": True}, {"BOSS": True, "BROKEN": 5}, {"BOSS": True, "BROKEN": 0}),
                   answers=["Faster, and anybody may break", "Faster, but robot 0 must not break", "Slower"],
                   after="What do the others do when robot 0 is silent?"),
        Experiment("No boss, and a robot breaks", "The same robot 0 breaks after 12 seconds. What changes for the other nine?", runs({"BROKEN": 0}),
                   answers=["They stop, too", "Most of them arrive", "They get lost"], after="Compare with the last run of experiment 5."),
        Experiment("Lost messages", "Half of the messages get lost, then 80%. How many of ten arrive?", runs({"LOSS": 0.5}, {"LOSS": 0.8}),
                   answers=["All ten, both times", "All ten, then about half", "Fewer than ten, then very few"],
                   after="With 80% loss a robot hears each neighbour only about once per second. How far can the neighbour drive in this time?"),
        Experiment("Where is my neighbour now?", "You repair one line, then you repeat experiment 7. How many arrive with 80% loss?", [],
                   task="Open **controllers/flock/flock.py** and repair the function **where_now(news)**. It gets one message: **news.x**, **news.y** (place in metres), "
                        "**news.vx**, **news.vy** (speed in m/s) and **news.age** (seconds since it was sent). It gives back the place of the neighbour now: x, y. "
                        "Save the file and run experiments 1 and 7 again. Write “repaired” into the field of the prediction, then you find these runs in the table."),
    ],
    live=[Value("over", "Over the line", "", 0), Value("pieces", "Pieces of the radio net", "", 0), Value("bumps", "Bumps", "", 0)],
    plots=[
        Map(MAP, x=(-8.4, 10.4), y=(-4.7, 4.1), tracks=[Track(f"x{i}", f"y{i}", f"{i}") for i in range(10)], drawing=FIELD),
        Plot("Pieces of the radio net (counts the range, not the losses)", ["pieces"], y=(0, 10)),
    ],
    results=[Value("over", "Over the line"), Value("last", "Last one, if all arrive", "s", 0), Value("bumps", "Bumps", "", 0),
             Value("far", "Farthest from the middle", "m", 1)],
    restart="reload",
)
