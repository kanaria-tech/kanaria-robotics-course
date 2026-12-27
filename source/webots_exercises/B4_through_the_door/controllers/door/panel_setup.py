"""What the control panel in the browser shows. You do not need to change this file."""
from math import cos, pi, sin

from panel import Choice, Experiment, Map, Number, Panel, Plot, Track, Value, box, line, text

CIRCLE = [k * pi / 36 for k in range(-14, 19)]
HANDLE = [(0.80 * sin(a) - 0.06 * cos(a), 0.45 - 0.80 * cos(a) - 0.06 * sin(a)) for a in CIRCLE]     # the way of the bar, 6 cm in front of the door

panel = Panel(
    lecture="B4",
    title="Through the door",
    text="A robot of 40 kg opens a door and drives through it. It has **wheels**, an **upper body** that can lean, and an "
         "**arm** of 90 cm. A closer pushes the door shut again. The robot knows where the handle is. In the first second it takes the handle. "
         "The times in the table begin at this moment.",
    delivered={"MOVE": "both", "DOOR": "push", "CLOSER": 30, "LEAN": 0.0, "FIRST": "door", "FRICTION": 0.8, "COMFORT": 0.60, "FOLLOW": 4.0, "SPEED": 0.25,
               "TRY": 0},
    parameters=[
        Choice("MOVE", "Who opens the door?", {"both": "Wheels and arm together", "arm": "Only the arm", "wheels": "Only the wheels"},
               help="When a push door is open, the wheels always drive on with 0.4 m/s."),
        Choice("DOOR", "The door", {"push": "Push: opens away from the robot", "pull": "Pull: opens towards the robot"}),
        Number("CLOSER", "Force of the closer at the handle", 10, 120, step=5, unit="N",
               help="10 N is about the weight of one litre of water. The hand must push more, because it also sets the door in motion."),
        Number("LEAN", "The upper body leans by", 0.0, 0.15, step=0.05, unit="m",
               help="Forwards when it pushes, backwards when it pulls. Also with “only the arm”."),
        Choice("FIRST", "What comes first?", {"door": "The door", "balance": "The balance"},
               help="Balance first: the program never orders a larger push than the function allowed_push() permits."),
        Number("FRICTION", "Grip of the floor", 0.1, 1.0, step=0.05, help="Dry: 0.8. Wet and soapy: 0.15."),
        Number("COMFORT", "Hand in front of the shoulder", 0.40, 0.80, step=0.05, unit="m", live=True,
               help="The wheels keep this distance. Only used when wheels and arm move together."),
        Number("FOLLOW", "Strength of this rule", 0.5, 8.0, step=0.5, unit="1/s", live=True, help="Only used when wheels and arm move together."),
        Number("SPEED", "Wanted speed of the hand", 0.10, 0.80, step=0.05, unit="m/s", live=True,
               help="With “only the wheels”: wanted speed of the wheels. The wheels never drive faster than 0.5 m/s."),
        Number("TRY", "Number of the try", 0, 100, step=1, help="0: start, door and floor as planned. Any other number: a little different."),
    ],
    experiments=[
        Experiment("One moves alone", "The other one stays stiff. How far does the door open?",
                   [("only the arm", {"MOVE": "arm"}), ("only the wheels", {"MOVE": "wheels"})],
                   answers=["Both less than 30°", "Only the arm more than 30°", "Only the wheels more than 30°", "Both more than 30°"],
                   look="the hand on the map: the green curve is the way of the handle.",
                   after="The hand must go round. What can the arm alone not do, and what can the wheels alone not do?"),
        Experiment("Both together", "The hand follows the circle. What do the wheels do?", {},
                   answers=["They follow the same circle", "They drive straight ahead, not always equally fast", "They drive to and fro"],
                   after="The wheels obey one short rule: keep the hand 60 cm in front of the shoulder. Find it in the program."),
        Experiment("The same program at a pull door", "The rule for the wheels stays the same. What will happen?", {"DOOR": "pull"},
                   answers=["It drives backwards all the same", "It stands still", "It drives into the door"],
                   after="Which line of the program makes the wheels turn backwards?"),
        Experiment("A heavy door", "The closer pushes harder now: 60 N, then 90 N. Is the robot heavy enough?",
                   [("closer with 60 N", {"CLOSER": 60}), ("closer with 90 N", {"CLOSER": 90})],
                   answers=["Both doors open", "90 N: the wheels slide", "90 N: the robot falls over", "Both are too heavy"],
                   look="the orange mark on the floor. It is calculated: here the floor pushes against the robot.",
                   after="The push acts 1 m above the floor, the weight 21 cm in front of the back wheels. Which one turns the robot more?"),
        Experiment("Lean into it", "Again 90 N. The upper body leans forward by 15 cm. Is this enough?", {"CLOSER": 90, "LEAN": 0.15},
                   answers=["Yes", "No, it falls more slowly", "No, now it falls forwards"],
                   after="Half of the robot moved by 15 cm. How far did its centre of mass move? Then try number 9 (Number of the try) with these values."),
        Experiment("A wet floor", "60 N, but somebody has just washed the floor. What happens now?", {"CLOSER": 60, "FRICTION": 0.15},
                   answers=["The door opens as before", "The robot falls over", "The wheels slide, the robot stays upright"],
                   look="the direction of the robot, and the two last columns of the table.",
                   after="Compare two limits: the push that tips the robot, and the push that makes its wheels slide."),
        Experiment("What comes first?", "90 N again. The robot may not push harder than its balance allows. Does the door open?",
                   [("balance first", {"CLOSER": 90, "FIRST": "balance"}), ("balance first, and lean", {"CLOSER": 90, "FIRST": "balance", "LEAN": 0.15})],
                   answers=["Never", "Only if it leans", "Yes, both times"],
                   task="Do both runs before you look into the program.",
                   after="Compare the largest pushes of the two runs. Does this fit to what you know about leaning? Then open **door.py** and look at "
                         "the function **allowed_push**. Which push should it allow for each of the two robots? Calculate it on paper. Repair the "
                         "function, save, and do **both** runs again."),
    ],
    live=[Value("angle", "Door open now", "°", 0), Value("push", "Push of the hand (order)", "N", 0), Value("reserve", "Reserve, from the push", "cm", 1)],
    plots=[
        Map("Seen from above", x=(-1.6, 1.8), y=(-0.95, 0.95),
            tracks=[Track("x", "y", "Robot", "think"), Track("hand_x", "hand_y", "Hand", "act"), Track("edge_x", "edge_y", "Edge of the door", "grey")],
            drawing=[box(0, 0.72, 0.10, 0.50), box(0, -0.72, 0.10, 0.50), line(HANDLE, "ok", 3), line([(0, 0.45), (0, -0.45)], "grey", 2),
                     text(-1.00, 0.80, "in front of the door"), text(0.95, 0.80, "behind it")]),
        Plot("Reserve, calculated from the push of the hand (slow motion)", ["reserve"], unit="cm", marks=[(0, "limit for a slow push")]),
    ],
    results=[Value("end", "End"), Value("angle", "Largest opening", "°", 0), Value("time", "Time after the grip", "s", 1), Value("push", "Largest push", "N", 0),
             Value("reserve", "Smallest reserve", "cm", 1), Value("tilt", "Largest tilt", "°", 1), Value("slide", "Wheels slid", "cm", 0),
             Value("turn", "Robot turned", "°", 0)],
    restart="reload",
)
