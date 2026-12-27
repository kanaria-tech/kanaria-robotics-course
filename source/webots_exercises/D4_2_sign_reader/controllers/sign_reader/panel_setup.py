"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Value
from tools import PROFILE, bars

A = {"QUEUE": "newest"}
B = {**A, "NETWORK": "binary"}
C = {**B, "LOG": "text"}
D = {**C, "PICTURE": 80}

panel = Panel(
    lecture="D4, part 2",
    title="Read the sign in time",
    text="Ten walls of foam block one half of a road. An arrow above each wall points to the free side. The cart reads the arrows with a camera "
         "and a small network, but its **computer is slow**: as delivered it hits nine of the ten walls. Find out where the time goes.",
    delivered={"SPEED": 1.0, "QUEUE": "all", "NETWORK": "float", "LOG": "picture", "PICTURE": 160, "START": 0},
    parameters=[
        Number("SPEED", "Speed of the cart", 0.5, 2.25, step=0.25, unit="m/s"),
        Choice("QUEUE", "Pictures that wait", {"all": "work on all of them", "newest": "only the newest one"}),
        Choice("NETWORK", "Network", {"float": "32 bits", "int8": "8 bits", "binary": "1 bit"}, help="Bits for each weight."),
        Choice("LOG", "What is written to the memory card", {"picture": "picture", "text": "text", "nothing": "nothing"}),
        Choice("PICTURE", "Width of the picture", {160: "160 pixels", 80: "80 pixels"}),
        Number("START", "The cart starts further back by", 0, 40, step=1, unit="cm", help="Then it takes its pictures at other places. Does the result repeat?"),
    ],
    experiments=[
        Experiment("Find the bottleneck", "One picture needs 38.4 ms for the camera, 67.2 ms to find the sign, 181.0 ms for the network, 115.2 ms to write the log and 1.0 ms to steer. Which stage would you improve first?",
                   [("As delivered", {})], answers=["The camera", "Find sign", "The network", "Write log"],
                   look="the bars, and the curve below them: how old is the answer?",
                   after="Suppose that the network needs no time at all. How many milliseconds are left, and how much faster is the whole program?"),
        Experiment("A: only the newest picture", "The cart throws old pictures away. This saves not one millisecond of calculation. Does it help?",
                   [("A", A)], answers=["No", "A little", "Very much"],
                   after="As delivered the answers became older and older. Why, and why not now?"),
        Experiment("B: fewer bits for the network", "With 8 bits the network is 10 times faster, with one bit 160 times. How much faster is the whole program?",
                   [("8 bits", {**A, "NETWORK": "int8"}), ("B: 1 bit", B)], answers=["10 and 160 times", "Less than 2 times", "Not at all"],
                   after="Which stage has the longest bar now?"),
        Experiment("C: the next bottleneck", "The cart writes every picture to its memory card. Now it writes one line of text instead. How much time does this save?",
                   [("C", C)], answers=["Nothing", "About a tenth of the time", "About half of the time"],
                   after="Would you have looked at the log without a profile?"),
        Experiment("D: a small picture", "80 instead of 160 pixels in width, so a quarter of the points. What does this change?",
                   [("D", D)], answers=["Only time is won", "The sign is read later", "The sign cannot be read any more"],
                   after="Now the answer is 30 ms old. Is the computer still the limit?"),
        Experiment("E: only a little too slow", "As C, but the cart works on all pictures again. One needs 109 ms, and a new one comes every 100 ms: 9% too slow. What happens?",
                   [("E", {**C, "QUEUE": "all"})], answers=["Nothing, 9% is little", "It hits the last walls", "It hits all walls"],
                   look="the curve: how old is the answer at the end?",
                   after="How old would the answer be after five minutes? The simulation has steps of 10 ms, so it needs 110 ms for each picture."),
        Experiment("How fast may it drive?", "Can the cart drive at 2 m/s? Compare the slow program A and the fast program D.",
                   [("A at 1.5 m/s", {**A, "SPEED": 1.5}), ("D at 1.5 m/s", {**D, "SPEED": 1.5}), ("A at 2 m/s", {**A, "SPEED": 2.0}), ("D at 2 m/s", {**D, "SPEED": 2.0})],
                   answers=["D passes all walls at 2 m/s", "D is better, but not perfect", "Both are the same"],
                   after="In a small picture the arrow can be read only when it is near. How far does the cart drive in half a second at 2 m/s?"),
        Experiment("Was it luck?", "The same settings always give the same run. But if the cart starts a few centimetres further back, it takes its pictures at other places. "
                   "Does program A always pass the same number of walls?",
                   [(f"A, {n} cm further back", {**A, "START": n}) for n in (8, 16, 24, 32)], answers=["Yes", "No"],
                   after="Test D at 1.5 m/s in the same way, with a start of 8 cm. Which of your other results would you test again?"),
    ],
    live=[Value("walls", "Walls passed", "", 0), Value("age", "Age of the answer", "ms", 0), Value("waiting", "Pictures that wait", "", 0)],
    plots=[
        Map(PROFILE, x=(-110, 290), y=(-30, 270), tracks=[], drawing=bars({}), unit="ms"),
        Plot("How old is the picture when its answer comes?", [Line("age", "Age", "sense")], unit="ms"),
    ],
    results=[Value("walls", "Walls passed", "of 10", 0), Value("hits", "Walls hit"), Value("ms", "One picture", "ms", 0), Value("age", "Age, average", "ms", 0),
             Value("oldest", "Oldest", "ms", 0), Value("taken", "Pictures", "", 0), Value("used", "Answers", "", 0)],
    restart="reload",
)
