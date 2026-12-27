"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Value
from budget import BATTERIES, COMPUTERS, MOTORS, NETWORKS
from tools import BARS

BEST = {"SEE_FROM": 4.0, "EYES": "excellent"}
FIVE = {"SEE_FROM": 4.0, "EYES": "compressed", "COMPUTER": "robot computer"}


def parts(catalogue, words):
    """The options of a list with their most important numbers."""
    return {name: f"{name}: {words(p)}" for name, p in catalogue.items()}


panel = Panel(
    lecture="E4",
    title="One small wish",
    text="The courier brings blood samples from the ward to the laboratory: 30 m, two door sills, a ramp up and down, and a nurse who steps out of a door. "
         "It has six budgets: time, way until it stands, energy, mass, push and price. Today all six hold. Then the hospital has one small wish: the courier shall recognise people from **4 m**, not from 2 m.",
    delivered={"SPEED": 1.2, "BATTERY": "medium", "MOTOR": "small", "COMPUTER": "small board", "EYES": "simple", "SEE_FROM": 2.0, "CALIBRATION": "robot_07.json",
               "TROUBLE": ""},
    parameters=[
        Number("SPEED", "Speed", 0.4, 1.6, step=0.01, unit="m/s"),
        Choice("BATTERY", "Battery", parts(BATTERIES, lambda p: f"{p[0]} kg, {p[1]:,} euros, {p[2]:,} Wh")),
        Choice("MOTOR", "Motors", parts(MOTORS, lambda p: f"{p[0]} kg, {p[1]:,} euros, push {p[2]} N")),
        Choice("COMPUTER", "Computer", parts(COMPUTERS, lambda p: f"{p[0]} kg, {p[1]:,} euros"),
               help="8 W, 25 W and 180 W. The robot computer is 6 times, the desktop PC 25 times as fast as the small board."),
        Choice("EYES", "Eyes (a network)", parts(NETWORKS, lambda p: f"see {p[0]} m far, {p[1]:,} ms"),
               help="The time for one picture on the small board. A faster computer divides it by 6 or 25."),
        Number("SEE_FROM", "The wish: see people from", 1.0, 5.0, step=0.1, unit="m", help="Only the calculation uses this number."),
        Choice("CALIBRATION", "Calibration file", ["robot_07.json", "robot_08.json"], help="The robot is number 07."),
        Choice("TROUBLE", "Trouble", {"": "none", "riddle": "riddle"}),
    ],
    experiments=[
        Experiment("Excellent eyes", "The robot of today sees from 2.2 m. New eyes see from 4.5 m, but one picture takes 1.92 s on the small board. What happens when the nurse comes?",
                   [("The robot of today", {}), ("Excellent eyes, small board", BEST)], answers=["It stops after 1 m, as today", "It stops later, but in time", "It touches the nurse"],
                   look="the budget \"way until it stands\", then the speed when the nurse comes (after about 10 s).",
                   after="In the worst case the robot waits for two pictures. How far does it drive in this time?"),
        Experiment("A fast computer", "The same eyes on the desktop PC, 25 times as fast. But the robot has to carry and feed the PC. How many budgets break?",
                   [("Excellent eyes, desktop PC", {**BEST, "COMPUTER": "desktop PC"})], answers=["None", "One", "Two", "Three or more"],
                   after="The robot stops on the ramp. Compare the push that it needs with the push of the motors."),
        Experiment("More of everything", "The same, with the extra battery. Once with strong motors, once with small ones. Which robot reaches the laboratory?",
                   [("Extra battery, strong motors", {**BEST, "COMPUTER": "desktop PC", "BATTERY": "extra", "MOTOR": "strong"}),
                    ("Extra battery, small motors", {**BEST, "COMPUTER": "desktop PC", "BATTERY": "extra", "MOTOR": "small"})],
                   answers=["Both", "Only the one with strong motors", "None"],
                   after="Does the robot that arrives keep all budgets? Which ones break, and which part is the cause?"),
        Experiment("The middle", "Excellent eyes on the robot computer, 6 times as fast as the small board. Is the middle enough?",
                   [("Excellent eyes, robot computer", {**BEST, "COMPUTER": "robot computer"})], answers=["Yes, all six budgets hold", "No, one budget breaks", "No, several break"],
                   look="the way until it stands, in the table and in the bars."),
        Experiment("Compressed eyes", "A compressed network sees from 4.2 m and needs a third of the work. Which budgets hold now?",
                   [("Compressed eyes, robot computer", FIVE)], answers=["All six", "Five", "Four or fewer"]),
        Experiment("The file of robot 08", "The robot of experiment 5, but somebody has copied the calibration file of another robot. Which budget notices the mistake?",
                   [("robot_08.json", {**FIVE, "CALIBRATION": "robot_08.json"})], answers=["The time", "The way until it stands", "None"],
                   look="the parking error in the table.", after="The file says 97 mm for the radius of the wheels. They have 100 mm. How far does the robot drive too far on 30 m?"),
        Experiment("The riddle", "The robot of experiment 5, but the camera falls silent again and again. When does it happen, or where?",
                   [("The riddle", {**FIVE, "TROUBLE": "riddle"})], answers=["At fixed times", "At fixed places", "By chance"],
                   look="the speed, and the list under \"What the program prints\".", after="What is at these places? Run it again with another speed: what changes, the times or the places?"),
        Experiment("Another design", "The wish is 4 m. Which other design sees far enough and keeps all six budgets?", [],
                   task="Set SEE_FROM = 4.0 below, then choose the parts and the speed. The bars show the calculation as soon as the robot starts."),
        Experiment("Repair the energy budget", "The calculation forgets the ramp and the starts. How near does it come to the drive if you add them?", [],
                   task="Open **budget.py**. The function **budget(speed, battery, motor, computer, eyes)** gets the design and returns a dictionary with the results. "
                        "Change the line with **power**. For one trip the motors also need mass × 9.81 × 0.35 m joules for the ramp and mass × speed² for two starts. "
                        "Divide by GEAR (the losses) and by the seconds of a trip, and multiply by DUTY. "
                        "Compare the calculated and the measured energy under \"What the program prints\"."),
    ],
    live=[Value("place", "Place", "m", 1), Value("speed", "Speed", "m/s", 2), Value("push", "Push of the motors", "N", 0)],
    plots=[
        Map(BARS, x=(-78, 122), y=(-104, 22), tracks=[], unit="%"),
        Plot("Speed", [Line("speed", "speed", "act")], unit="m/s", marks=[("SPEED", "SPEED")]),
    ],
    results=[Value("end", "End"), Value("broken", "Broken on paper"), Value("time", "Time", "s", 1), Value("way", "Way until it stands", "m", 2),
             Value("energy", "Energy for 8 h", "Wh", 0), Value("parking", "Parking error", "cm", 0)],
    restart="reload",
)
