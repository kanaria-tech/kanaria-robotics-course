"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Line, Number, Panel, Plot, Value

EIGHT, FOUR = {"WEIGHT_BITS": 8, "VALUE_BITS": 8}, {"WEIGHT_BITS": 4, "VALUE_BITS": 4}
RARE = {"PAUSE_MS": 150, "PAUSE_EVERY": 2.0}

panel = Panel(
    lecture="D4, part 1",
    title="A small brain for a wobbly robot",
    text="A robot on two wheels carries a cup. A network with **336 weights** keeps it upright, 100 times per second. It drives between "
         "two flags and is pushed eight times. Give the weights **fewer bits**, or give the network a **slower computer**. "
         "A run lasts 42 seconds, or until the robot falls.",
    delivered={"WEIGHT_BITS": 32, "VALUE_BITS": 32, "RANGE": 1.0, "LOOP_MS": 10, "CALCULATION_MS": 2, "PAUSE_MS": 0, "PAUSE_EVERY": 1.0, "SEED": 1},
    parameters=[
        Number("WEIGHT_BITS", "Bits for each weight", 2, 32, step=1, unit="bits", help="32: ordinary numbers, no rounding."),
        Number("VALUE_BITS", "Bits for each value that goes into a layer", 2, 32, step=1, unit="bits", help="32: ordinary numbers, no rounding."),
        Number("RANGE", "Length of the ruler for the values", 0.05, 20.0, step=0.05,
               help="1: up to the largest value of a test drive. 0.5 cuts off the upper half. Works only with fewer than 32 bits for the values."),
        Number("LOOP_MS", "Time between two decisions", 2, 100, step=2, unit="ms"),
        Number("CALCULATION_MS", "Time for one calculation", 2, 60, step=2, unit="ms", help="The next decision starts only when the last one is ready."),
        Number("PAUSE_MS", "Sometimes the computer is busy, for", 0, 300, step=10, unit="ms"),
        Number("PAUSE_EVERY", "Such a pause comes on average every", 0.5, 10.0, step=0.5, unit="s"),
        Number("SEED", "Random numbers", 1, 1000, step=1, help="Another number: other moments of the pauses, other noise of the sensors."),
    ],
    experiments=[
        Experiment("How few bits are enough?", "Every weight has 32 bits. With which of these does the robot fall?",
                   [("As delivered", {}), ("A: 5 bits", {"WEIGHT_BITS": 5}), ("B: 4 bits", {"WEIGHT_BITS": 4}), ("C: 3 bits", {"WEIGHT_BITS": 3})],
                   answers=["It never falls", "Only with 3 bits", "With 4 and 3 bits", "With all three"],
                   look="the display in Webots: the colours are the weights of the middle layer.",
                   after="Compare the largest lean with that of the first run. What happened to it with 4 bits?"),
        Experiment("A ruler that is too long or too short", "Weights and values have 8 bits. What is worse: a ruler 16 times too long, or 4 times too short?",
                   [("16 times too long", {**EIGHT, "RANGE": 16.0}), ("4 times too short", {**EIGHT, "RANGE": 0.25})],
                   answers=["Too long", "Too short", "Both make it fall", "Neither matters"],
                   after="A ruler that is too short cuts off the largest values. When does the robot need them?"),
        Experiment("A ruler with few marks", "The same question with 4 bits, so only 7 marks on each side of zero. Now the ruler is 1 or 4 times as long as needed.",
                   [("4 bits, ruler 1", FOUR), ("4 bits, ruler 4 times as long", {**FOUR, "RANGE": 4.0})],
                   answers=["Both stand", "Only the first one stands", "Both fall"],
                   after="With 4 bits and a ruler of 4, how large is the step between two marks, compared with the largest value of the test drive? Then try a ruler of 2 with several random numbers."),
        Experiment("Late answers", "The computer is slow, but always the same. How late may the answer come?",
                   [("D: 16 ms", {"CALCULATION_MS": 16}), ("20 ms", {"CALCULATION_MS": 20}), ("E: 26 ms", {"CALCULATION_MS": 26})],
                   answers=["It always stands", "It falls with 26 ms", "It falls with 20 and 26 ms", "It always falls"],
                   look="the lower curve. It shows how old the command of the wheels is.",
                   after="Two things changed at once: the age of the answer, and the number of answers. The console counts them."),
        Experiment("Fast on average", "This computer needs only 2 ms. But about once per second it is busy for 120 ms. On average that is 4 ms, much less than in experiment 4. Better?",
                   [("F: pauses of 120 ms", {"PAUSE_MS": 120})], answers=["Better", "The same", "It falls"],
                   look="both curves. The peaks are the pauses. Which one hurts, and why this one?",
                   after="Which number should a seller of computers tell you: the average or the worst case?"),
        Experiment("Was it luck?", "Pauses of 150 ms, about every two seconds. One test of 42 seconds, then the same test with other random numbers. Is the robot safe?",
                   [("Test 1", RARE)] + [(f"Test {n}", {**RARE, "SEED": n}) for n in (2, 3, 4, 5, 6)],
                   answers=["It stands in all tests", "It falls in some", "It falls in all"],
                   after="How many tests in a row would you want to see before you sell this robot?"),
        Experiment("A ruler for every neuron", "Until now all weights of a layer share one ruler. Do 3 bits work if every neuron has its own?", [],
                   task="First press **Back to the values in the program**. In **small_brain.py** find **LARGEST_WEIGHTS** and **SMALL_WEIGHTS**. Every **row** gets its own "
                        "largest weight (without the sign), so both lines need a change. Save, set the weights to 3 bits, and press **Run with these values**."),
    ],
    live=[Value("lean", "Lean", "°", 0), Value("largest", "Largest lean", "°", 0), Value("age", "Oldest command", "ms", 0)],
    plots=[
        Plot("How far does the robot lean?", [Line("lean", "Lean", "think"), Line("pushed", "Push (moment and direction)", "act")], unit="°", y=(-60, 60)),
        Plot("How old is the command that the wheels follow? The oldest one of each 0.1 s", [Line("age", "Age", "sense")], unit="ms"),
    ],
    results=[Value("end", "End"), Value("largest", "Largest lean", "°", 0), Value("average", "Average lean", "°", 1), Value("bytes", "Weights", "bytes", 0),
             Value("mean_ms", "Average time", "ms", 1), Value("worst_ms", "Worst time", "ms", 0)],
    restart="reload",
)
