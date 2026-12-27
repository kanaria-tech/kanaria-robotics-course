"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Diagram, Experiment, Number, Panel, Value

CRUMBS = {"IGNORE": 100}
COLOUR = {**CRUMBS, "LOOK_AT": "red minus blue", "THRESHOLD": 0}
RULE = {**COLOUR, "DARKEST": 100, "SMALLEST": 2500}                   # the "colour rule" of the README
HISTOGRAM, MEASURED = "Last picture: how many pixels have which number?", "Largest thing at each place: area and brightness"      # the same titles as in tools.py

panel = Panel(
    lecture="C0",
    title="Only good biscuits",
    text="A camera looks down on a belt with biscuits. A program **without a network** decides, and a boxing glove takes the bad ones off the belt. "
         "In each shift there are **46 good** biscuits and **18 bad** ones: 6 burnt, 6 broken, 6 with a bite. A **red plate** marks each mistake. "
         "The four pictures at the top of the Webots window show what every step does.",
    delivered={"LIGHT": "morning", "EXPOSURE": 4.0, "LOOK_AT": "brightness", "THRESHOLD": 100, "CLEAN": 0, "IGNORE": 0, "SMALLEST": 2000, "DARKEST": 0, "SHIFT": 1},
    parameters=[
        Choice("LIGHT", "Light", {"morning": "morning", "sun": "afternoon, the sun comes in", "hood": "afternoon, with a hood"}),
        Number("EXPOSURE", "Exposure", 0.5, 16.0, step=0.5, unit="ms", help="How long the camera collects light for one picture."),
        Choice("LOOK_AT", "The number of a pixel", {"brightness": "brightness", "red minus blue": "red minus blue"}),
        Number("THRESHOLD", "Threshold", -100, 250, step=1, off="automatic", help="Pixels above this number become white, all others black."),
        Number("CLEAN", "Rub out dots, fill gaps", 0, 6, step=1, unit="pixels"),
        Number("IGNORE", "Crumbs are smaller than", 0, 500, step=10, unit="mm²", help="Smaller things do not count."),
        Number("SMALLEST", "A good one has at least", 0, 3200, step=10, unit="mm²"),
        Number("DARKEST", "A good one has at least this brightness", 0, 250, step=1),
        Number("SHIFT", "Shift", 1, 99, step=1, help="Every shift has other biscuits."),
    ],
    experiments=[
        Experiment("As delivered", "This run has started by itself. What did you guess before? The glove takes a biscuit off if the program finds more than one thing, or a thing below 2,000 mm². Six biscuits are burnt and nearly black. Where will they end?",
                   {}, answers=["All six in the bin", "Some of them in the tray", "All six in the tray"],
                   look="picture 3 at the top, when a burnt biscuit is under the camera.",
                   after="How bright is a burnt biscuit, and how bright is the belt? And why did so many good ones get the glove?"),
        Experiment("Crumbs are not biscuits", "Now small things do not count, or the program rubs them out. What happens to the two kinds of mistakes?",
                   [("below 100 mm² is a crumb", CRUMBS), ("rub out: 1 pixel", {"CLEAN": 1}), ("2 pixels", {"CLEAN": 2}), ("6 pixels", {"CLEAN": 6})],
                   answers=["Both get better", "Good ones are saved, more bad ones pass", "Nothing changes"],
                   look="picture 3 and picture 4: what is gone?",
                   after="The program got better, and more bad ones pass. Why were some burnt ones thrown away before? And what does too much cleaning do to a whole biscuit?"),
        Experiment("Move the threshold", "The belt has a brightness of about 69, a good biscuit of about 142. Which threshold throws most good biscuits away?",
                   [("60", {**CRUMBS, "THRESHOLD": 60}), ("120", {**CRUMBS, "THRESHOLD": 120}), ("140", {**CRUMBS, "THRESHOLD": 140}), ("automatic", {**CRUMBS, "THRESHOLD": None})],
                   answers=["60", "120", "140", "automatic"],
                   look="the threshold in the first diagram, and picture 3.",
                   after="No threshold catches the burnt ones for the right reason. Which two hills would have to be apart?"),
        Experiment("Look at the colour", "The belt is blue, a burnt biscuit is brown. Both are equally bright. Can the number red minus blue tell them apart?",
                   [("red minus blue", COLOUR), ("and a limit for the brightness", {**COLOUR, "DARKEST": 100})],
                   answers=["No, black is black", "Yes, the program sees them now", "Yes, and it throws them away at once"],
                   look="the first diagram: where is the hill of the biscuit now?",
                   after="With the first button the burnt ones are found, but all of them pass. Why is finding not enough?"),
        Experiment("Move the limit", "A bite takes about 130 mm² away, but good biscuits are not all equally large. A good one in the bin costs 1, a bad one in the tray costs 10. Which of these four limits is cheapest?",
                   [("2,500", RULE), ("2,600", {**RULE, "SMALLEST": 2600}), ("2,700", {**RULE, "SMALLEST": 2700}), ("2,800", {**RULE, "SMALLEST": 2800})],
                   answers=["2,500 mm²", "2,600 mm²", "2,700 mm²", "2,800 mm²"],
                   look="the second diagram: the vertical line, and the dots left and right of it.",
                   after="Is there a limit without any mistake? What if both mistakes cost the same?"),
        Experiment("The afternoon sun", "A patch of sunlight wanders over the belt. The belt in the sun is as bright as a biscuit in the shade. What helps?",
                   [("brightness, threshold 100", {**CRUMBS, "LIGHT": "sun"}), ("brightness, automatic", {**CRUMBS, "LIGHT": "sun", "THRESHOLD": None}), ("red minus blue", {**COLOUR, "LIGHT": "sun"}), ("with the limits of experiment 5", {**RULE, "LIGHT": "sun"})],
                   answers=["The automatic threshold", "Red minus blue", "Both", "Nothing"],
                   look="picture 2 and picture 3: what does the program take for a biscuit?",
                   after="With brightness the thing is much larger than a biscuit. The program has a limit for the smallest area. Which limit is missing? And was this shift lucky? The next experiment takes another one."),
        Experiment("A piece of sheet metal", "Shift 3 in the afternoon. Some burnt biscuits lie in the sun. Now somebody puts a hood around the camera and its lamp. How much does the hood help?",
                   [("sun", {**RULE, "LIGHT": "sun", "SHIFT": 3}), ("hood", {**RULE, "LIGHT": "hood", "SHIFT": 3})],
                   answers=["Not at all, the colour is enough", "Burnt ones are caught again", "Now there are no mistakes at all"],
                   after="A burnt biscuit in the sun is as bright as a good one in the shade. Could one fixed limit for the brightness repair this?"),
        Experiment("How long does the camera look?", "Half the time, half the light. All numbers of the picture change with it. Does the program still work with 2 ms?",
                   [("2 ms", {**RULE, "EXPOSURE": 2.0}), ("8 ms", {**RULE, "EXPOSURE": 8.0}), ("16 ms", {**RULE, "EXPOSURE": 16.0}), ("1 ms, limits adapted", {**RULE, "EXPOSURE": 1.0, "CLEAN": 1, "DARKEST": 25})],
                   answers=["Yes, it uses the colour", "It throws all good ones away", "It lets all bad ones pass"],
                   look="the brightness of the dots in the second diagram, and picture 1 with 16 ms.",
                   after="A number above 255 does not exist. What happens to red minus blue where red and blue are both 255? And what does the program do with small remains?"),
        Experiment("Was it luck?", "With the biscuits of shift 1 the limit 2,700 was the cheapest of the four buttons: it cost 15, and 2,800 cost 17. Is 2,700 also cheaper in the next shifts?",
                   [(f"{limit:,}, shift {n}", {**RULE, "SMALLEST": limit, "SHIFT": n}) for n in (2, 3, 4) for limit in (2700, 2800)],
                   answers=["Yes, in all three", "No, 2,800 is cheaper", "It changes from shift to shift"],
                   after="Add up the costs of your shifts for each limit. How many shifts would you want to see before you choose?"),
        Experiment("Your own rule", "Can you find a rule that makes at most two mistakes in a shift?", [],
                   task="Open `inspector.py` and change the function **decide**. A biscuit with a bite has nearly the right area. But put a rubber band around it: a part of the inside stays empty. "
                        "`thing.full` says how much is filled, 1 is everything. Two biscuits that grew together are good, and they need a rule of their own. "
                        "Start with the button 2,500 of experiment 5, so that the program sees the burnt ones and forgets the crumbs. Print your numbers with `print(round(thing.area), round(thing.full, 4))`. After each run the program prints its first mistakes with their numbers. Then test your rule with the shifts 2 to 5, without a change."),
    ],
    live=[Value("place", "Place", "of 60", 0), Value("thrown", "Good ones thrown away", "of 46", 0), Value("passed", "Bad ones let through", "of 18", 0)],
    plots=[
        Diagram(HISTOGRAM, x=(-150, 260), y=(0, 440), across="Number of the pixel. Steps of 5 numbers. Hills above 400 are cut off", up="Pixels"),
        Diagram(MEASURED, x=(0, 6300), y=(0, 260), across="Area in mm². Filled: good. Ring: mistake. Corner: nothing found", up="Brightness"),
    ],
    results=[Value("thrown", "Good ones thrown away", "of 46", 0), Value("passed", "Bad ones let through", "of 18", 0), Value("which", "Which bad ones"), Value("cost", "Cost of the mistakes")],
    restart="reload",
)
