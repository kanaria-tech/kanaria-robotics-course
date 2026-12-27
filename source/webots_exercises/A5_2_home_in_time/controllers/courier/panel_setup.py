"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Number, Panel, Plot, Switch, Track, Value
from tools import MAP, SWITCH_OFF

PLAN = {"RULE": "plan", "RESERVE": 3.0}

panel = Panel(
    lecture="A5, part 2",
    title="Home in time",
    text="A courier robot leaves its garage and drives down the street. The first 400 m go downhill, then the street is flat. "
         "It must turn round early enough: **get as far as possible, and always come home**. One second here is one minute for the robot.",
    delivered={"RULE": "turn_back", "RESERVE": 3.0, "SPEED": 1.0, "LOAD": 0, "COLD": False, "BATTERY": 36.0},
    parameters=[
        Choice("RULE", "When does it turn round?", {"turn_back": "turn_back()", "plan": "plan"},
               help="turn_back(): the function in the program. As delivered, it says yes at half of the energy. Plan: the energy for the way home, piece by piece, and the reserve."),
        Number("RESERVE", "Reserve", 0.0, 25.0, step=0.5, unit="Wh", help="For the rule “plan”. The delivered turn_back() does not use it."),
        Number("SPEED", "Speed", 0.3, 3.0, step=0.1, unit="m/s"),
        Number("LOAD", "Parcels", 0, 40, step=5, unit="kg", help="The rule “plan” does not know about them."),
        Switch("COLD", "A winter day, −10 °C", help="The gauge does not know about it."),
        Number("BATTERY", "Battery, full", 12.0, 60.0, step=1.0, unit="Wh"),
    ],
    experiments=[
        Experiment("Half and half", "As delivered, the robot turns round when half of the energy is gone. Half for each way: is that fair? Where will it stop?", {},
                   answers=["At home, with some energy left", "Just at home", "Before it is at home"], look="the slope of the red line on the hill.",
                   after="What is different on the way back? Calculate it: the first 400 m need 40 W, the last 400 m need 119 W, both at 1 m/s."),
        Experiment("A better rule", "The robot now calculates the energy for the way home, piece by piece, and adds a reserve of 3 Wh. How far does it get?", dict(PLAN),
                   answers=["Farther than 1,000 m", "800 to 1,000 m", "Less than 800 m"], after="The grey line is the run before (tick others in the table). Read the gauge at 400 m and at home: how much energy did the hill need?",
                   task="Or write the rule yourself, in the function **turn_back** in courier.py. Save the file, press **Back to the values in the program**, choose **turn_back()** and run it. The README has the numbers that you need."),
        Experiment("The speed", "The better rule stays. Experiment 2 was at 1.0 m/s. Which speed gets farthest and still comes home?", [dict(PLAN, SPEED=v) for v in (0.5, 1.5, 2.0)],
                   answers=["0.5 m/s", "1.0 m/s", "1.5 m/s", "2.0 m/s"], after="Slow driving needs little power, but for a long time. And at 2.0 m/s look at the voltage. Run 2.0 m/s again with RESERVE = 5."),
        Experiment("The parcels", "20 kg of parcels, and the same rule. It does not know about them. Where does the robot stop?", dict(PLAN, LOAD=20),
                   answers=["At home", "On the hill", "On the flat street"], after="Which number of the rule would you change?"),
        Experiment("Winter", "It is −10 °C, and the rule is the same as in experiment 2. Does it come home?", dict(PLAN, COLD=True),
                   answers=["Yes, but just", "No, it stops on the hill", "No, it stops on the flat street"], look="the gauge and the voltage, when the robot stops.",
                   after="The gauge still shows energy. Why can the robot not use it?"),
        Experiment("A winter reserve", "How large must the reserve be on this winter day? And how much shorter is the trip then?", [dict(PLAN, COLD=True, RESERVE=r) for r in (10.0, 14.0)],
                   answers=["10 Wh are enough", "14 Wh are enough", "Both are too small"], after="Compare the farthest point with the one of experiment 2. Now try 13.0 and 13.5 Wh, and then 14 Wh with 1.1 m/s: how safe is this reserve?"),
    ],
    live=[Value("distance", "From home", "m", 0), Value("gauge", "Gauge", "Wh", 1), Value("volt", "Voltage of one cell", "V", 2)],
    plots=[
        Map(MAP, x=(-1.8, 12.8), y=(-2.6, 11.0), tracks=[Track("x", "out", "way out", "sense"), Track("x", "back", "way home", "act")], unit="× 100 m", bar=1),
        Plot("Voltage of one cell", ["volt"], unit="V", y=(2.8, 4.2), marks=[(SWITCH_OFF, "the battery switches off")]),
    ],
    results=[Value("end", "End"), Value("farthest", "Farthest point", "m", 0), Value("missing", "Still to go", "m", 1), Value("gauge", "Gauge at the end", "Wh", 1),
             Value("minutes", "Time", "min", 0)],
)
