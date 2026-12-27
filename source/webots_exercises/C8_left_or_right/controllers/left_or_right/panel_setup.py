"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Switch, Track, Value, box, circle, line, text

BEST = {"RULE": "best"}
MUSEUM = [
    box(4, 3, 3.2, 1.6), text(4, 3, "office"), box(4, 6.05, 8.2, 0.1), box(4, -0.05, 8.2, 0.1), box(-0.05, 3, 0.1, 6), box(8.05, 3, 0.1, 6),
    box(1.3, 3.0, 1.2, 0.7, "ok"), text(1.3, 3.0, "workshop"), box(6.5, 3.0, 1.2, 0.7, "act"), text(6.5, 3.0, "alarm"),
    circle(4.2, 5.65, 0.2), text(5.1, 5.65, "statue"), circle(4.0, 0.3, 0.2), text(4.7, 0.3, "vase"),
    line([(8.9, 0.4), (8.9, 5.6)], "think"), line([(8.75, 3), (9.05, 3)], "think"),
    text(8.9, 6.0, "sure: north"), text(9.6, 3, "50 : 50"), text(8.9, 0.0, "sure: south")]

panel = Panel(
    lecture="C8",
    title="Left or right?",
    text="A guard robot has to bring a box to the **west wing** of the museum. It stands in the north hall or in the south hall, and "
         "both look the same. Only the exhibit differs: a **statue** in the north, a **vase** in the south. The camera is sometimes wrong. "
         "The robot faces the office: from the north hall the way is to the right, from the south hall to the left. The other side sets off the **alarm**. "
         "When is the robot sure enough to go?",
    delivered={"RULE": "limit", "SURE": 0.90, "MOST_LOOKS": 20, "EYE": 0.80, "START": 0.50, "NEW_PLACE": True, "PRICE_LOOK": 10, "PRICE_WRONG": 600,
               "PRICE_ASK": 90, "PRICE_LEAVE": 240, "LUCK": 1},
    parameters=[
        Choice("RULE", "Rule", {"limit": "Go when sure enough", "best": "Calculated from the prices", "mine": "My own"},
               help="Calculated: the cheapest rule, if each look can make its own mistake. My own: the function my_rule() in the program."),
        Number("SURE", "How sure must it be?", 0.5, 0.9999, step=0.01, help="Only for the rule “Go when sure enough”. 0.90 means 90%."),
        Number("MOST_LOOKS", "Looks at most", 0, 60, step=1, help="Only for the rule “Go when sure enough”. After that the robot asks, or gives up if nobody is there."),
        Number("EYE", "Chance that a look is right", 0.5, 0.99, step=0.01, help="0.50 is as good as a coin. If the robot does not move, this is the chance for the first look of an evening."),
        Number("START", "Chance of the north hall", 0.01, 0.99, step=0.01, help="How often the evening begins there. The robot knows this number before its first look. 0.50: no idea."),
        Switch("NEW_PLACE", "Move before each look", help="Off: it looks again from the same place. On one evening in ten a reflection fools it there every time (on fewer evenings if the camera is better than 0.90). Its calculation does not know this."),
        Number("PRICE_LOOK", "Price of a look", 1, 100, step=1, unit="s"),
        Number("PRICE_WRONG", "Price of the wrong side", 10, 60000, step=10, unit="s"),
        Number("PRICE_ASK", "Price of asking the guard", 5, 600, step=5, unit="s", off="nobody is there"),
        Number("PRICE_LEAVE", "Price of giving up", 5, 1200, step=5, unit="s"),
        Number("LUCK", "Another evening", 1, 100, step=1, help="The same number gives the same evening in the museum. The averages in the results do not depend on it."),
    ],
    experiments=[
        Experiment("As delivered", "It goes when it is 90% sure. On how many of 100 evenings does the alarm ring?",
                   {}, answers=["On none", "On about 6", "On about 10", "On about 20"],
                   look="the two violet towers on the office. Their height is the belief: how sure is the robot of the north hall, how sure of the south hall?",
                   after="How sure is the robot when one answer leads by two? Why does it not stop at exactly 90%?"),
        Experiment("How sure is sure enough?", "Which limit has the smallest bill?",
                   [{"SURE": 0.75}, {"SURE": 0.95}, {"SURE": 0.99}, {"SURE": 0.9999}], answers=["75%", "95%", "99%", "99.99%"],
                   after="Compare the four calculated averages with the best bill. What do you pay for at 75%, and what at 99.99%?"),
        Experiment("The price of a mistake", "The robot now calculates its own rule. How many looks more does it take on average if a mistake costs 6,000\u00a0s and not 60\u00a0s?",
                   [("cheap mistake: 60 s", {**BEST, "PRICE_WRONG": 60}), ("600 s", BEST), ("expensive mistake: 6,000 s", {**BEST, "PRICE_WRONG": 6000})],
                   answers=["No look more", "About 7 looks more", "About 100 looks more"],
                   look="the two lines in the curve of the belief. They move apart."),
        Experiment("Dark museum, bright museum", "A look is right with a chance of 60% or of 95%. What does the best rule do in the dark?",
                   [("dark: 60%", {**BEST, "EYE": 0.60}), ("bright: 95%", {**BEST, "EYE": 0.95})],
                   answers=["It looks many times", "It asks at once", "It goes at once"],
                   after="Try 70% and 75% as well. Where does the robot begin to look for itself?"),
        Experiment("A hint before the first look", "A cleaner says: “I think it was the north hall.” She is right on 80% of the evenings, or on 98%.",
                   [("80%", {**BEST, "START": 0.80}), ("98%", {**BEST, "START": 0.98})],
                   answers=["It looks in both cases", "With 98% it goes without a look", "It never looks"],
                   after="With 98% the alarm rings on 2 evenings of 100. Why does the robot not look at least once?"),
        Experiment("Nobody is there", "Dark museum, and nobody answers. What does the best rule do with a camera of 55%, and what with 60%?",
                   [("55%, nobody there", {**BEST, "EYE": 0.55, "PRICE_ASK": None}), ("60%, nobody there", {**BEST, "EYE": 0.60, "PRICE_ASK": None})],
                   answers=["It gives up at once with both", "It gives up at 55%, it looks at 60%", "It looks with both"],
                   after="How sure is the robot at 60% when it goes? Is this sure enough for you?"),
        Experiment("Look again from the same place", "The robot stands still. It says that it is 98.5% sure. In how many of 100 cases is it right?",
                   [("it stands still", {"SURE": 0.95, "NEW_PLACE": False}), ("it moves before each look", {"SURE": 0.95})],
                   answers=["In 98 or 99", "In about 95", "In about 90"],
                   after="Would more looks from the same place help? Try SURE = 0.99. And watch an evening with the reflection: LUCK = 15."),
        Experiment("Your own rule", "Can you write a rule that costs less than 60 s? Is it still good with a camera of 60%?",
                   [("my rule", {"RULE": "mine"}), ("my rule, camera 60%", {"RULE": "mine", "EYE": 0.60})],
                   task="Write my_rule() in left_or_right.py, save it and press a button. The buttons set all other values as delivered. "
                        "Your rule may use the prices, too.",
                   after="Compare the calculated average with the best bill."),
    ],
    live=[Value("north", "Belief: north hall"), Value("looks", "Looks", "", 0)],
    plots=[
        Map("The museum from above, and the belief on the scale", x=(-0.3, 10.3), y=(-0.4, 6.4), drawing=MUSEUM,
            tracks=[Track("x", "y", "Robot", "act"), Track("scale", "height", "Belief", "think")]),
        Plot("Belief that this is the north hall (1 = certain, 0 = certain that it is the south hall)", [Line("belief", "belief", "think"), Line("right", "goes right from here up", "act"), Line("left", "goes left from here down", "act")], y=(0, 1)),
    ],
    results=[Value("evening", "This evening"), Value("bill", "Its bill", "s", 0), Value("exact", "Average bill, calculated", "s", 1),
             Value("played", "10,000 evenings, played (s)"), Value("looks", "Looks, average", "", 1), Value("alarm", "Alarm"), Value("asked", "Asks or gives up"),
             Value("says", "Says it is sure, when it goes"), Value("correct", "Is right, when it goes"), Value("best", "Best bill (independent looks)", "s", 1)],
)
