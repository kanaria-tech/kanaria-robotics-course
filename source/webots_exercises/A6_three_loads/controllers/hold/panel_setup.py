"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Line, Map, Number, Numbers, Panel, Plot, Value
from tools import MAP

panel = Panel(
    lecture="A6",
    title="One controller, three loads",
    text="Three identical arms hold their hands out. After half a second each hand gets a different load, after four seconds all get "
         "the same push. All three arms have the **same program**, and it does not know the loads. An arm **works** if it is calm in the "
         "last second before the push and in the last second of the run. Calm: within 2° of the target, and moving by less than half a degree.",
    delivered={"STRENGTH": 1.0, "DELAY": 0.02, "MOTOR": 12.0, "LOADS": (0.0, 0.5, 1.0), "PUSH": 10.0, "TARGET": 0.0, "KP": 20.0, "KI": 40.0, "KD": 3.0},
    parameters=[
        Number("STRENGTH", "Strength of all corrections", 0.1, 8.0, step=0.05, help="Multiplies KP, KI and KD. 2 means twice as strong."),
        Number("DELAY", "Age of the measured angle", 0.0, 0.15, step=0.002, unit="s", help="0.02 seconds are 20 milliseconds. The program works in steps of 2 milliseconds."),
        Number("MOTOR", "Limit of the motor", 1.0, 30.0, step=0.5, unit="Nm"),
        Numbers("LOADS", "Loads in the three hands", parts=[("Left", 0, 2.5, 0.05), ("Middle", 0, 2.5, 0.05), ("Right", 0, 2.5, 0.05)], unit="kg"),
        Number("PUSH", "Push on each hand", 0.0, 60.0, step=1.0, unit="N", help="For 0.1 seconds, at a right angle to the arm. 10 N is about the weight of 1 kg."),
        Number("TARGET", "Target angle", -80.0, 80.0, step=5.0, unit="°", help="0 is horizontal, 90 is straight up."),
        Number("KP", "KP, pulls back to the target", 0.0, 100.0, step=1.0, unit="Nm/rad"),
        Number("KI", "KI, makes a torque from the sum", 0.0, 200.0, step=5.0, unit="Nm/(rad s)"),
        Number("KD", "KD, brakes", 0.0, 20.0, step=0.1, unit="Nm s/rad"),
    ],
    experiments=[
        Experiment("As delivered", "Which hand sinks most when it gets its load, and which one after the push?", {},
                   answers=["The heavy hand, both times", "The empty hand, both times", "First the heavy hand, then the empty one"],
                   look="the two dips of each curve, at 0.5 s and at 4 s.",
                   after="The push was the same for all three. Why does the light arm give way more?"),
        Experiment("Late data", "With data 60 ms old the empty hand swings and does not come to rest: you know this from the lecture. What does it do with data 40 ms old?",
                   [("40 ms old", {"DELAY": 0.04}), ("60 ms old", {"DELAY": 0.06})],
                   answers=["It also swings and does not come to rest", "It swings a little and comes to rest", "The same as with 20 ms"],
                   look="the left arm after the push.",
                   after="Look at the empty hand in the run with 60 ms. How many seconds are there from one top of its curve to the next? Compare this time with the 60 ms."),
        Experiment("Three times as strong", "Every correction is three times as strong. Better or worse?",
                   [("with fresh data", {"STRENGTH": 3.0, "DELAY": 0.0}), ("with data 40 ms old", {"STRENGTH": 3.0, "DELAY": 0.04})],
                   answers=["Better both times", "Worse both times", "Better with fresh data, worse with old data"],
                   after="Is there one answer to the question \"How strong should a controller be?\""),
        Experiment("Gentle", "So we correct gently, with 0.4 instead of 1. Which arm fails now?", {"STRENGTH": 0.4},
                   answers=["The empty hand", "The heavy hand", "None"],
                   after="In experiment 2 it was another arm. What does this mean for the choice of the strength?"),
        Experiment("Strong enough to hold", "The target is 45°. The right arm needs 5.4 Nm to hold its load there, and the motor gives up to 7 Nm. "
                   "Does it come back after the push?",
                   [("Push of 10 N", {"TARGET": 45.0, "MOTOR": 7.0}), ("Push of 15 N", {"TARGET": 45.0, "MOTOR": 7.0, "PUSH": 15.0})],
                   answers=["Both times", "Only after the smaller push", "Never"],
                   after="Below which angle is the weight stronger than 7 Nm? Horizontally the right arm needs 7.7 Nm."),
        Experiment("Tomorrow", "The program is the same as in experiment 1. The loads are not the ones of our first test. Up to which load does it work?",
                   [("0.25, 0.75 and 1.5 kg", {"LOADS": (0.25, 0.75, 1.5)}), ("1, 2 and 2.5 kg", {"LOADS": (1.0, 2.0, 2.5)})],
                   answers=["Up to 1 kg, as tested", "Up to 1.5 kg", "Up to 2 kg", "Up to 2.5 kg"],
                   after="How much torque does each load need at the horizontal? The arm alone needs 3.5 Nm, each kilogram adds 4.1 Nm."),
        Experiment("Draw the map", "Where on the map do all three arms work? Sketch the border on paper first.", [("Start here: 40 ms old", {"DELAY": 0.04})],
                   task="Press the button first: it also sets the loads, the motor and the target back. Then change only **STRENGTH** and **DELAY** "
                        "under Your own values. Each run puts a row of three marks on the map: a green dot works, a red cross fails. "
                        "Which strength works for all three arms with the oldest data?"),
        Experiment("Your own rule", "With data 70 ms old no value of STRENGTH works for all three arms. What can you change in the function correct?",
                   [("Start here: 70 ms old", {"DELAY": 0.07})],
                   task="Press the button and look at the three curves. Then change the function **correct** in **hold.py**, save the file and press the "
                        "button again. Step 1: multiply **total** by a fixed number, and try numbers smaller than 40. Step 2: when an arm rests at its target, "
                        "this product is the torque that its load needs. Use it to choose how strong the other two parts are, between a lowest and a highest "
                        "value. Other fixed numbers for KP, KI and KD are allowed too: which of the two solutions still works with other loads?"),
    ],
    live=[Value("a", "Left arm", "°", 1), Value("b", "Middle arm", "°", 1), Value("c", "Right arm", "°", 1)],
    plots=[
        Plot("Angle of the three arms", [Line("a", "left", "sense"), Line("b", "middle", "think"), Line("c", "right", "act")], unit="°", marks=[("TARGET", "target")]),
        Map(MAP, x=(-4.5, 3.5), y=(-1.15, 7.2), tracks=[], unit="× doubled"),
    ],
    results=[Value("a", "Left arm"), Value("b", "Middle arm"), Value("c", "Right arm"), Value("back", "After the push within 2° from (left / middle / right)"),
             Value("low", "Lowest below the target before the push"), Value("down", "Lowest below the target after the push"),
             Value("up", "Highest above the target"), Value("effort", "Largest torque"), Value("program", "Program")],
    restart="reload",
)
