"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Number, Panel, Track, Value, box, line, text
from parts import BATTERIES, COMPUTERS, GUIDES, MOTORS, WHEELS

GOOD = {"MOTOR": "middle", "WHEEL": 80, "BATTERY": "pack11", "GUIDE": "tape", "TASK": "whole"}
CHEAP = {"BATTERY": "pack7", "TASK": "whole"}
METAL = {**GOOD, "GUIDE": "count"}
FAST = {**GOOD, "MOTOR": "fast"}

panel = Panel(
    lecture="E8",
    title="Build before you buy",
    text="**Bookworm** carries two books (1 kg) from the lending desk to a reading table. You have **150 euros**. Choose the parts, look at "
         "the six budgets, and let the robot drive **before you buy anything**. The prices are examples. All robots here are simulated.",
    delivered={"MOTOR": "plastic", "WHEEL": 65, "BATTERY": "cells", "COMPUTER": "small", "GUIDE": "count", "TASK": "short", "SPEED": 0.35, "START": 1.0, "ROBOT": 0,
               "SICK": 0, "TEST": "drive", "ANSWER": "?", "LEFT": 1.000, "RIGHT": 1.000},
    parameters=[
        Choice("MOTOR", "Motors", {k: f"{v['name']}, {v['price']} euros each" for k, v in MOTORS.items()}),
        Choice("WHEEL", "Wheels", {k: f"{k} mm, {v['price']} euros the pair" for k, v in WHEELS.items()}),
        Choice("BATTERY", "Battery", {k: f"{v['name']}, {v['price']} euros" for k, v in BATTERIES.items()}),
        Choice("COMPUTER", "Computer", {k: f"{v['name']}, {v['price']} euros" for k, v in COMPUTERS.items()}),
        Choice("GUIDE", "How it finds its way", {k: f"{v['name']}, {v['price']} euros" for k, v in GUIDES.items()}),
        Choice("TASK", "The task", {"short": "Version 1: 2 m on the flat floor", "whole": "The whole task: 6 m with a ramp"}),
        Number("SPEED", "Target speed", 0.10, 1.00, step=0.05, unit="m/s", help="What the program asks for. A weak motor stays below it."),
        Number("START", "Soft start: time to raise the target speed", 0.0, 2.0, step=0.1, unit="s", help="0: full power at once."),
        Number("ROBOT", "Which robot?", 0, 100, step=1, help="0: exactly as on paper. 1, 2, 3 ...: robots with unequal parts, a little different from the data sheets."),
        Number("SICK", "Robot of another group", 0, 6, step=1,
               help="1 to 6: one thing is wrong with it. Its list is fixed: your own parts, task, speed, soft start and robot number are not used. 0: your own robot."),
        Choice("TEST", "What do you do with it?", {
            "drive": "Let it drive (3 minutes)", "battery": "Battery: at rest, then both wheels held (2 minutes, only in the simulator)",
            "one wheel": "Only one wheel held (2 minutes, only in the simulator)", "wheels up": "Wheels in the air, half power (5 minutes)",
            "push": "Push it 1 m along a ruler (5 minutes)", "sensor": "Sensor: a box at 50 cm (5 minutes)",
            "rule": "Nothing: test my rule for motors (experiment 9)"}, help="The minutes are what the test costs with a real robot."),
        Choice("ANSWER", "Your answer: what is wrong?", {
            "?": "I do not know yet", "battery plug": "Bad plug at the battery", "small wheel": "Left wheel 2% too small", "counter plug": "Bad plug at the right wheel counter",
            "loose wheel": "Left wheel loose on its shaft", "tight gears": "The right gears are too tight", "sensor plug": "Bad plug at the distance sensor"}),
        Number("LEFT", "Correction for the left wheel", 0.95, 1.05, step=0.001, help="1.000: as large as in the data sheet."),
        Number("RIGHT", "Correction for the right wheel", 0.95, 1.05, step=0.001),
    ],
    experiments=[
        Experiment("Small first", "The cheapest list, 90 euros. Version 1 of the task: 2 m on the flat floor. Does it work?", {},
                   answers=["Yes", "It stops too early", "It does not move"],
                   look="the bars. They are calculated with the data sheets. Which budgets are too large, although the robot drives?",
                   after="Version 1 is a small task, and a red bar is a warning. Which part of the task will turn this warning into a fault?"),
        Experiment("The whole task", "The same robot, now 6 m with a ramp. What happens?", {"TASK": "whole"},
                   answers=["It arrives, but late", "It is too weak and rolls back", "Its computer starts again and again", "It arrives in time"],
                   look="the lowest voltage in the table. The computer needs 4.5 V.",
                   after="Which part would you change first: the motors or the battery?"),
        Experiment("Only a better battery", "The same cheap motors with a pack of 7.4 V. Is this enough?", CHEAP,
                   answers=["Yes, on paper", "No, the motors are too weak", "No, it is too slow"],
                   after="The same motors climb now. What did the first battery do to them?"),
        Experiment("Three better motors", "Pack of 11.1 V, wheels of 80 mm, a tape on the floor. Which motor does the job in 30 s?",
                   [("slow", {**GOOD, "MOTOR": "slow", "START": 0.0}), ("middle", {**GOOD, "START": 0.0}), ("fast", {**GOOD, "MOTOR": "fast", "START": 0.0})],
                   answers=["All three", "Only the slow one, it is the strongest", "Only the middle one", "Only the fast one"],
                   look="the budgets of time and of the battery current.",
                   after="The slow motor has the largest torque, the fast motor has the largest power. Why is neither of them the best one here?"),
        Experiment("A soft start", "The fast motors again. Now the program takes one second to raise the target speed. What changes?",
                   [("soft start", FAST), ("both wheels held", {**FAST, "TEST": "battery"}), ("one wheel held", {**FAST, "TEST": "one wheel"})],
                   answers=["Nothing", "The battery stays on", "It is too late now"],
                   look="the largest current of the battery and of one motor.",
                   after="What if a wheel gets stuck? Press the other two buttons. In which case does the battery switch off, and what protects the motor in the "
                         "other case? (Holding wheels is only for the simulator: never do it with a real robot.)"),
        Experiment("From paper to unequal parts", "Three robots with unequal parts, all from the list of experiment 3. How many of them arrive?",
                   [(f"{name}, robot {k}", {**parts, "ROBOT": k}) for name, parts in (("list 3", CHEAP), ("with a tape, 8 euros", {**CHEAP, "GUIDE": "tape"}),
                                                                                        ("metal motors, larger pack and wheels, 29 euros", METAL)) for k in (1, 2, 3)],
                   answers=["All three", "Two", "One", "None"],
                   task="First run the three robots of list 3 and write down who arrives. Then run them with the tape, and with the metal motors, the larger pack and "
                        "the larger wheels. Three robots say little: compare with the 60 robots of each list in the README.",
                   after="On paper both wheels are equally large. By how much do wheels differ, and what does this do after 6 m?"),
        Experiment("The robot of another group", "Six robots, all built from a good list, and each one has another fault. Can you find it with few measurements?",
                   [("robot 1", {"SICK": 1}), ("robot 2", {"SICK": 2}), ("robot 3", {"SICK": 3}), ("robot 4", {"SICK": 4}), ("robot 5", {"SICK": 5}), ("robot 6", {"SICK": 6})],
                   task="Choose a test under **What do you do with it?** and run again. Add up the minutes. For comparison take a healthy robot "
                        "(middle motor, wheels of 80 mm, pack of 11.1 V, robot of another group: 0). Then choose **Your answer**. "
                        "The battery test holds both wheels at full power. That is only for a simulator: never hold a wheel of a real robot that has power.",
                   after="Three of the six robots turn to the left. Which single test tells them apart?"),
        Experiment("Repair it with a number", "Robot 4 has a left wheel that is 2% too small. The program is told so. How does it drive now?",
                   [("without the correction", {"SICK": 4}), ("left wheel 0.98", {"SICK": 4, "LEFT": 0.98})],
                   answers=["Straight to the table", "Still to the left", "Now to the right"],
                   after="Which other fault of the six could you repair with a number, and which ones need a screwdriver?"),
        Experiment("Your own rule", "The rule **strong_enough** in the program looks only at the torque. A motor is strong enough when 19 of 20 robots with unequal "
                   "parts keep 0.35 m/s on the ramp. For how many of 48 lists is the rule right?", [("test my rule", {"TEST": "rule"})],
                   answers=["All 48", "About 40", "About 30", "About 20"],
                   task="Open **bookworm.py** and improve the function **strong_enough**. It gets four numbers and uses two of them. First compare the turns, too. Then think "
                        "of a rule that uses all four numbers together. Save, and test again. The rule says nothing about money, plugs, the start or a wheel that is held.",
                   after="A rule makes two kinds of mistakes: a weak motor called strong, and a strong one called weak. Which one costs you money? "
                         "And can a motor give its full torque and its full turns at the same time?"),
    ],
    live=[Value("way", "Position along the corridor", "m", 2), Value("volts", "Battery voltage", "V", 1), Value("amps", "Battery current", "A", 2)],
    plots=[
        Map("The six budgets of your list", x=(-14, 290), y=(-32, 70), tracks=[], bar=False, drawing=[text(145, 30, "press Run")]),
        Map("Seen from above", x=(-0.4, 6.9), y=(-1.05, 0.75), tracks=[Track("x", "y", "Bookworm", "think")],
            drawing=[box(3.57, 0, 1.15, 1.2, "power"), line([(-0.4, 0.6), (6.9, 0.6)], "ink", 2), line([(-0.4, -0.6), (6.9, -0.6)], "ink", 2),
                     line([(6.0, -0.3), (6.0, 0.3)], "ok", 4), line([(2.0, -0.3), (2.0, 0.3)], "ok", 4), text(3.57, 0.45, "ramp"), text(2.0, 0.45, "2 m"), text(6.0, 0.45, "table")]),
    ],
    results=[Value("end", "End"), Value("time", "Time", "s", 1), Value("miss", "Past the line (−: before it)", "cm", 0, plus=True), Value("side", "To the left (−: right)", "cm", 0, plus=True),
             Value("volts", "Lowest voltage", "V", 1), Value("amps", "Largest battery current", "A", 1), Value("motor", "Largest current of one motor", "A", 1),
             Value("restarts", "Restarts", "", 0), Value("minutes", "Minutes with a real robot", "", 0), Value("answer", "Your answer")],
    restart="reload",
)
