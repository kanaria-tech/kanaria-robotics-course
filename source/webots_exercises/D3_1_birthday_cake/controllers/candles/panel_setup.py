"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Number, Panel, Plot, Track, Value
from tools import MAP, cake_from_above

SLOW = {"BINS": 256, "SECONDS_PER_TOKEN": 0.02}
FLOW = {"OUTPUT": "flow", "SECONDS_PER_TOKEN": 0.02}
TURNING = {**FLOW, "CAKE_SPEED": 6}

panel = Panel(
    lecture="D3, part 1",
    title="The birthday cake",
    text="A small arm carries a flame and lights twelve candles. The guests wait for 60 seconds. Its “network” is a program that "
         "knows the right movement for a cake that stands still, but it may write it down only in the way that **you** allow. Its camera has a small "
         "error of about 0.4 mm. The program checks the flame every 0.02 seconds. The next candle burns when the flame is less than 4 mm beside its "
         "wick and less than 3 mm above it at six checks in a row, also while the arm waits.",
    delivered={"BINS": 16, "CHUNK": 50, "LARGEST": 6.0, "OUTPUT": "bins", "SECONDS_PER_TOKEN": 0.0, "CAKE_SPEED": 0, "SEED": 3},
    parameters=[
        Number("BINS", "Bins for each number", 2, 256, step=1, help="Into how many pieces is each axis cut? Only for bins."),
        Number("CHUNK", "Movements per answer", 1, 100, step=1, help="50 movements are one second. The arm looks again only after the last one."),
        Number("LARGEST", "Range of the bins, from − to +", 1.0, 150.0, step=1.0, unit="mm", help="The network never wants more than 6 mm on one axis, and the arm cannot do more than 7 mm. Only for bins."),
        Choice("OUTPUT", "Way of writing", {"bins": "bins", "compressed": "compressed (waves)", "flow": "flow"}),
        Number("SECONDS_PER_TOKEN", "Time for one token", 0.0, 0.1, step=0.005, unit="s",
               help="0: no delay. With flow there are no tokens: every value above 0 means 0.073 s for one answer."),
        Number("CAKE_SPEED", "The cake turns", -20, 20, step=1, unit="° per second"),
        Number("SEED", "Random numbers", 1, 1000, step=1, help="Another number: other small errors of the camera. The same number: the same run."),
    ],
    experiments=[
        Experiment("Finer bins", "One bin is less than 1 mm wide, and the flame may be 4 mm beside the wick. Can 16 bins fail?",
                   [("16 bins, as delivered", {}), ("24 bins", {"BINS": 24}), ("32 bins", {"BINS": 32}), ("256 bins", {"BINS": 256}),
                    ("15 bins", {"BINS": 15})],
                   answers=["No, all twelve candles burn", "Yes, some stay dark", "Yes, none burns"],
                   look="the small circles on the map. The flame has to be inside, and low.",
                   after="15 bins are coarser than 16. Which movement can the arm write with 15 bins, but not with 16?"),
        Experiment("Look more often", "Only four bins: one bin is 3 mm wide. Can four bins be enough?",
                   [("4 bins, 10 movements", {"BINS": 4, "CHUNK": 10}), ("4 bins, 1 movement", {"BINS": 4, "CHUNK": 1})],
                   answers=["In neither run", "Only in the run with 1 movement", "In both runs"],
                   after="The numbers are equally coarse in both runs. What happens to the errors between two looks? Try 2 and 3 movements, too."),
        Experiment("A strange example", "One demonstration had a jump of 120 mm, and the bins must cover it. What does a wider range change?",
                   [("−60 to +60 mm", {"BINS": 256, "LARGEST": 60.0}), ("−120 to +120 mm", {"BINS": 256, "LARGEST": 120.0})],
                   answers=["Nothing, 256 bins are enough", "It gets slower", "At last no candle burns"],
                   after="How wide is one bin with −120 to +120 mm? Compare it with experiment 1."),
        Experiment("Slow writing", "Every token costs 0.02 s, and every movement needs three tokens. For how much of the time does the arm stand still?",
                   [("50 movements", SLOW), ("10 movements", {**SLOW, "CHUNK": 10}), ("1 movement", {**SLOW, "CHUNK": 1})],
                   answers=["Less than a quarter", "About half", "About three quarters"],
                   look="the steps of the curve: how many candles burn, and when.",
                   after="A long answer needs fewer looks. Why does it not save time?"),
        Experiment("Other ways of writing", "The same network, but it writes waves, or no tokens at all. Which one is faster, and why?",
                   [("compressed", {**SLOW, "OUTPUT": "compressed"}), ("flow", {**SLOW, "OUTPUT": "flow"})],
                   answers=["Compressed", "Flow", "Both like bins"],
                   after="How many tokens did each run write? The table of results counts them."),
        Experiment("The cake turns", "The cake turns by 6° per second, so a candle moves 9 mm in one second. Look often, or look rarely?",
                   [(f"{n} movement{'s' if n > 1 else ''}", {**TURNING, "CHUNK": n}) for n in (1, 5, 10, 25, 50)],
                   answers=["As often as possible", "Something between", "As rarely as possible"],
                   look="the path of the flame. The map turns with the cake, so a flame that stands still draws a curve.",
                   after="Turn the cake half as fast. Which length is best now?"),
        Experiment("Can one have both?", "Ask for 50 movements, but use only the first 10 and look again. What happens on the turning cake?", [],
                   answers=["Like asking for 50", "Like asking for 10", "Better than both"],
                   task="In **candles.py** change **party.execute(chunk, tokens)** to **party.execute(chunk[:10], tokens)** and save the file. "
                        "Run experiment 6 with 50 movements again, and compare it with the runs with 50 and with 10 movements. Then change the line back.",
                   after="Here an answer takes the same time for 10 and for 50 movements. Why do real robots ask for more than they use?"),
    ],
    live=[Value("candles", "Candles that burn", "of 12", 0), Value("height", "Flame above the wicks", "mm", 0), Value("waited", "Waited for the network", "s", 1), Value("failed", "Failed tries", "", 0)],
    plots=[
        Map(MAP, x=(-14, 14), y=(-14, 13), tracks=[Track("across", "away", "Flame")], drawing=cake_from_above(), unit="cm"),
        Plot("Candles that burn", ["candles"], y=(0, 12)),
    ],
    results=[Value("candles", "Candles", "of 12", 0), Value("time", "Time", "s", 1), Value("waited", "Waited for the network", "s", 1),
             Value("failed", "Failed tries", "", 0), Value("looks", "Looks", "", 0), Value("tokens", "Tokens", "", 0)],
    restart="reload",
)
