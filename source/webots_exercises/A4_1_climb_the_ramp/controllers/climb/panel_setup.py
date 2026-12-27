"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Map, Number, Panel, Plot, Value
from tools import MAP

panel = Panel(
    lecture="A4, part 1",
    title="Climb the ramp",
    text="A delivery robot (20 kg) with its load (20 kg) drives to a ramp of 12° and has to reach the green line at the top. You choose the "
         "**gear**: how many times the motor turns for one turn of the wheel. When the wire in a motor reaches **125 °C**, the driver "
         "switches off.",
    delivered={"GEAR": 10, "SPEED": 1.0, "LOAD": 20.0, "BATTERY": 24.0},
    parameters=[
        Number("GEAR", "Gear ratio", 3, 150, step=1, help="The motor turns this many times for one turn of the wheel."),
        Number("SPEED", "Wanted speed", 0.2, 2.5, step=0.1, unit="m/s"),
        Number("LOAD", "Load", 0.0, 100.0, step=5.0, unit="kg", help="The robot itself weighs 20 kg."),
        Number("BATTERY", "Voltage of the battery", 6.0, 30.0, step=1.0, unit="V", help="A battery of 24 V has less voltage when it is almost empty."),
    ],
    experiments=[
        Experiment("As delivered: gear 10", "Does the robot arrive at the top?", {}, answers=["Yes", "It stops at the foot of the ramp", "It stops on the way up"],
                   look="the temperature, and the current of each motor.",
                   after="The motor was strong enough to climb. So why did the robot not arrive?"),
        Experiment("A smaller gear", "What happens at the foot of the ramp with gear 5?", {"GEAR": 5},
                   answers=["It climbs faster", "It climbs, but slower", "It does not get up"],
                   after="With half the gear ratio, the same torque at the wheel needs twice the current. How much would that be? How much flows at 24 V when the motor stands still?"),
        Experiment("A larger gear", "Which one is faster, gear 30 or gear 100? Which one stays cooler?", [{"GEAR": 30}, {"GEAR": 100}],
                   answers=["30 is faster, 100 is cooler", "100 is faster, 30 is cooler", "30 is faster and cooler", "100 is faster and cooler"],
                   after="Compare the current on the ramp with your calculation. How fast can the motor turn at 24 V, and what is left at the wheel?"),
        Experiment("In a hurry", "The robot should drive at 2 m/s. Which of these three gears is the fastest? What does it cost?",
                   [{"SPEED": 2.0, "GEAR": 30}, {"SPEED": 2.0, "GEAR": 20}, {"SPEED": 2.0, "GEAR": 15}], answers=["Gear 30", "Gear 20", "Gear 15"],
                   after="Look at the time and at the heat in the table. Would you buy the fastest gear, if the ramp were ten times as long?"),
        Experiment("Twice the weight", "Gear 30 with a load of 60 kg: 80 kg in total instead of 40. How much more heat than with 20 kg?",
                   [("20 kg of load", {"GEAR": 30, "LOAD": 20.0}), ("60 kg of load", {"GEAR": 30, "LOAD": 60.0})], answers=["The same", "About twice", "About three to four times"],
                   after="Twice the torque needs twice the current. How does the heat in each second depend on the current?"),
        Experiment("A weak battery", "Gear 40, first with a good battery, then with a weak one. What does the weak battery take away on this ramp?",
                   [("24 V", {"GEAR": 40, "BATTERY": 24.0}), ("18 V", {"GEAR": 40, "BATTERY": 18.0})], answers=["Force", "Speed", "Both"],
                   after="Compare the current on the ramp in both runs. What decides about the current, the battery or the load?"),
        Experiment("Find the window", "Which gears bring the load to the top? Which one would you buy?", [],
                   task="Press **Back to the values in the program**. Then change only **GEAR**, and press **Run with these values**. Each run puts one mark on the map: a green dot arrives, a red cross does not. "
                        "The number at a dot is the speed on the ramp. Try at least five gears between 8 and 150. Which of them stay cool, and which keep the "
                        "speed that we ordered? The calculation in the lecture asks for more than the map: 1 m/s, on a ramp without an end."),
        Experiment("Keep the speed", "We ordered 1 m/s, but the robot climbs more slowly. Can you repair this?", [],
                   task="Take GEAR 30, and the other values as in the program. The program gives the voltage for the wanted speed without load, plus a part "
                        "for the present error (a P controller). Keep both, and add an I part in **climb.py**: before the loop total = 0.0, in the "
                        "formula for voltage + 1.0 * GEAR * total, and after the limits of the battery: if abs(voltage) < BATTERY: total += error * 0.004. "
                        "Try other numbers than 1.0, too. When does the robot climb with 0.99 to 1.01 m/s?"),
    ],
    live=[Value("speed", "Speed of the wheels", "m/s", 2), Value("current", "Current in one motor", "A", 1), Value("temperature", "Temperature of the wire", "°C", 0)],
    plots=[
        Plot("Temperature of the wire in the motor", ["temperature"], unit="°C", y=(0, 140), marks=[(125, "the driver switches off")]),
        Map(MAP, x=(0.5, 7.4), y=(-0.65, 5.6), tracks=[], bar=False),
    ],
    results=[Value("end", "End"), Value("time", "Time to the top", "s", 1), Value("hot_after", "Too hot after", "s", 1), Value("hottest", "Hottest", "°C", 0), Value("ramp_current", "Current on the ramp", "A", 1),
             Value("ramp_speed", "Speed on the ramp", "m/s", 2), Value("heat", "Heat in the wires", "J", 0)],
    restart="reload",
)
