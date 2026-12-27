"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Several, Track, Value
from tools import MAP, floor_plan

GUARD = ["plan B", "note", "battery"]           # our tree grows from experiment to experiment
DONE = GUARD + ["done"]
FULL = DONE + ["laser"]

panel = Panel(
    lecture="C6, part 1",
    title="Room service with obstacles",
    text="A robot brings orders to the rooms **201, 202 and 203** and drives back to the reception. A **behaviour tree** decides what it does, and a board in "
         "Webots shows it live. The tree in hotel.py works on a perfect day. Now switch on the faults and repair the tree. "
         "**Our tree** can show you each idea before or after you have written your own.",
    delivered={"FAULT": "none", "IDEAS": [], "PATIENCE": 10},
    parameters=[
        Choice("FAULT", "What goes wrong", {"none": "Nothing, a perfect day", "cart": "A cart in the left corridor", "asleep": "Guest 202 is asleep",
                                            "battery": "The battery starts with 42%", "laser": "The cart, and the laser is silent", "all": "Everything on one evening"}),
        Several("IDEAS", "Our tree, with these ideas", {"plan B": "Plan B: the long way", "note": "Patience ends: leave a note", "battery": "Guard: battery good?",
                                                       "done": "First ask: already done?", "laser": "Guard: laser good?"},
                help="Leave all boxes empty to run your tree in hotel.py."),
        Number("PATIENCE", "Patience at a door", 1, 60, step=1, unit="s", help="Only for trees with a Timeout. A guest who is awake opens after 2 seconds."),
    ],
    experiments=[
        Experiment("A cart in the corridor", "The first tree meets the cleaning cart. What does the robot do, and how many orders arrive?",
                   [("your tree", {"FAULT": "cart", "IDEAS": []}), ("ours, with plan B", {"FAULT": "cart", "IDEAS": ["plan B"]})],
                   answers=["It crashes into the cart", "It gives up, 0 orders", "It takes the other way, 3 orders"],
                   task="The corridor is a ring. In **hotel.py**, write a function **go(place)** that returns a **Fallback** of two drives, \"short\" and \"long\". Use it "
                        "for every drive, also for the way home. Save the file, then run your tree.",
                   after="How does the tree find out that the short way is closed? Who says \"failure\", and who listens?"),
        Experiment("A guest is asleep", "The guest in room 202 does not open. How does the evening end with a tree without patience?",
                   [("your tree", {"FAULT": "asleep", "IDEAS": []}), ("ours, with a note", {"FAULT": "asleep", "IDEAS": ["plan B", "note"]})],
                   answers=["The robot goes on to 203", "It gives up", "It waits all night"],
                   task="Put **Timeout(PATIENCE, ...)** around knock_and_wait. If nobody opens, the robot leaves a note: **leave_note(room)**.",
                   after="What happens with a patience of 1 second? Try it on a perfect day, too."),
        Experiment("The battery is low", "The robot starts with 42%. Each metre costs 3%. To room 203 and back it has 16 metres to drive. Can it bring all three orders and still fail?",
                   [("your tree", {"FAULT": "battery", "IDEAS": []}), ("ours, with a guard", {"FAULT": "battery", "IDEAS": GUARD})],
                   answers=["No, 3 orders are a success", "Yes, it does not come home", "It does not even reach 203"],
                   task="Build a guard: is the battery good? Otherwise go to the reception and **charge()**. The guard must be asked at **every** tick.",
                   look="the two curves. The guard sends the robot home when they meet.",
                   after="Why does a guard in a normal Sequence not help? And look at the column \"Knocked\"."),
        Experiment("Woken twice", "After charging, the robot begins its work again. Which question repairs this, and where does it stand?",
                   [("ours, only with the guard", {"FAULT": "battery", "IDEAS": GUARD}), ("ours, with \"already done?\"", {"FAULT": "battery", "IDEAS": DONE}),
                    ("your tree", {"FAULT": "battery", "IDEAS": []})],
                   answers=["Battery good?, before each room", "Already done?, before each room", "Already done?, once at the start"],
                   task="Begin **order(room)** with a question: **Fallback(Check(hotel.done, room), ...)**",
                   after="\"Have I done this step?\" or \"is it true?\": which of the two questions still works after an interruption?"),
        Experiment("The silent laser", "The laser stops sending, and a silent laser looks like a free corridor. Does plan B help?",
                   [("ours, only plan B", {"FAULT": "laser", "IDEAS": ["plan B"]}), ("ours, only the laser guard", {"FAULT": "laser", "IDEAS": ["laser"]}),
                    ("ours, with both", {"FAULT": "laser", "IDEAS": ["plan B", "laser"]}), ("your tree", {"FAULT": "laser", "IDEAS": []})],
                   answers=["Yes, it takes the long way", "No, it crashes as before", "No, it stops at once"],
                   task="Add a second guard on the left: is the laser good? Otherwise **slow_down()**.",
                   after="Why does plan B alone never begin? Why is the guard alone not enough, either?"),
        Experiment("Everything on one evening", "Cart, sleeping guest, low battery and silent laser. And does the large tree still work on a perfect day?",
                   [("all faults, our tree", {"FAULT": "all", "IDEAS": FULL}), ("perfect day, our tree", {"FAULT": "none", "IDEAS": FULL}),
                    ("all faults, your tree", {"FAULT": "all", "IDEAS": []}), ("perfect day, your tree", {"FAULT": "none", "IDEAS": []})],
                   answers=["3 orders, and slower on a perfect day", "2 orders and a note, slower on a perfect day", "2 orders and a note, just as fast on a perfect day"],
                   look="the board in Webots: which nodes are asked at every tick?",
                   after="How many seconds do the guards cost on a perfect day?"),
    ],
    live=[Value("doing", "The robot is busy with"), Value("battery", "Battery", "%", 0), Value("orders", "Orders", "", 0)],
    plots=[
        Map(MAP, x=(-0.7, 6.7), y=(-0.9, 3.9), tracks=[Track("x", "y", "Way of the robot")], drawing=floor_plan(False)),
        Plot("Battery, and how much of it the way home needs", [Line("battery", "battery", "power"), Line("home", "needed: way home and 10%", "sense")], unit="%", y=(0, 100)),
    ],
    results=[Value("end", "End"), Value("orders", "Orders", "", 0), Value("notes", "Notes", "", 0), Value("time", "Time", "s", 0), Value("battery", "Battery", "%", 0),
             Value("knocked", "Knocked")],
)
