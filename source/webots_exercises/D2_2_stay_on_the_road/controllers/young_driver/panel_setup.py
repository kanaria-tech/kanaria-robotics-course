"""What the control panel in the browser shows. You do not need to change this file."""
from car import MAP
from panel import Experiment, Line, Map, Number, Panel, Plot, Track, Value

panel = Panel(
    lecture="D2, part 2",
    title="Stay on the road",
    text="A **teacher** drives one lap. The learner only watches: it stores what the camera sees, 16 pixels, and how the teacher steers. Then it drives "
         "alone and copies the most similar pictures of its memory. In every exam of 10 seconds somebody turns the car three times. "
         "One run takes about two minutes. With **Fast** at the top it is much shorter.",
    delivered={"LAPS": 1, "WOBBLE": 0.0, "CORRECTIONS": 0, "NEIGHBOURS": 3, "KICK": 35, "PRACTICE_KICK": 35, "TRIALS": 10, "SEED": 1},
    parameters=[
        Number("LAPS", "Laps of the teacher", 1, 5, step=1, help="22.4 seconds and 448 pictures each."),
        Number("WOBBLE", "Somebody disturbs the teacher", 0.0, 1.0, step=0.1, help="How strong the steering is shaken, 0: not at all. The learner stores what the teacher wants to do, not the disturbance."),
        Number("CORRECTIONS", "Rounds of corrections", 0, 6, step=1, help="In one round the learner drives twice for 10 seconds, and the teacher says what would have been right."),
        Number("NEIGHBOURS", "How many similar pictures it asks", 1, 30, step=1),
        Number("KICK", "Pushes in the exams", 0, 90, step=5, unit="°", help="Somebody turns the car by this angle, up to 20% less or more."),
        Number("PRACTICE_KICK", "Pushes in the corrections", 0, 90, step=5, unit="°", help="Only used with rounds of corrections."),
        Number("TRIALS", "Number of exams", 1, 200, step=1),
        Number("SEED", "Set of random numbers", 1, 1000, step=1, help="Another number: other pushes, and another disturbance of the teacher."),
    ],
    experiments=[
        Experiment("No pushes", "Is copying easy as long as nothing happens?",
                   [("35°, as delivered", {}), ("no pushes", {"KICK": 0})],
                   answers=["Yes, only the pushes make it hard", "No, it leaves the road in both runs"],
                   look="the distance from the middle: first the teacher, then the learner in its exams, each one from 1.6 seconds on. An orange circle marks a place where the car left the road.",
                   after="How far from the middle was the teacher? And what does the memory know about the edge of the road?"),
        Experiment("More laps", "Three laps, three times as many pictures. Does it drive better?", {"LAPS": 3},
                   answers=["Yes, clearly", "A little", "No"],
                   after="Which new places of the road are in the pictures of laps 2 and 3? Compare again with 100 exams, as in experiment 5."),
        Experiment("Corrections", "The learner drives, and the teacher only says what would have been right. What changes?",
                   [("1 round", {"CORRECTIONS": 1}), ("3 rounds", {"CORRECTIONS": 3})],
                   answers=["Nothing", "One round helps", "Only three rounds help"],
                   after="Where on the road do the new pictures come from?"),
        Experiment("Disturbed teacher", "Somebody shakes the steering while the teacher drives. A better or a worse lesson?", {"WOBBLE": 0.5},
                   answers=["Better", "Worse", "No difference"],
                   after="The number of pictures is the same as in experiment 1. What is different?"),
        Experiment("A larger test", "The same learners, now with 100 exams. How far is the result from the one with ten exams?",
                   [("as delivered", {"TRIALS": 100}), ("three laps", {"TRIALS": 100, "LAPS": 3}), ("3 rounds of corrections", {"TRIALS": 100, "CORRECTIONS": 3}),
                    ("disturbed teacher", {"TRIALS": 100, "WOBBLE": 0.5})],
                   answers=["Nearly the same", "Up to 10 points away", "More than 10 points away"],
                   after="The first ten of the 100 exams are the ten exams from before: a lucky set of pushes. To compare two learners, look under "
                         "**What the program prints** for the exams that each one lost. All learners get the same exams. Count those that only one of the two has passed."),
        Experiment("Stronger pushes", "Now 50° instead of 35°, for the learner with 3 rounds of corrections. Is it still good when the exam is harder than the practice?",
                   [("only in the exams", {"TRIALS": 100, "CORRECTIONS": 3, "KICK": 50}),
                    ("also in the corrections", {"TRIALS": 100, "CORRECTIONS": 3, "KICK": 50, "PRACTICE_KICK": 50})],
                   answers=["Yes, about 90 of 100", "No, and harder practice does not help", "No, but harder practice helps"],
                   after="Compare with the third run of experiment 5. How many pictures did each learner get? Why fewer with stronger pushes? Then set **SEED** to 2 under "
                         "**Your own values** and do both runs again, before you say that harder practice helps."),
    ],
    live=[Value("now", "Now"), Value("good", "Exams passed so far", "", 0), Value("distance", "Distance from the middle", "cm", 0)],
    plots=[Map(MAP, x=(-3.2, 3.2), y=(-2.7, 2.7), tracks=[Track("x", "y", "the learner", "sense"), Track("teacher_x", "teacher_y", "the teacher", "think")]),
           Plot("Distance from the middle of the road", [Line("off", "the learner", "sense"), Line("teacher_off", "the teacher", "think")], unit="cm", y=(0, 20), marks=[(17, "edge of the road")])],
    results=[Value("pictures", "Pictures in the memory", "", 0), Value("passed", "Exams passed"), Value("range", "The true rate is probably")],
    restart="reload",
)
