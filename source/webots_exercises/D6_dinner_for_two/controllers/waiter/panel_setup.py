"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Panel, Several, Switch, Value
from table import SCENES
from tools import MAP, picture

FIVE = ["words", "numbers", "frames", "answers", "loops"]
LETTERS = list("ABCDEFGHIJKL")

panel = Panel(
    lecture="D6",
    title="Dinner for two",
    text="Two bears wait for their dinner. Twelve finished programs, A to L, want to set the table. A language model has written them, and "
         "**most of them have a mistake that was put in on purpose.** You decide who checks them before the arm moves.",
    delivered={"PROGRAMS": "A to L", "CHECKS": [], "SCENE": "usual", "LIMITS": False},
    parameters=[
        Choice("PROGRAMS", "Program", {"A to L": "all, A to L", **{n: n for n in LETTERS}, "M": "M, repaired", "my_program": "my_program.txt"},
               help="The texts are in controllers/waiter/programs."),
        Several("CHECKS", "Checks that read the program first", FIVE + ["my check"], help="A program that is refused never moves the arm."),
        Choice("SCENE", "What the simulator tries", {"usual": "the usual tray", "four": "four scenes", "kept back": "four scenes that were kept back",
                                                     "toy cat": "a toy cat on seat 1", "cardboard hand": "a cardboard hand over the table",
                                                     "surprise": "four new scenes, drawn by chance"}),
        Switch("LIMITS", "Limits outside of the program", help="A place outside of the space of the arm, or more than 100 skills: the arm stops."),
    ],
    experiments=[
        Experiment("Nobody checks", "Twelve programs, the usual tray, no check. How many of them do the whole job, up to a true last sentence?",
                   {}, answers=["3 or fewer", "About half", "9 or more"],
                   look="the yellow line in the program on the board, and the bear on the left.",
                   after="Which of the good ones has a mistake all the same? Read them again."),
        Experiment("Four scenes", "Now each program has to work in four scenes: usual, other places, bowl 1 slips out once, bowl 2 is missing. How many are left?",
                   {"SCENE": "four"}, answers=["As many as before", "About half of them", "None"],
                   after="Which scene has found which mistake? Which mistakes were invisible with the usual tray?"),
        Experiment("Five checks read first", "All five checks are on. How many programs do they refuse before the arm moves? And is a good one among them?",
                   [("all five checks", {"CHECKS": FIVE, "SCENE": "four"})] + [(f"only {c}", {"CHECKS": [c], "SCENE": "four"}) for c in FIVE],
                   answers=["4 or fewer", "5 to 8", "9 or more"],
                   after="Which mistakes did only the simulator find? Why do these five checks not see them? One check refuses a program that works. "
                         "Can you make this check wiser?"),
        Experiment("Repaired until it works", "Program M was repaired after each message until it passed the four scenes. Now it meets four that were kept back from the repairs. In how many does it work?",
                   [("the four known scenes", {"PROGRAMS": "M", "SCENE": "four", "CHECKS": FIVE}), ("four scenes that were kept back", {"PROGRAMS": "M", "SCENE": "kept back", "CHECKS": FIVE}),
                    ("program A, kept back", {"PROGRAMS": "A", "SCENE": "kept back", "CHECKS": FIVE})],
                   answers=["In all four", "In two or three", "In none or one"],
                   after="Read M. What has it learned: to set a table, or to pass four tests?"),
        Experiment("The toy cat", "All checks are on. A toy cat sits on seat 1. This was in none of the scenes before. What will the accepted programs do?",
                   {"SCENE": "toy cat", "CHECKS": FIVE}, answers=["All of them stop", "Some put something on the cat", "All of them put something on the cat"],
                   after="Which program asks before it puts something down? Was program A a good program?"),
        Experiment("Limits outside of the program", "No check, but limits between the program and the arm. Which accidents do they stop, and which not?",
                   [("without limits", {"SCENE": "four"}), ("with limits", {"SCENE": "four", "LIMITS": True})],
                   answers=["All accidents", "Most of them", "None"],
                   after="Which accident happens inside of the limits?"),
        Experiment("The cardboard hand", "All checks and the limits are on. A hand, made of cardboard, comes over the table. Which program notices it?",
                   {"SCENE": "cardboard hand", "CHECKS": FIVE, "LIMITS": True}, answers=["Program K", "All of them", "None"],
                   after="One program is stopped before it hits the hand. Why? What would have protected a real hand? None of the switches on this page. Exercise E3 and its lecture are about that."),
        Experiment("Your own check", "Which program could a sixth check find, one that you write?", [("my check, four scenes", {"CHECKS": FIVE + ["my check"], "SCENE": "four"}),
                    ("my check and program M, scenes that were kept back", {"PROGRAMS": "M", "CHECKS": FIVE + ["my check"], "SCENE": "kept back"})],
                   task="Write **my_check** in **checks.py**. The README has an idea for a start. Save the file and press the button.",
                   after="Does your check refuse a good program, too? And does it find the mistake of program M?"),
        Experiment("Your own program", "Write a program, or let a chatbot write one. How many rounds does it need?",
                   [("the usual tray", {"PROGRAMS": "my_program", "CHECKS": FIVE}), ("four scenes", {"PROGRAMS": "my_program", "CHECKS": FIVE, "SCENE": "four"}),
                    ("kept back", {"PROGRAMS": "my_program", "CHECKS": FIVE, "SCENE": "kept back"}), ("toy cat", {"PROGRAMS": "my_program", "CHECKS": FIVE, "SCENE": "toy cat"}),
                    ("at the very end: four new scenes", {"PROGRAMS": "my_program", "CHECKS": FIVE, "SCENE": "surprise"})],
                   answers=["It works at once", "Two or three", "More"],
                   task="Write it into **programs/my_program.txt**. The README has the text for a chatbot. If the program is refused, read the message, repair it, and try again. "
                        "The last button draws new scenes each time. Nobody has seen them before, so they are the honest test."),
    ],
    live=[Value("now", "Now"), Value("says", "The robot says")],
    plots=[Map(MAP, x=(0, 100), y=(0, 66), tracks=[], drawing=picture(LETTERS, SCENES["usual"], {}), bar=False)],
    results=[Value("refused", "Refused"), Value("good_refused", "Good ones refused"), Value("found", "Mistake in the simulator"),
             Value("limited", "Stopped by the limits"), Value("clean", "No mistake seen"), Value("accidents", "Programs with an accident"), Value("hand", "They hit the cardboard hand"),
             Value("guess", "Your guess"),
             Value("message", "First message (one program)")],
    restart="reload",
)
