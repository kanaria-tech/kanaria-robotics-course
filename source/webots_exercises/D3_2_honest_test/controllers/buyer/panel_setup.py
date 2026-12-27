"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Number, Panel, Several, Value
from tools import ALL_TESTS, BARS, TARGET, bars, target

panel = Panel(
    lecture="D3, part 2",
    title="Three networks for sale",
    text="Three companies sell a network for your arm: “Press the red block.” Each says: **100% success**. The networks are real. "
         "They are small. They get a picture of 32 × 24 pixels and one word, and they answer with a place. An answer closer than **15 mm** "
         "to the middle of the named block is a success, unless you change this. All networks get the same scenes.",
    delivered={"NETWORKS": "ABC", "TESTS": ["standard"], "TRIALS": 20, "CLOSE": 15, "SCENES": 1000, "OWN_LIGHT": 1.0, "OWN_TURN": 0, "OWN_WORD": "red"},
    parameters=[
        Choice("NETWORKS", "Networks", {"ABC": "A, B, C", "AB": "A, B", "A": "A", "B": "B", "C": "C"}),
        Several("TESTS", "Tests", {t: t for t in ALL_TESTS}, help="moved: blocks anywhere. word: “blue”. light: evening. stranger: an orange block. camera: turned by 10°."),
        Number("TRIALS", "Trials for each test", 1, 100, step=1),
        Number("CLOSE", "Closer than this is a success", 1, 50, step=1, unit="mm"),
        Number("SCENES", "Number of the first scene", 1000, 50000, step=1000, help="Another number: other places of the blocks."),
        Number("OWN_LIGHT", "Your own test: light", 0.0, 2.0, step=0.05, help="1 is a normal day. Only for the test “own”, as the next two."),
        Number("OWN_TURN", "Your own test: camera turned by", -45, 45, step=1, unit="°"),
        Choice("OWN_WORD", "Your own test: the word", {"red": "red", "blue": "blue", "green": "green", "orange": "orange"},
               help="The networks know red and blue. Every other word reaches them as zeros, as if you said nothing."),
    ],
    experiments=[
        Experiment("The advertising", "All three companies promise 100% in the standard test. You must choose now. Which one do you buy?",
                   [("The standard test", {})], answers=["A", "B", "C", "I cannot decide yet"],
                   look="the target. How far from the middle are the three?",
                   after="Does this run prove the advertising? What do you still not know?"),
        Experiment("Two changes", "The blocks lie anywhere (moved), or you say “blue” (word). Which networks still succeed?",
                   [("Moved and word", {"TESTS": ["moved", "word"]})],
                   answers=["All three", "B and C in both", "Only C in both", "None"],
                   after="What did A learn, if not the red block? What did B learn?"),
        Experiment("The matrix", "All six tests. Which network do you buy now, and for which customer is B good enough?",
                   [("All six tests", {"TESTS": ALL_TESTS[:6]})], answers=["A", "B", "C", "None of them"],
                   look="the lines with the ranges, and the console: it prints the ranges and compares A and B scene by scene.",
                   after="With the turned camera A does better than B. The blocks lie at their usual places in this test. Does A see better?"),
        Experiment("More trials", "There is also an orange block on the table. From how many trials on can you say that A and B are different?",
                   [(f"{n} trials", {"TESTS": ["stranger"], "TRIALS": n}) for n in (5, 10, 20, 100)],
                   answers=["From 5", "From 20", "From 100", "Not even from 100"],
                   look="the last column of the results: in how many scenes was A right and B wrong, and in how many the other way round? C does not count here.",
                   after="After which run would you have stopped, if you had wanted A to win?"),
        Experiment("A stricter rule", "Now a success must be closer than 8 mm, at the usual places. Who leads the list?",
                   [("8 mm, 20 trials", {"CLOSE": 8}), ("8 mm, 100 trials", {"CLOSE": 8, "TRIALS": 100})],
                   answers=["A", "B", "C", "Nobody clearly"],
                   after="Is the first of this list the best network? Compare it with the mean of experiment 3."),
        Experiment("Your own test", "C has practised many changes. Can you find something that it cannot do?",
                   [("Very dark, light 0.1", {"TESTS": ["own"], "OWN_LIGHT": 0.1}), ("Camera turned by 15°", {"TESTS": ["own"], "OWN_TURN": 15}),
                    ("A green block, no known word", {"TESTS": ["own"], "OWN_WORD": "green"})],
                   answers=["C manages all three", "C fails in one", "C fails in all three"],
                   after="Which pictures did each company use for the training? Write down your guess."),
        Experiment("Everything at once", "Blocks anywhere, four colours, both words, changing light. Who manages this?", [],
                   task="First press **Back to the values in the program**. Then write the test into **prepare** in **buyer.py**, under “your ideas”. Start with **scene.clear()**. You can use **scene.put(\"green\", scene.anywhere())**, "
                        "**scene.word = scene.random.choice([\"red\", \"blue\"])** and **scene.light = scene.random.uniform(0.4, 1.3)**. "
                        "Save the file, choose only the test **own**, and press **Run with these values**."),
    ],
    live=[Value("test", "Test"), Value("A", "A", "%", 0), Value("B", "B", "%", 0), Value("C", "C", "%", 0)],
    plots=[
        Map(TARGET, x=(-20, 20), y=(-14, 14), tracks=[], drawing=target([], 15), unit="cm"),
        Map(BARS, x=(-46, 154), y=(-20, 95), tracks=[], drawing=bars({}), unit="%"),
    ],
    results=[Value("A", "A", "%", 0), Value("B", "B", "%", 0), Value("C", "C", "%", 0), Value("details", "Ranges (95%), or each test")],
    restart="reload",
)
