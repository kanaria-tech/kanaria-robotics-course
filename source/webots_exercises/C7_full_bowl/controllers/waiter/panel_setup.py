"""What the control panel in the browser shows. You do not need to change this file."""
from cafe_map import COUNTER, GUEST, ROOM, SLIPPERY, START, TABLES
from panel import Choice, Experiment, Map, Number, Panel, Plot, Track, Value, box, circle, line, text


def drawing(slippery=False):
    """The café from above."""
    left, front, right, back = COUNTER
    d = [box((left + right) / 2, (front + back) / 2, right - left, back - front), circle(*GUEST, 0.15, "ok"),
         line([(0, 0), (8, 0), (8, 5), (0, 5), (0, 0)], "ink", 2), text(GUEST[0], 4.3, "guest"), text(START[0], 0.3, "kitchen"), text(2.0, 1.9, "counter")]
    d += [circle(x, y, r, "grey") for x, y, r in TABLES]
    if slippery:
        a, b, c, e = SLIPPERY
        d += [box((a + c) / 2, (b + e) / 2, c - a, e - b, "sense"), text(c - 0.45, b + 0.15, "slippery")]
    return d


panel = Panel(
    lecture="C7",
    title="The full bowl",
    text="A robot waiter carries a full bowl of soup around a counter to a guest. It plans a **short piece** of its movement, drives the first "
         "step, and plans again. A colleague rolls a trolley across its way and does not look. The **violet dots** on the floor are the plan "
         "at this moment, the bars at the top of the 3D view are the same plan as a list of numbers. The soup runs over when it tilts by "
         "more than **15°**. The clock of this page also counts the time before each trip in which the soup comes to rest: one second, after a collision a few seconds.",
    delivered={"WAITING": 1.0, "SPILLING": 3.5, "CLOSENESS": 10.0, "LOOK_AHEAD": 2.5, "PLAN_EVERY": 0.1, "GRIP": 0.6, "FLOOR": "dry", "TROLLEY": "crosses",
               "METHOD": "plan", "SOUPS": 1, "LUCK": 1},
    parameters=[
        Number("WAITING", "Price of waiting", 0.0, 10.0, step=0.1, help="Points per second for every metre that is still to go."),
        Number("SPILLING", "Price of strong pushes", 0.0, 20.0, step=0.1, help="Points per second: this number times the push squared."),
        Number("CLOSENESS", "Price of being close to things", 0.0, 100.0, step=1.0, help="Points per second, as soon as a gap is smaller than 40 cm."),
        Number("LOOK_AHEAD", "Look ahead", 0.2, 5.0, step=0.1, unit="s", help="How long is the piece that it plans? Only for the method that plans again and again."),
        Number("PLAN_EVERY", "Time between two plans", 0.1, 5.0, step=0.1, unit="s", off="one plan at the start, never again",
               help="Only for the method that plans again and again."),
        Number("GRIP", "Grip that the plan assumes", 0.03, 1.0, step=0.01, help="The coefficient of friction in the model. 0.6 fits the dry floor, 0.05 the slippery one."),
        Choice("FLOOR", "The real floor at the end of the counter", {"dry": "Dry (grip 0.6)", "slippery": "Slippery (grip 0.05)"}),
        Choice("TROLLEY", "The colleague with the trolley", {"none": "Stays away", "crosses": "Crosses the room", "hesitates": "Stops now and then"}),
        Choice("METHOD", "Method", {"plan": "Plans again and again", "simple": "One movement, calculated once; waits at the crossing"}),
        Number("SOUPS", "Bowls, one after the other", 1, 100, step=1, help="The trolley comes at another moment each time. After 40 seconds the guest has gone."),
        Number("LUCK", "Luck", 1, 1000, step=1, help="Another number: other moments for the trolley. The same number: the same moments again."),
    ],
    experiments=[
        Experiment("As delivered", "The robot and the trolley want to pass the same place. What will the robot do?", {},
                   answers=["Stop and wait", "Drive faster and go first", "Change its way and its speed a little"],
                   look="the violet dots in the 3D view. How do they change while the trolley comes nearer?",
                   after="No line of the program says who goes first. Where does the decision come from?"),
        Experiment("Another price list", "The trolley stays away. Only the price of strong pushes changes. How does the best movement change? One bowl each.",
                   [("almost free", {"SPILLING": 0.5, "TROLLEY": "none"}), ("as delivered", {"TROLLEY": "none"}), ("very expensive", {"SPILLING": 12.0, "TROLLEY": "none"})],
                   answers=["Only the speed changes", "The speed and the way change", "Nothing changes"],
                   look="the time, the tilt of the soup and the way around the end of the counter.",
                   after="Which of the three is the best movement? Who should decide this in a restaurant?"),
        Experiment("How far ahead?", "It looks 0.5 s ahead, then 1 s, then 4 s. Which is the shortest of them that brings the soup within 40 s? One bowl each.",
                   [("0.5 s", {"LOOK_AHEAD": 0.5, "TROLLEY": "none"}), ("1 s", {"LOOK_AHEAD": 1.0, "TROLLEY": "none"}), ("4 s", {"LOOK_AHEAD": 4.0, "TROLLEY": "none"})],
                   answers=["0.5 s", "1 s", "Only 4 s"],
                   after="A push costs points now. When does it bring points back? Compare also the time for one plan."),
        Experiment("How often?", "The colleague stops now and then. The robot brings ten bowls. How many arrive full if it plans less often?",
                   [("every 0.1 s", {"TROLLEY": "hesitates", "SOUPS": 10}), ("every 1 s", {"PLAN_EVERY": 1.0, "TROLLEY": "hesitates", "SOUPS": 10}),
                    ("every 2 s", {"PLAN_EVERY": 2.0, "TROLLEY": "hesitates", "SOUPS": 10})],
                   answers=["10, 10 and 10", "10, about 8 and about 3", "10, about 2 and 0"],
                   look="Fast, at the top of this page, saves time. The console of Webots prints one line for each bowl.",
                   after="Between two plans the robot carries out the old pushes. How far does the trolley roll in this time?"),
        Experiment("The plan is wrong about the floor", "The floor is slippery, and the plan does not know it. Does planning every 0.1 s save the soup? Ten bowls each.",
                   [("plan assumes 0.6", {"FLOOR": "slippery", "SOUPS": 10}), ("plan assumes 0.05", {"FLOOR": "slippery", "GRIP": 0.05, "SOUPS": 10})],
                   answers=["Yes, it corrects quickly enough", "No, only the right grip helps"],
                   after="Each new plan starts from the right place. What does it still promise that the floor cannot keep?"),
        Experiment("The simple way", "One movement, calculated once before the start, and a rule: drive on only if the trolley cannot come near. How much slower is it?",
                   [("empty room, one bowl", {"METHOD": "simple", "TROLLEY": "none"}), ("trolley crosses, ten bowls", {"METHOD": "simple", "SOUPS": 10}),
                    ("it stops now and then, ten bowls", {"METHOD": "simple", "TROLLEY": "hesitates", "SOUPS": 10})],
                   answers=["Slower both times", "Equal in the empty room, slower with the trolley", "Equal both times"],
                   after="For which restaurant would you buy the simple robot?"),
        Experiment("The watchman", "Can the robot notice by itself that its plan is no longer good? It plans only once per second here. Ten bowls each.",
                   [("trolley stops now and then", {"PLAN_EVERY": 1.0, "TROLLEY": "hesitates", "SOUPS": 10}), ("slippery floor, trolley crosses", {"PLAN_EVERY": 1.0, "FLOOR": "slippery", "SOUPS": 10})],
                   answers=["It helps more against the trolley", "It helps more on the slippery floor", "It helps equally"],
                   task="1. Press both buttons with the program as delivered. 2. Write the function **watch** in **waiter.py**, save, and reload the world. It gets two distances in "
                        "metres: how far is the robot from the place where the plan expects it, and how far is the trolley? Good first limits are 0.05 and 0.10. 3. Press both buttons again and compare the lines of the table."),
        Experiment("Your own price list", "Find a price list that serves ten bowls faster than ours, and all of them full.",
                   [("our list", {"SOUPS": 10}), ("our list, other moments", {"SOUPS": 10, "LUCK": 2})],
                   answers=["Easy: the first try", "Possible, but it needs some tries", "Not possible"],
                   task="Put **watch** back to **return False, grip** first. Press both buttons: these are the times to beat. Then change only **WAITING**, **SPILLING** and "
                        "**CLOSENESS** below, with SOUPS = 10, once with LUCK = 1 and once with LUCK = 2. Your list is better only if all 20 bowls are full."),
    ],
    live=[Value("speed", "Speed", "m/s", 2), Value("lean", "Tilt of the soup now", "°", 1), Value("ahead", "Length of the plan", "m", 1)],
    plots=[
        Map(ROOM, x=(-0.1, 8.1), y=(-0.1, 5.1), tracks=[Track("x", "y", "Robot", "act"), Track("tx", "ty", "Trolley", "power"), Track("px", "py", "Plans of the first trip, one for each half second", "think")],
            drawing=drawing()),
        Plot("Tilt of the soup", ["lean"], unit="°", marks=[(15, "runs over")]),
    ],
    results=[Value("good", "Served and full"), Value("end", "End"), Value("time", "Mean time of the served trips", "s", 1), Value("tilt", "Largest tilt", "°", 1),
             Value("spilled", "Spilled", "", 0), Value("touched", "Touched", "", 0), Value("gap", "Smallest gap", "cm", 0), Value("plans", "Plans per bowl", "", 0),
             Value("ms", "Mean time for one plan", "ms", 0)],
)
