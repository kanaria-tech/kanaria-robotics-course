"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Map, Number, Panel, Switch, Track, Value

MAP = "The route from above: what do the sensors report?"
OR, AND, ALL = "laser or ultrasonic", "laser and ultrasonic", "laser or ultrasonic or camera"

panel = Panel(
    lecture="A3, part 1",
    title="What does each sensor miss?",
    text="A cart drives past seven objects and looks at each of them with a **laser**, an **ultrasonic sensor** and a **camera**. A **rule** decides from the three "
         "whether something stands in front of the wall. The poster is a flat brown picture of a box on the wall: here the right answer is no.",
    delivered={"RULE": "laser", "NEAR": 1.2, "SPEED": 0.5, "BOARD_ANGLE": 40, "DARK": False},
    parameters=[
        Choice("RULE", "Which rule decides?", ["laser", "ultrasonic", "camera", OR, AND, ALL, "my own rule"],
               help="The rules stand in the function obstacle in survey.py. “My own rule” says no until you write one."),
        Number("NEAR", "Closer than this is an obstacle", 0.5, 1.6, step=0.05, unit="m", help="The wall is 1.42 m away from the sensors."),
        Number("SPEED", "Speed of the cart", 0.2, 3.0, step=0.1, unit="m/s", help="The sensors measure every 16 ms."),
        Number("BOARD_ANGLE", "How far is the blue board turned away?", 0, 80, step=1, unit="°"),
        Switch("DARK", "Switch the lamp off"),
    ],
    experiments=[
        Experiment("One sensor alone", "Which sensor gets the most objects right?",
                   [("laser", {"RULE": "laser"}), ("ultrasonic", {"RULE": "ultrasonic"}), ("camera", {"RULE": "camera"})],
                   answers=["The laser", "The ultrasonic sensor", "The camera"],
                   look="the map. A line that stays at the wall has missed the object. The bars behind the wall show where the camera reports something and where the rule says “stop”. The cart drives on.",
                   after="Each sensor misses different objects. Which two would you combine?"),
        Experiment("Combine them", "“or”: one alarm is enough. “and”: both must agree. Which rule gets all seven right?",
                   [("laser or ultrasonic", {"RULE": OR}), ("laser and ultrasonic", {"RULE": AND}), ("all three with or", {"RULE": ALL})],
                   answers=["Laser or ultrasonic", "Laser and ultrasonic", "All three with or", "None of them"],
                   after="Why can a third sensor make the result worse?"),
        Experiment("Turn the board", "The ultrasonic sensor alone lost the board at 40°. Does it see the board at 30° and at 35°?",
                   [("30°", {"RULE": "ultrasonic", "BOARD_ANGLE": 30}), ("35°", {"RULE": "ultrasonic", "BOARD_ANGLE": 35})],
                   answers=["At both", "Only at 30°", "At neither of them"],
                   after="Where does the sound go after it has hit a smooth board that is turned?"),
        Experiment("Faster", "The laser alone, at 2 m/s and at 3 m/s instead of 0.5 m/s. Does it still see the thin pole?",
                   [("2 m/s", {"RULE": "laser", "SPEED": 2.0}), ("3 m/s", {"RULE": "laser", "SPEED": 3.0})],
                   answers=["At both speeds", "At 2 m/s, but not at 3 m/s", "At 3 m/s, but not at 2 m/s", "At neither of them"],
                   after="How far does the cart move in 16 ms? The pole is 12 mm thick. What would happen if the pole stood 5 mm further on?"),
        Experiment("In the dark", "The lamp is off. For which sensors does it matter?",
                   [("camera", {"RULE": "camera", "DARK": True}), ("laser", {"RULE": "laser", "DARK": True}), ("ultrasonic", {"RULE": "ultrasonic", "DARK": True})],
                   answers=["For all", "Only for the camera", "For the camera and the laser"],
                   after="In the dark the camera is right for one object. Did it see this object?"),
        Experiment("Your own rule", "Stop only if at least two of the three sensors report something in the same moment. Which objects are missed now?", [],
                   task="Write your rule into the function **obstacle** in **survey.py**, in the line “my own rule”. **laser** and **ultrasonic** are distances in metres, **camera** is "
                        "True or False. The result must be True if the answer is “stop”. Save the file, press **Back to the values in the program**, choose **my own rule**, and press **Run with these values**."
                        " One possible answer is at the end of the README."),
    ],
    live=[Value("laser", "Laser", "m", 2), Value("ultrasonic", "Ultrasonic", "m", 2), Value("camera", "The camera sees")],
    plots=[Map(MAP, x=(0, 6), y=(-0.3, 1.95), unit="m",
               tracks=[Track("stop_x", "stop_y", "The rule says: stop", "ink"), Track("camera_x", "camera_y", "The camera sees something", "think"),
                       Track("x", "ultra_y", "Ultrasonic", "sense"), Track("x", "laser_y", "Laser", "act")])],
    results=[Value("right", "Objects right"), Value("wrong", "Wrong at")],
    restart="reload",
)
