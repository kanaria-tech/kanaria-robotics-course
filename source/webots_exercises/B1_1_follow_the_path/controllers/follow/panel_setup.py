"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Map, Number, Panel, Plot, Track, Value, box, line
from track import PATH

panel = Panel(
    lecture="B1, part 1",
    title="Follow the path",
    text="A robot with two driven wheels follows the green line between three shelves. It always steers towards a point "
         "some way ahead on the line, the **lookahead**. It knows where it is, but the answer is 0.15 seconds old. "
         "More than 30 cm away from the line it counts as lost. The clock stops when it crosses the end of the line.",
    delivered={"SPEED": 0.4, "LOOKAHEAD": 0.30, "LOOKAHEAD_TIME": 0.0, "SIDE_LIMIT": None, "DELAY": 0.15},
    parameters=[
        Number("SPEED", "Speed", 0.1, 1.5, step=0.05, unit="m/s", live=True),
        Number("LOOKAHEAD", "Lookahead", 0.05, 1.0, step=0.01, unit="m", live=True,
               help="How far ahead on the line is the point that the robot steers to?"),
        Number("LOOKAHEAD_TIME", "Lookahead for each m/s", 0.0, 1.0, step=0.05, unit="s", live=True,
               help="Adds speed × this time to the lookahead."),
        Number("SIDE_LIMIT", "Planned push to the side in bends", 0.1, 3.0, step=0.1, unit="m/s²", off="never brake before a bend", live=True,
               help="Small number: the robot brakes before bends. It is calculated for the line. The real push can be larger, because the robot swings."),
        Number("DELAY", "Age of the position", 0.0, 0.4, step=0.01, unit="s",
               help="The map service answers so many seconds late."),
    ],
    experiments=[
        Experiment("As delivered", "On which side of the line will the robot be in the bends?",
                   {}, answers=["Inside of the bend", "Outside of the bend", "Exactly on the line"],
                   look="the bends on the map, and the distance from the line below it. Above 0 means left of the line."),
        Experiment("Look very closely", "Looking very closely must be more precise. Or not?",
                   {"LOOKAHEAD": 0.10}, answers=["More precise", "The same", "Less precise", "It gets lost"],
                   after="The robot sees where it was 0.15 s ago. How far has it driven in this time?"),
        Experiment("Look far ahead", "What happens at the corners?",
                   {"LOOKAHEAD": 0.60}, answers=["It swings to the outside", "It cuts the corners", "Nothing special"],
                   after="Would it still pass between the shelves in a real hall?"),
        Experiment("Drive fast", "The same path, only faster. What happens?",
                   {"SPEED": 1.0}, answers=["It arrives sooner", "It arrives, but far from the line", "It gets lost"]),
        Experiment("Fast, with a lookahead that grows with the speed", "Why should the lookahead depend on the speed?",
                   {"SPEED": 1.0, "LOOKAHEAD": 0.15, "LOOKAHEAD_TIME": 0.3},
                   after="Compare the curve with experiment 4. What did the longer lookahead change?"),
        Experiment("Fast, but brake before bends", "Does braking save experiment 4? And how much time does it cost in experiment 5?",
                   [("4 with brakes", {"SPEED": 1.0, "SIDE_LIMIT": 0.5}),
                    ("5 with brakes", {"SPEED": 1.0, "LOOKAHEAD": 0.15, "LOOKAHEAD_TIME": 0.3, "SIDE_LIMIT": 0.5})],
                   answers=["It does not help", "It helps and costs less than 5 s", "It helps and costs more than 5 s"],
                   after="Compare runs that differ in one thing. **4 with brakes** belongs to experiment 4: is it saved? "
                         "**5 with brakes** belongs to experiment 5: how much later does it arrive?"),
        Experiment("Who is to blame?", "Experiment 2 again, but the position is not late any more. What do you expect?",
                   {"LOOKAHEAD": 0.10, "DELAY": 0.0}, answers=["It gets lost again", "It arrives"],
                   after="So what was the problem in experiment 2, the short lookahead or the old position?"),
        Experiment("The race", "Who finishes fastest without ever being more than 10 cm away from the line?", [],
                   task="Find your own values below. Every run becomes a line of the table."),
    ],
    live=[Value("distance", "Distance from the line", "cm", 1), Value("speed", "Ordered speed", "m/s", 2),
          Value("lookahead", "Lookahead", "m", 2)],
    plots=[
        Map("Seen from above", x=(-0.6, 3.6), y=(-0.35, 2.75), tracks=[Track("x", "y", "Robot", "act")],
            drawing=[box(1.5, 0.6, 1.9, 0.45), box(2.5, 1.9, 1.4, 0.5), box(0.6, 1.35, 1.1, 0.4), line(PATH[::5], "ok", 3)]),
        Plot("Distance from the line (above 0 is left of it)", ["distance"], unit="cm"),
    ],
    results=[Value("end", "End"), Value("time", "Time", "s", 1), Value("average", "Average distance", "cm", 1),
             Value("largest", "Largest distance", "cm", 1), Value("crossed", "Crossings of the line", "", 0)],
)
