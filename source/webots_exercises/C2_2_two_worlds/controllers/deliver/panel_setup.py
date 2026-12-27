"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Map, Number, Numbers, Panel, Switch, Track, Value, line, text

CHART = "Position of the cart (upwards) and time (to the right)"
LOADS = {"MASS": (2.0, 8.0)}
MEASURED = {"FRICTION": (2.0, 2.0), "DELAY": (0.05, 0.05)}


def chart(results=()):
    """Start, goal (with the 5 cm on both sides) and shelf, and the results of the parcels. One metre is drawn as long as two seconds."""
    return [line([(0, 0), (5, 0)], "grey", 1), line([(0, 3.0), (5, 3.0)], "ok", 1.5), line([(0, 3.3), (5, 3.3)], "ink", 2),
            line([(0, 2.9), (5, 2.9)], "ok", 0.7), line([(0, 3.1), (5, 3.1)], "ok", 0.7),
            text(-0.62, 0, "start 0 m"), text(-0.62, 2.95, "goal 1.50 m"), text(-0.62, 3.4, "shelf 1.65 m")] + [text(3.9, 2.4 - 0.36 * i, r) for i, r in enumerate(results)]


panel = Panel(
    lecture="C2, part 2",
    title="Trained here, used there",
    text="A cart practises in a short simulation: 300 trials with random gains. The best pair of gains then delivers six parcels in the **test world** (Webots). "
         "The test world has properties that the practice worlds do not know. **You choose the practice worlds.**",
    delivered={"MASS": (2.0, 2.0), "FRICTION": (1.0, 1.0), "DELAY": (0.0, 0.0), "MEASURE": False, "SEED": 3},
    parameters=[
        Numbers("MASS", "Mass of cart and parcel", [("from", 1.0, 40.0, 0.5), ("to", 1.0, 40.0, 0.5)], unit="kg",
                help="Two equal numbers: the same in all practice worlds. Two different numbers: another value between them in each of the 20 practice worlds."),
        Numbers("FRICTION", "Friction", [("from", 0.0, 10.0, 0.5), ("to", 0.0, 10.0, 0.5)], unit="N"),
        Numbers("DELAY", "Delay from the decision to the force", [("from", 0.0, 0.3, 0.01), ("to", 0.0, 0.3, 0.01)], unit="s"),
        Switch("MEASURE", "Measure the empty cart, no training"),
        Number("SEED", "Start number of the training", 1, 1000, step=1, help="Another number: other random trials and other practice worlds. The same number: the same run again."),
    ],
    experiments=[
        Experiment("As delivered", "One practice world: an empty cart, little friction, no delay. In practice, the cart becomes very fast. How many of the six parcels arrive in the test world?", {},
                   answers=["All 6", "Some", "None"], look="the curves. Where does each one end?",
                   after="0.54 s was the best time of 300 trials. What does the test world have that the practice world did not have?"),
        Experiment("Measure", "The empty cart gets one push of 12 N for half a second. How long does it take until it moves?", [("Push the cart", {"MEASURE": True})],
                   answers=["It moves at once", "About 0.05 s", "About 0.5 s"], look="what the program prints: how much faster it gets per second while it is pushed, and how much slower afterwards.",
                   after="The cart weighs 2 kg. Calculate the friction from the slowing down: force = mass times acceleration."),
        Experiment("Practise with the measured values", "Friction and delay in the practice world are now as in the test world. Is it enough to know the empty cart?",
                   [("measured friction and delay", MEASURED)], answers=["Yes, all 6 arrive", "Only some arrive", "None arrives"],
                   look="the curve of the empty cart (0 kg) near the goal. Does it become level?", after="Why do all five loaded carts crash? And if the empty cart trembles at the goal: why does our measurement of the time not see it?"),
        Experiment("Many loads", "Nothing is measured. But each of the 20 practice worlds has another mass between 2 and 8 kg. How many arrive?", [("MASS from 2 to 8 kg", LOADS)],
                   answers=["All 6", "Some", "None"], after="Friction and delay are wrong again. Why does the variety of the loads help all the same?"),
        Experiment("Both", "The measured friction and delay, and many loads. The cart becomes more careful. How much longer does the **empty** cart need than in experiment 3?", [("measured, and MASS from 2 to 8 kg", {**LOADS, **MEASURED})],
                   answers=["As long as before", "About 0.8 s longer", "More than 2 s longer"], look="the time of the parcel of 0 kg. In experiment 3 it was 0.62 s.",
                   after="Is this price worth paying? What would you do if you knew the parcel before?"),
        Experiment("Far too much", "Up to 40 kg, up to 10 N of friction, up to 0.3 s of delay. Can there be too much variety?",
                   [("everything varies strongly", {"MASS": (1.0, 40.0), "FRICTION": (0.0, 10.0), "DELAY": (0.0, 0.3)})], answers=["No, more is better", "Yes, the cart crashes", "Yes, the cart becomes slow"],
                   after="The best pair came in time in only 11 of its 20 practice worlds. Why did it win all the same? Remember that a cart that is too late counts as 6 s."),
        Experiment("Other random numbers", "Experiment 4 again, with four other start numbers. Do 5 parcels arrive every time?", [(f"SEED = {n}", {**LOADS, "SEED": n}) for n in (11, 12, 13, 15)],
                   answers=["Yes", "No"], after="Was the result of experiment 4 good, or lucky? The lecture repeats the training 200 times."),
        Experiment("Only the heaviest cart", "One practice world again: 8 kg, with the measured friction and delay. How many arrive?", [("MASS = 8 kg, measured friction and delay", {**MEASURED, "MASS": (8.0, 8.0)})],
                   answers=["All 6", "Only the heavy ones", "None"], after="Here it was easy to guess the worst case. Would it be easy for a robot with 30 joints?"),
    ],
    live=[Value("kg", "Parcel", "kg", 0), Value("position", "Position", "m", 2), Value("speed", "Speed", "m/s", 1)],
    plots=[Map(CHART, x=(-1.25, 5.1), y=(-0.75, 3.8), unit="s", drawing=chart(),
               tracks=[Track("seconds", f"parcel{i}", f"{kg} kg", colour) for i, (kg, colour) in enumerate(zip((0, 1, 2, 3, 4, 6), ("sense", "ok", "think", "power", "act", "ink")))])],
    results=[Value("delivered", "Parcels delivered (of 6)", "", 0), Value("average", "Average time", "s", 2), Value("failed", "Not delivered"), Value("practice", "Average in practice", "s", 2),
             Value("kp", "Pull kp", "N/m", 0), Value("kd", "Brake kd", "Ns/m", 0),
             Value("delay", "Delay", "ms", 0), Value("friction", "Friction", "N", 1), Value("push", "Real push", "N", 1)],
    restart="reload",
)
