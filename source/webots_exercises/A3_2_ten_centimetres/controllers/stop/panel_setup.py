"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Switch, Track, Value

STOPS = "Where did it stop? One row for each drive"
MEDIAN = {"FILTER": "median", "WINDOW": 9}

panel = Panel(
    lecture="A3, part 2",
    title="Stop ten centimetres before the wall",
    text="A cart drives towards a wall ten times and has to stop **10 cm** before it. The motor has no errors. The distance sensor is noisy and late, it shows too much, "
         "and dust can spoil single measurements. Its data sheet is in the README.",
    delivered={"FILTER": "none", "WINDOW": 1, "OFFSET": 0.0, "DELAY": 0.0, "SPEED": 0.5, "CALIBRATE": False, "SEED": 0},
    parameters=[
        Choice("FILTER", "Filter", ["none", "mean", "median"], help="none: the last measurement counts."),
        Number("WINDOW", "How many measurements does the filter use?", 1, 61, step=1, help="The sensor measures every 10 ms."),
        Number("OFFSET", "How much does the sensor show too much?", -0.05, 0.15, step=0.005, unit="m", help="This is subtracted from the filtered value."),
        Number("DELAY", "How old is the filtered value?", 0.0, 0.4, step=0.01, unit="s", help="Speed × delay is subtracted, too."),
        Number("SPEED", "Speed of the cart", 0.1, 1.5, step=0.05, unit="m/s"),
        Switch("CALIBRATE", "Stand still at 50 cm and measure"),
        Number("SEED", "Other noise and other dust", 0, 100, step=1, help="Each number gives ten other drives."),
    ],
    experiments=[
        Experiment("As delivered", "No filter, no correction. Where will the cart stop?", [("as delivered", {})],
                   answers=["Mostly too early", "Mostly too late", "Close to 10 cm"],
                   look="the grey line of the sensor. A sudden drop is a speck of dust.",
                   after="The program brakes as soon as one value is small enough. How many specks of dust does it need?"),
        Experiment("A filter", "Nine measurements, first the mean, then the median. Which one can ignore a speck of dust?",
                   [("mean of 9", {"FILTER": "mean", "WINDOW": 9}), ("median of 9", MEDIAN)],
                   answers=["The mean", "The median", "Both", "Neither of them"],
                   after="In which of the two runs do the dots lie closer together? And are they at the right place?"),
        Experiment("A longer filter", "41 measurements give a much smoother signal. Does the cart stop better now?",
                   [("mean of 41", {"FILTER": "mean", "WINDOW": 41}), ("median of 41", {**MEDIAN, "WINDOW": 41})],
                   answers=["Yes, smoother is better", "No difference", "No, it stops too late"],
                   look="the orange line, your estimate, and the teal line, the truth.",
                   after="How old is the value in the middle of 41 measurements? And how far does the cart move in this time?"),
        Experiment("Calibrate", "The cart stands still at exactly 500 mm. How much does the sensor show too much? Calculate OFFSET before you press the second button.",
                   [("stand still and measure", {**MEDIAN, "CALIBRATE": True}), ("with our OFFSET", {**MEDIAN, "OFFSET": 0.035})],
                   answers=["I take the mean", "I take the median"],
                   after="Which of the two numbers is changed by the dust?"),
        Experiment("The time", "The sensor needs 60 ms, and the filter makes the value older. Calculate DELAY before you press the button.",
                   [("with our DELAY", {**MEDIAN, "OFFSET": 0.035, "DELAY": 0.10})],
                   answers=["60 ms", "100 ms", "150 ms"],
                   after="By how many millimetres did the average change? Compare with speed × delay."),
        Experiment("Twice the speed", "The same settings at 1.0 m/s. Is the average still within 1 cm of the target?",
                   [("1.0 m/s", {**MEDIAN, "OFFSET": 0.035, "DELAY": 0.10, "SPEED": 1.0})],
                   answers=["Yes", "No, too early", "No, too late"],
                   after="Which part of the function estimate uses the speed?"),
        Experiment("All in one number", "Somebody sets DELAY to 0 and puts the whole error into OFFSET: 85 mm. Good at 0.5 m/s. And at 1.0 m/s?",
                   [("0.5 m/s", {**MEDIAN, "OFFSET": 0.085}), ("1.0 m/s", {**MEDIAN, "OFFSET": 0.085, "SPEED": 1.0})],
                   answers=["Also good", "Too early", "Too late"],
                   after="An offset and a delay look the same as long as one thing does not change. Which one?"),
        Experiment("Ten other drives", "The same settings, but other noise and other dust. How much does the average change?",
                   [("as delivered", {"SEED": 1}), ("with all corrections", {**MEDIAN, "OFFSET": 0.035, "DELAY": 0.10, "SEED": 1})],
                   answers=["By a few millimetres in both cases", "By some centimetres in both cases", "It depends on the settings"],
                   after="Compare with the runs of experiments 1 and 5. When are ten drives enough to judge a setting?"),
    ],
    live=[Value("measured", "The sensor says", "cm", 1), Value("guess", "Your estimate", "cm", 1), Value("stop", "Last stop, true distance", "cm", 1)],
    plots=[
        Map(STOPS, x=(-6, 60), y=(-4, 25), unit="cm", tracks=[Track("cart", "row", "the cart, until it brakes", "sense")]),
        Plot("Distance to the wall, drive after drive", [Line("measured", "sensor", "grey"), Line("truth", "truth", "sense"), Line("guess", "your estimate", "act")], unit="cm", y=(-30, 130)),
    ],
    results=[Value("average", "Average", "mm", 0), Value("spread", "Spread", "mm", 0), Value("crashes", "Crashes"), Value("still", "Standing still at 500 mm")],
    restart="reload",
)
