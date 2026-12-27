"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Track, Value, circle, text

GOALS = [(0, 0), (1, 1), (-1, 1), (-1, -1)]

panel = Panel(
    lecture="B1, part 2",
    title="First flight",
    text="A drone of 0.5 kg takes off, visits three corners of a square of 2 × 2 m and comes back to the middle. It gets a new goal every "
         "four seconds. **Four loops**, one inside the other, steer it: position, speed, angle and turning rate. If it leans by more than 75°, it counts as turned over.",
    delivered={"KP_POSITION": 1.2, "KP_SPEED": 2.5, "KI_SPEED": 0.0, "KP_ANGLE": 8.0, "KP_RATE": 25.0, "INNER_RATE": 250, "WIND": 0.0, "LOAD": 0.0,
               "MOTOR_OFF": None, "PATH": "corners"},
    parameters=[
        Number("KP_POSITION", "Position loop", 0.0, 8.0, step=0.1, unit="1/s", live=True, help="1.2 means: 1 m away from the goal, fly at 1.2 m/s. At most 1.5 m/s in each direction."),
        Number("KP_SPEED", "Speed loop", 0.0, 10.0, step=0.1, unit="1/s", live=True, help="2.5 means: 1 m/s too slow, accelerate with 2.5 m/s²."),
        Number("KI_SPEED", "I part of the speed loop", 0.0, 5.0, step=0.1, unit="1/s²", live=True, help="Adds up an error that stays. What it adds can be at most 2 m times this number. If this is too little, an error stays."),
        Number("KP_ANGLE", "Angle loop", 0.0, 30.0, step=0.5, unit="1/s", live=True, help="8 means: 0.1 rad (6°) wrong, turn at 0.8 rad/s."),
        Number("KP_RATE", "Rate loop", 0.0, 100.0, step=1.0, unit="1/s", live=True, help="25 means: 1 rad/s too slow, turn faster by 25 rad/s²."),
        Choice("INNER_RATE", "Corrections per second in the angle and the rate loop", [250, 125, 50, 25, 21, 18, 16, 14, 12, 10, 5], live=True,
               help="The two outer loops always run 50 times per second."),
        Number("WIND", "Wind from the left", 0.0, 12.0, step=0.5, unit="m/s", help="From the top of the map."),
        Number("LOAD", "Parcel on the drone", 0.0, 0.5, step=0.01, unit="kg", help="The four loops do not know about it."),
        Number("MOTOR_OFF", "The front left motor stops after", 0.0, 19.0, step=0.5, unit="s", off="never", help="The flight lasts 20 s."),
        Choice("PATH", "Way of the goal", {"corners": "corners of a square", "circle": "circle, 1 m/s"}, help="The circle has a radius of 1 m. It begins after four seconds."),
    ],
    experiments=[
        Experiment("As delivered", "How far must the drone lean to fly to the next corner?", {}, answers=["About 5°", "About 20°", "About 45°"],
                   look="the lean to the side. Below 0 the drone leans to its left. To brake it leans the other way."),
        Experiment("A stronger position loop", "The gain rises from 1.2 to 4. Is the drone at its goals earlier?",
                   {"KP_POSITION": 4.0}, answers=["Yes, and it stops there", "No, it flies past them first", "No, it turns over"],
                   after="How quickly can the speed loop follow a new order? Compare its gain, 2.5, with 4."),
        Experiment("Slow corrections", "The two inner loops correct the angle ten times per second. Is this enough?", {"INNER_RATE": 10},
                   answers=["Yes, nothing changes", "It trembles, but it flies", "It turns over"],
                   after="Look at the time of the crash. Why did nothing happen in the first four seconds?"),
        Experiment("A weaker angle loop", "The two outer loops are unchanged. Does a weaker inner loop matter?", {"KP_ANGLE": 2.0},
                   answers=["No", "It is only slower", "It flies past the goal"], after="Compare it with experiment 2. Which rule do both break?"),
        Experiment("Wind", "5 m/s from the left. Where does the drone hang at the end? Calculate it: the wind pushes with 0.12 N for each m/s. "
                   "For each metre of error the loops push back with 0.5 kg × 1.2 × 2.5 1/s² = 1.5 N.",
                   [("Wind", {"WIND": 5.0}), ("Wind, with an I part", {"WIND": 5.0, "KI_SPEED": 2.0})],
                   answers=["At the goal", "About 10 cm beside it", "About 40 cm beside it", "It is blown away"],
                   look="the position of the drone beside the green goals.",
                   after="Why does a P controller need an error here, and why does the I part not need one? It can add at most 2 m × 2.0 1/s² = 4 m/s² here."),
        Experiment("A parcel of 100 g", "The four loops do not know about the parcel. How far does the drone sink? 100 g weigh 0.98 N. Calculate it as in experiment 5.",
                   [("Parcel", {"LOAD": 0.1}), ("Parcel, with an I part", {"LOAD": 0.1, "KI_SPEED": 2.0})],
                   answers=["Not at all", "About 20 cm", "About 65 cm", "To the ground"], look="the height. The goals are 1 m high.",
                   after="With which parcel would the drone stay on the ground, without the I part? Calculate it, then try it."),
        Experiment("One motor stops", "After ten seconds the front left motor stops. What happens?", {"MOTOR_OFF": 10.0},
                   answers=["It lands softly", "It sinks, but stays level", "It turns over in less than a second"],
                   after="Which corner had no push any more? Which way did the drone fall?"),
        Experiment("The slowest inner loop", "With 25 corrections per second the drone flies, with 10 it turns over. Which of these does it survive for 20 seconds?",
                   [(f"{n} per second", {"INNER_RATE": n}) for n in (21, 18, 16, 14, 12)],
                   answers=["All", "Down to 18", "Down to 14", "None"], look="the lean to the side. How large do the swings get?",
                   after="Topic B1.G15 calculates a limit of 13.6 for a simpler drone. Twenty seconds without a crash are no proof. Would you fly with 14?"),
        Experiment("Fly a circle", "The goal does not wait any more. It moves on a circle of 1 m radius with 1 m/s. How far from it is the drone on average?", {"PATH": "circle"},
                   answers=["About 5 cm", "About 30 cm", "About 85 cm"], look="the circle of the drone and the circle of the goal. Which one is smaller?",
                   after="How large must the error be, so that the position loop orders 1 m/s? Topic B1.G16 shows how to do better."),
    ],
    live=[Value("distance", "Distance from the goal", "cm", 0), Value("height", "Height", "m", 2), Value("tilt", "Tilt", "°", 0)],
    plots=[
        Map("Seen from above (the nose points to the right)", x=(-1.8, 1.8), y=(-2.0, 1.6), tracks=[Track("x", "y", "Drone", "act"), Track("goal_x", "goal_y", "Goal", "ok")],
            drawing=[circle(x, y, 0.07, "ok") for x, y in GOALS]
            + [text(1.4, 0.97, "goal 1"), text(-1.4, 0.97, "goal 2"), text(-1.4, -1.03, "goal 3"), text(0.5, -0.12, "start and end")]),
        Plot("Lean to the side (above 0: to the right)", [Line("wanted", "wanted", "grey"), Line("real", "real", "act")], unit="°"),
    ],
    results=[Value("end", "End"), Value("time", "Time", "s", 1), Value("past", "Flew past a goal", "cm", 0),
             Value("beside", "Largest distance after 4 s", "cm", 1), Value("there", "Stayed within 10 cm after"), Value("tilt", "Largest tilt", "°", 0)],
    restart="reload",
)
