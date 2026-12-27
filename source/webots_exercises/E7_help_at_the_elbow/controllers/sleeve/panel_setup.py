"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Switch, Value
from tools import MAP

TRAIN = {"STRENGTH": 8.0, "HELP": 0.7}
TWELVE = {"PEOPLE": 12}

panel = Panel(
    lecture="E7",
    title="Help at the elbow",
    text="A person lifts twelve boxes of 2 kg with each arm. One arm wears a **sleeve with a motor**, the other arm does not. The person is a simple model with "
         "two equal arms, so the difference is the effect of the sleeve. It prepares each lift, corrects a little late, gets used to the help, and saves effort where it can. "
         "**Effort** means here: the average size of the muscle torque in a lift, with the way back and the pause, and then the average of the twelve lifts. "
         "Pushing down counts as well. The model says nothing about a real person.",
    delivered={"LISTEN": "muscle", "HELP": 0.5, "LATE": 0.0, "FITTED": False, "AS_NEEDED": False, "STRENGTH": 45.0, "BATTERY": 12, "PEOPLE": 1, "GROUP": 1},
    parameters=[
        Choice("LISTEN", "The sleeve listens to", {"muscle": "the muscle", "movement": "the movement", "spring": "nothing, it pulls like a spring", "own": "your own rule"}),
        Number("HELP", "Share of the motor", 0.0, 0.9, step=0.05, help="0.5: the motor pulls as strongly as the muscle. 0: the motor is off, but the sleeve is still on the arm. "
                                                                       "With “only as much as needed” this is the share of the first lift."),
        Number("LATE", "The help comes later by", 0.0, 0.8, step=0.05, unit="s"),
        Switch("FITTED", "Fitted to the muscle signal of each person", help="An ideal fitting: the sleeve knows the strength of the signal without any error. "
                                                                          "It only matters with several people and a rule that uses the muscle signal."),
        Switch("AS_NEEDED", "Help only as much as needed", help="After each lift 15% less help. Something is added only if the hand was more than 10° below the shelf. Never more than 0.85."),
        Number("STRENGTH", "Strength of the average person", 5.0, 80.0, step=1.0, unit="Nm", help="The most that the elbow can do. One box needs about 9 Nm."),
        Number("BATTERY", "The battery lasts for", 0, 12, step=1, unit="lifts"),
        Number("PEOPLE", "Number of people", 1, 12, step=1, help="1 is the average person. With more, everybody is different."),
        Number("GROUP", "Which people", 1, 50, step=1, help="The same number gives exactly the same run again. Another number brings other pauses and other noise, and with several people "
                                                            "also other people. Our tables use 1 to 5. Keep it if you compare two settings."),
    ],
    experiments=[
        Experiment("As delivered", "The motor pulls as strongly as the muscle. How much smaller is the effort of this arm than that of the bare one?", {},
                   answers=["Half as much, 50% less", "Less than 50%, for example 40%", "More than 50%"],
                   look="the first two lifts. The arm flies up, because the person has prepared to lift alone. Where does the first box go?",
                   after="The sleeve itself weighs 0.6 kg. Who carries it?"),
        Experiment("Switched off", "The motor is off, the sleeve stays on the arm. What does it cost?", {"HELP": 0.0},
                   answers=["Nothing", "A little more effort", "A little less effort"],
                   after="A maker compares “motor on” with “motor off”. Is this the comparison that you want to see?"),
        Experiment("Too late", "The share is 0.5 again, but the help comes later. Which is the first of these delays with more effort than without the sleeve?",
                   [("0.2 s", {"LATE": 0.2}), ("0.4 s", {"LATE": 0.4}), ("0.6 s", {"LATE": 0.6})],
                   answers=["0.2 s", "0.4 s", "0.6 s", "None, help is help"],
                   look="the marks of the boxes, and the motor when the hand is already empty.",
                   after="Which muscles work when the motor pulls up an empty arm?"),
        Experiment("More and more help", "No delay any more. If half is good, is more better?", [("0.65", {"HELP": 0.65}), ("0.75", {"HELP": 0.75}), ("0.9", {"HELP": 0.9})],
                   answers=["Yes, each time", "Yes, but less and less", "At some point it gets worse"],
                   look="how calm the arm is at the top, and the marks of the boxes. Are they too high or too low?",
                   after="The motor makes every correction of the person stronger. What does lecture A6 say about strong and late corrections?"),
        Experiment("Another signal", "The sleeve does not listen to the muscle any more. Which of the two helps more, if both have the same share?",
                   [("movement 0.5", {"LISTEN": "movement"}), ("spring 0.5", {"LISTEN": "spring"}), ("movement 0.35", {"LISTEN": "movement", "HELP": 0.35}), ("spring 0.35", {"LISTEN": "spring", "HELP": 0.35})],
                   answers=["Always the movement", "Always the spring", "It depends on the share"],
                   look="the empty arm on its way down.",
                   after="Here the motor plays the spring. A real spring would need no sensor, no computer and no battery. When would you take one?"),
        Experiment("The battery is empty", "After eleven lifts the motor stops. What happens to the twelfth box?",
                   [("help 0.35", {"HELP": 0.35, "BATTERY": 11}), ("help 0.5", {"HELP": 0.5, "BATTERY": 11})],
                   answers=["Nothing, the muscles are rested", "It does not reach the shelf", "It flies up"],
                   look="the last mark, and the angle at which the hand opens in the last lift. The shelf is at 115°.",
                   after="The person is strong enough: the bare arm shows it. So what is missing?"),
        Experiment("The same sleeve for training", "Now the person has a weak arm (8 Nm) and wants to practise. In which run do the muscles do more of the lifting work?",
                   [("always the same help", dict(TRAIN)), ("as much as needed", dict(TRAIN, AS_NEEDED=True))],
                   answers=["With the same help", "With help as needed", "Both the same"],
                   look="how many boxes the bare arm brings to the shelf.",
                   after="In experiment 1 less work was the goal. What is the goal here, and which column of the table shows it? The model never recovers. So what can this experiment not tell you?"),
        Experiment("Twelve different people", "One setting for everybody. Does the sleeve help all twelve?",
                   [("one setting for all", dict(TWELVE)), ("one setting, other people", dict(TWELVE, GROUP=3)), ("fitted to each person", dict(TWELVE, FITTED=True)),
                    ("movement, not fitted", dict(TWELVE, LISTEN="movement"))],
                   answers=["All about the same", "All, but very differently", "Not all"],
                   after="Which of the numbers would you print on the box of the product: the average, the interval, or the person with the smallest gain?"),
        Experiment("Your own rule", "Can you beat the rule “movement”?",
                   [("movement, group 1", dict(TWELVE, LISTEN="movement")), ("your rule, group 1", dict(TWELVE, LISTEN="own")),
                    ("movement, group 4", dict(TWELVE, LISTEN="movement", GROUP=4)), ("your rule, group 4", dict(TWELVE, LISTEN="own", GROUP=4))],
                   task="Write your rule into **own_rule** in **sleeve.py**, for example a mixture of muscle and movement, and save the file. It wins if the same twelve people have "
                        "**less effort** than with “movement”, bring **at least as many boxes** to the shelf, and the motor makes **at most 40 N** under the cuff. No fitting. "
                        "Then try groups that you have not used before."),
    ],
    live=[Value("bare", "Muscles, arm without sleeve", "Nm", 1), Value("own_now", "Muscles, arm with sleeve", "Nm", 1), Value("motor", "Motor", "Nm", 1)],
    plots=[
        Plot("Torque at the elbow of person 1. Plus pulls up, minus pushes down",
             [Line("bare", "muscles without sleeve", "grey"), Line("own_now", "muscles with sleeve", "sense"), Line("motor", "motor", "act"), Line("box", "box in this hand", "ok")], unit="Nm"),
        Map(MAP, x=(-1.4, 13.2), y=(-5.0, 11.7), tracks=[], bar=False),
    ],
    results=[Value("change", "Change of the effort", "%", 0, plus=True), Value("low", "95% interval from", "%", 0, plus=True), Value("high", "to", "%", 0, plus=True),
             Value("harder", "People with more effort", "", 0), Value("boxes", "Boxes on the shelf", "of 12", 1), Value("bare_boxes", "Bare arm", "of 12", 1),
             Value("open", "Hand opens in the last lift at", "°", 0), Value("own", "Own part of the lifting work", "%", 0),
             Value("cuff", "Largest cuff force from the motor", "N", 0), Value("joule", "Battery per lift", "J", 1)],
    restart="reload",
)
