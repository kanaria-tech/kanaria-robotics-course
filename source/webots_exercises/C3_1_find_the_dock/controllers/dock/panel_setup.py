"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Switch, Track, Value, box, circle, line, text

GOOD = {"F": 277.1, "USE_ANGLE": True}          # the program of experiment 3

panel = Panel(
    lecture="C3, part 1",
    title="Find the charging station",
    text="A small robot looks for **marker 7** on the green charging station with its camera. It has to stop **30 cm** in front of the marker, "
         "in the middle, and look straight at it. The camera gives pixels, the robot needs metres. Two numbers stand between them: the focal "
         "length **F** and the size of the marker, **TAG**.",
    delivered={"F": 200.0, "TAG": 0.16, "USE_ANGLE": False, "DOCK": 7, "STOP_AT": 0.30, "LIGHT": 1.0},
    parameters=[
        Number("F", "Focal length", 100.0, 500.0, step=0.1, unit="pixels", live=True,
               help="The picture is 320 pixels wide and shows an angle of 60°. Which F belongs to it?"),
        Number("TAG", "Edge of the marker", 0.08, 0.40, step=0.01, unit="m", live=True,
               help="The black square measures 0.16 m, the white paper around it 0.24 m."),
        Switch("USE_ANGLE", "Come in along the middle line", live=True,
               help="Nearer than 1.5 m the robot compares the two edges of the marker and steers to its middle line."),
        Choice("DOCK", "Look for", {7: "Marker 7, the charging station", 3: "Marker 3, the shelf"}),
        Number("STOP_AT", "Stop in front of the marker", 0.10, 1.00, step=0.01, unit="m", live=True,
               help="The station needs 0.30 m, and the report compares with it. Nearer: can the camera still see the whole marker?"),
        Number("LIGHT", "Light in the room", 0.0, 1.0, step=0.05, help="1 is day, 0 is night."),
    ],
    experiments=[
        Experiment("As delivered", "The program uses F = 200 pixels. This is only a guess. Where does the robot stop?", {},
                   answers=["Too early, too far away", "At 30 cm", "Too late, too near"],
                   look="the two curves below the map: the distance that the robot calculates, and the real one.",
                   after="Calculate the right F: half of the picture is 160 pixels wide and belongs to half of the angle, 30°."),
        Experiment("The right focal length", "Distance, place beside the middle, direction: which of the three will be good enough for docking?", {"F": 277.1},
                   answers=["Only the distance", "The distance and the direction", "All three"],
                   after="From where does the robot come? Which number could tell it this?"),
        Experiment("Use the two edges", "The robot comes from the right side and looks at the marker. Which edge looks longer?", GOOD,
                   answers=["The left edge", "The right edge", "Both are equally long"],
                   look="the way on the map, from 1.5 m in front of the marker on.",
                   after="Read `where_is()` and `aim()` in dock.py. Where does the robot steer to?"),
        Experiment("The wrong size", "Somebody has measured the white paper and not the black square. Where does the robot want to stop now?",
                   {**GOOD, "TAG": 0.24}, answers=["At 20 cm", "At 30 cm", "At 45 cm"],
                   look="the marker in the picture of the camera, when the robot is near.",
                   after="Did it come as near as it wanted? What does it need to see for its calculation?"),
        Experiment("The wrong marker", "How well will the robot park in front of the shelf?", {**GOOD, "DOCK": 3},
                   answers=["As well as before", "Worse", "It does not find the shelf"],
                   after="Could the robot notice this mistake by itself?"),
        Experiment("Less light", "The marker is black and white. Does the robot find it in a dim room?", {**GOOD, "LIGHT": 0.4},
                   answers=["Yes, as before", "Yes, but later", "No"],
                   look="the picture of the camera at the top of the Webots window. Can **you** see the marker?",
                   after="The program uses one limit between black and white for the whole picture. What else is in this picture, and how bright is it?"),
    ],
    live=[Value("height", "Marker in the picture", "pixels high", 0), Value("calculated", "Calculated distance", "m", 2),
          Value("angle", "Calculated angle", "°", 0)],
    plots=[
        Map("The room from above", x=(-0.2, 4.4), y=(-1.35, 0.85),
            tracks=[Track("x", "y", "Robot", "act"), Track("mx", "my", "Where the robot calculates the marker", "think")],
            drawing=[box(3.05, -0.25, 0.1, 2.2), box(2.93, 0.35, 0.14, 0.34, "ok"), box(2.9, -0.95, 0.2, 0.5, "power"),
                     line([(1.35, 0.35), (2.85, 0.35)], "ok", 1), circle(2.45, 0.35, 0.03, "ok"),
                     text(2.55, 0.62, "marker 7"), text(2.45, -0.75, "marker 3")]),
        Plot("Distance ahead to the marker", [Line("calculated", "calculated by the robot", "think"), Line("real", "real", "ok")], unit="m",
             marks=[("STOP_AT", "STOP_AT")]),
    ],
    results=[Value("end", "End"), Value("distance", "Distance", "cm", 0), Value("beside", "Beside the middle", "cm", 0),
             Value("turned", "Turned", "°", 0), Value("time", "Time", "s", 0)],
)
