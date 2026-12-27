"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Number, Panel, Plot, Switch, Track, Value, box, text

WALLS = [box(14, side * 1.8, 29, 0.2, "grey") for side in (1, -1)]
SCENES = [text(8, -2.8, "1 comes towards you"), text(11, 2.8, "2 reads"), text(18.5, -2.8, "3 two people talk"), text(23.5, 2.8, "4 walks ahead")]
PEOPLE = ["1 walker", "2 reader", "3 left talker", "3 right talker", "4 slow walker"]
POLITE = {"POLITE": 1}

panel = Panel(
    lecture="E2",
    title="After you",
    text="A cart brings books through a library corridor of 28 metres. It meets five people in four situations. "
         "**You decide how polite it is**, and you find out what politeness costs. Each situation starts with 10 points for comfort. "
         "Points are lost if the cart comes closer than 60 cm, if it drives faster than 0.5 m/s within 1 m of a person, if somebody steps aside or cannot walk forward, "
         "or if it drives between two people who talk. A situation that the cart never reaches counts 0. "
         "We invented these points. Nobody asked real people, and good points say nothing about safety.",
    delivered={"POLITE": 0, "PERSONAL_SPACE": 0.8, "ANNOUNCE": 8.0, "SIDE": "right", "EXCUSE_ME": False},
    parameters=[
        Number("POLITE", "Price of discomfort", 0, 20, step=0.5, help="0: the cart ignores discomfort. The higher, the more it avoids unpleasant ways."),
        Number("PERSONAL_SPACE", "Personal space", 0.2, 2.0, step=0.1, unit="m", help="The distance that feels fine. In front of a person it is 30% more."),
        Number("ANNOUNCE", "Plan with people up to this far ahead", 2.0, 10.0, step=0.5, unit="m", help="Metres along the corridor. The person counts from the next plan on; there are about five per second."),
        Choice("SIDE", "Preferred side to pass", {"right": "right side", "left": "left side"}, help="In this corridor people keep to the right."),
        Switch("EXCUSE_ME", "A blocked cart asks for room"),
    ],
    experiments=[
        Experiment("As delivered", "This cart plans without discomfort: people are boxes. Which of the four meetings gets the fewest points?", [("POLITE = 0", {})],
                   answers=["1 somebody comes towards the cart", "2 somebody reads", "3 two people talk", "4 somebody walks slowly ahead"],
                   look="the yellow rings: here the cart is closer than 60 cm. The Webots console prints the points of all four meetings.",
                   after="Nobody was touched in this run. Is that enough? One run without a contact is no proof of safety, and safe and comfortable are two different goals."),
        Experiment("What does politeness cost?", "Discomfort gets a price: 1, then 3, then 10. How many seconds does the cart lose with the price 1?",
                   [(f"POLITE = {p}", {"POLITE": p}) for p in (1, 3, 10)], answers=["About 1 second", "About 5 seconds", "About 10 seconds"],
                   look="the two people who talk, at the price 10.", after="Run all three first. Then ask: when is standing still cheaper than every way past the people?"),
        Experiment("Excuse me", "The very polite cart may ask for room now. Who solves the problem?", [("POLITE = 10, the cart asks", {"POLITE": 10, "EXCUSE_ME": True})],
                   answers=["The planner", "The people", "Nobody"], after="The planner calculates that people go on as they do now. What does it leave out?"),
        Experiment("A late decision", "The cart plans with a person who is up to 8, 5 or 2 metres ahead. What happens to the points of the first person?",
                   [(f"ANNOUNCE = {a} m", {**POLITE, "ANNOUNCE": a}) for a in (8.0, 5.0, 2.0)],
                   answers=["No difference", "Later is worse", "Later is better, the cart disturbs for a shorter time"],
                   look="the column “First person”.", after="How early would you like to see which way a cart takes?"),
        Experiment("The other side", "The cart plans with a person only from 4 metres on: first on the usual side, then on the other one. What will the first person do?",
                   [("ANNOUNCE = 4 m, right", {**POLITE, "ANNOUNCE": 4.0}), ("ANNOUNCE = 4 m, left", {**POLITE, "ANNOUNCE": 4.0, "SIDE": "left"}),
                    ("ANNOUNCE = 8 m, left", {**POLITE, "SIDE": "left"})],
                   answers=["Pass without a problem", "Step to the other side than the cart", "Step to the same side as the cart, and come no step forward"],
                   look="the first meeting. Slow the simulation down if it is too quick.", after="In the third run the cart plans with the person from 8 metres on. Is the left side as good as the right one now? Who else stands on the left?"),
        Experiment("Your own discomfort", "What is unpleasant for you? The given function brings 8.3 points with POLITE = 2. Can your own function reach 8.9 points or more, and does the cart still arrive?", [("my function, POLITE = 2", {"POLITE": 2})],
                   task="Open **controllers/library_cart/library_cart.py** and change the function **discomfort(gap, ahead, left, speed)**. It gives back a number: "
                        "0 is not unpleasant at all. Distances are in metres, the speed is in m/s. An idea: a slow cart is less unpleasant than a fast one, and people need more room. "
                        "Save the file, then press the button.",
                   after="Do the points agree with what you see? If not, who is right?"),
    ],
    live=[Value("time", "Time", "s", 1), Value("gap", "To the nearest person", "m", 2), Value("speed", "Speed", "m/s", 2)],
    plots=[
        Map("The corridor from above", x=(-0.7, 28.7), y=(-4.8, 3.8), drawing=WALLS + SCENES,
            tracks=[Track("x", "y", "Cart", "act")] + [Track(f"x{k}", f"y{k}", name, "sense") for k, name in enumerate(PEOPLE)]),
        Plot("Distance to the nearest person (up to 3 m)", ["gap"], unit="m", y=(0, 3), marks=[(0.6, "too close")]),
    ],
    results=[Value("comfort", "Comfort (0 to 10)", "", 1), Value("first", "First person", "", 1), Value("gap", "Smallest distance", "cm", 0),
             Value("time", "Arrived after", "s", 1), Value("stopped", "Stopped at", "m", 1)],
    restart="reload",
)
