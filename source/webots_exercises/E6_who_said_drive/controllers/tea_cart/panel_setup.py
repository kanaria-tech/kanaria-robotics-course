"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Number, Panel, Plot, Switch, Track, Value, circle, line, text
from track import PATH, ROOM, THINGS

CHECKS = {"NAMES": True, "SEAL": "key", "COUNTER": True}               # the three checks of a message
LOWEST = {"LIMIT": 0.5, "WATCHDOG": 0.3, "GUARD": True}                # the three rules of the lowest layer
ALL_SIX = {**CHECKS, **LOWEST}
x0, x1, y0, y1 = ROOM

panel = Panel(
    lecture="E6",
    title="Who said drive?",
    text="A cart brings tea through a care home. A nurse steers it along the **green line** with a tablet, about 10 commands per second. "
         "The same radio channel also carries commands that are not meant for this cart, that are old, or that are damaged. "
         "All of them come from **small accidents**, and all of them are made inside this program. "
         "Which commands may the cart accept? You decide. There are **six protections**: three checks (name, seal, number) and "
         "the three rules of the lowest layer (highest speed, stop without a command, own sensors).",
    delivered={"NAMES": False, "SEAL": "nothing", "COUNTER": False, "LIMIT": None, "WATCHDOG": None, "GUARD": False, "ONE_KEY": False, "NEW_BATTERY": False,
               "START_NUMBER": "one", "DAY": 1},
    parameters=[
        Switch("NAMES", "Check the name", help="Only names on the list ALLOWED in the program."),
        Choice("SEAL", "Seal of a message", {"nothing": "none", "checksum": "checksum", "key": "with a secret key"},
               help="A short text that closes the message. Everybody can calculate a checksum. The other seal needs a secret key. The keys here are only for the simulation."),
        Switch("COUNTER", "Check the number", help="Every message has a number that goes up. The cart accepts only numbers that are higher than the last accepted one."),
        Number("LIMIT", "Highest speed", 0.1, 1.5, step=0.05, unit="m/s", off="no limit", help="In the motor board, after all checks. A faster command is made slower."),
        Number("WATCHDOG", "Stop without an accepted command after", 0.15, 3.0, step=0.05, unit="s", off="never",
               help="Every accepted command starts the time again, also a wrong one."),
        Switch("GUARD", "Own sensors may brake", help="The cart's distance sensors make the speed forward lower in front of things. The cart can still turn, so a touch is still possible. "
                                                      "They see 0.6 m, so they never allow more than 0.92 m/s."),
        Switch("ONE_KEY", "One key for all tablets"),
        Switch("NEW_BATTERY", "New battery in our tablet after 20 s", help="Our tablet is off for 2 s and forgets its last number. The cart remembers it."),
        Choice("START_NUMBER", "First number after the new battery", {"one": "one", "clock": "from the clock"}, help="Only for our tablet, and only after the new battery."),
        Number("DAY", "Day", 1, 200, step=1, help="Another day, other small accidents."),
    ],
    experiments=[
        Experiment("As delivered", "No protection: the cart follows every command that it hears. Will the tea arrive?", [("no protection", {})],
                   answers=["Yes, without a touch", "Yes, but the cart touches something", "No"],
                   look="the red parts of the way on the board in Webots: there the last accepted command was a wrong one (another sender, old or damaged).",
                   after="The cart did what it was told, all the time. Which of the rows on the board belong to our tablet?"),
        Experiment("A list of names", "Now the cart accepts only commands with the name tablet-1. Which wrong commands still get through?",
                   [("list of names", {"NAMES": True})],
                   answers=["None", "Only the ones of the next ward", "The copy of our tablet, old and damaged commands", "All as before"],
                   after="Who wrote the name into the message?"),
        Experiment("Two kinds of seals", "A seal closes the message. Which of the two seals finds the commands of the copy of our tablet?",
                   [("checksum", {"SEAL": "checksum"}), ("secret key", {"SEAL": "key"})],
                   answers=["Both", "Only the checksum", "Only the one with the key", "None"],
                   after="One group of wrong commands passes both seals. Why is its seal correct?"),
        Experiment("Numbers", "The cart accepts only numbers that are higher than the last one. Without a seal, it hears number 50,001 from the next ward. Our nurse is at 10,035. What happens to her next command?",
                   [("numbers alone", {"COUNTER": True}), ("numbers and secret key", {"COUNTER": True, "SEAL": "key"})],
                   answers=["It is accepted", "It is refused"],
                   after="Compare the good commands that were refused in the two runs. Which number did the cart remember?"),
        Experiment("All commands are genuine", "All three checks are on, and no wrong command gets through. Can the cart still touch something?",
                   [("only the checks", CHECKS), ("all six protections", ALL_SIX)],
                   answers=["No", "Yes"],
                   look="second 34 and later: whose command is it?",
                   after="A correct seal tells you that somebody with our key has written the command. What does it not tell you?"),
        Experiment("What if all checks fail?", "No check at all, only the lowest layer: a highest speed, a stop without commands, and the cart's own sensors. What happens on day 1?",
                   [("only the lowest layer", LOWEST)], answers=["A touch", "No touch, and the tea arrives in time", "No touch, and the tea is cold"],
                   after="Try days 9 and 22, too. What do the checks protect, and what does the lowest layer protect?"),
        Experiment("A new battery", "All six protections are on. After 20 seconds our tablet gets a new battery and forgets its last number. The cart remembers it. In which run does the tea arrive?",
                   [("counts from one", {**ALL_SIX, "NEW_BATTERY": True}),
                    ("counts from the clock", {**ALL_SIX, "NEW_BATTERY": True, "START_NUMBER": "clock"})],
                   answers=["In both", "Only if it counts from one", "Only if it counts from the clock", "In none"],
                   after="In one run a protection locked out the right person. What would the ward do next, late in the evening?"),
        Experiment("One key for the whole house", "All six protections are on, but all tablets have the same key. Which commands of the copy of our tablet are accepted now?",
                   [("one key for all", {**ALL_SIX, "ONE_KEY": True})], answers=["None, as before", "Nearly all of them"],
                   after="Why are the good commands of our nurse refused after that? And if a tablet is lost: how many tablets need a new key?"),
        Experiment("What can you leave out?", "How many of the six protections do you need on days 1 to 5, for no wrong command, no touch, and tea in time?", [],
                   answers=["One", "Two", "Three", "Four or more"],
                   task="Use these values: name on, seal with a secret key, number on, highest speed 0.5 m/s, stop after 0.3 s, own sensors on. Everything else as delivered. "
                        "Start with single protections, then pairs, then sets of three. If one day fails, the set is out. "
                        "Then explain what you would still keep, and why."),
    ],
    live=[Value("wrong", "Wrong commands accepted", "", 0), Value("refused", "Commands refused", "", 0), Value("speed", "Speed", "m/s", 2),
          Value("quiet", "Since the last accepted command", "s", 2)],
    plots=[
        Map("The care home from above", x=(x0, x1), y=(y0, y1), tracks=[Track("x", "y", "Cart", "act")],
            drawing=[line(PATH[::12] + [PATH[-1]], "ok", 3), circle(PATH[-1][0], PATH[-1][1], 0.14, "ok")]
            + [circle(x, y, r, "power" if kind == "person" else "grey") for x, y, r, kind in THINGS]
            + [text(-0.55, 3.3, "tea, please"), text(-0.45, 0, "start")]),
        Plot("What was asked, and what the cart does", [Line("asked", "last accepted command", "think"), Line("speed", "speed of the cart", "act")],
             unit="m/s", y=(0, 1.6), marks=[("LIMIT", "limit")]),
    ],
    results=[Value("end", "End"), Value("time", "Time", "s", 1), Value("wrong", "Wrong commands accepted", "", 0),
             Value("good", "Good commands refused", "", 0), Value("touches", "Touches", "", 0), Value("away", "Farthest from the line", "cm", 0),
             Value("fastest", "Fastest (smoothed)", "m/s", 2), Value("called", "Called a person after", "s", 1),
             Value("cost", "Time for one check", "µs", 1)],
    restart="reload",
)
