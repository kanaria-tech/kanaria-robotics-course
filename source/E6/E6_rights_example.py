"""The program on slide E6.G3 with its tests.   python3 E6/E6_rights_example.py"""
RIGHTS = {"nurse": {"send", "ask to stop"},
          "technician": {"ask to stop", "set speed", "install"},
          "planner": {"drive"}}
TWO_PEOPLE = {"set speed", "install"}


def may(request, yes, now):
    """request: ("install", "robot 12", "version 7").  yes: {name: (role, end of the right, request to which this person has said yes)}.
    Whoever stands in yes has proven before who he or she is. The stop button of the robot is not in this program: it has its own wire."""
    act = request[0]
    able = [name for name, (role, end, said_yes_to) in yes.items()
            if said_yes_to == request and now < end
            and act in RIGHTS.get(role, set())]
    return len(able) >= (2 if act in TWO_PEOPLE else 1)


if __name__ == "__main__":
    room, speed, stop = ("send", "robot 12", "room 7"), ("set speed", "robot 12", 0.4), ("ask to stop", "robot 12", "")
    seven, six = ("install", "robot 12", "version 7"), ("install", "robot 12", "version 6")
    tests = [("a nurse: send robot 12 to room 7", room, {"Ada": ("nurse", 99, room)}, 10, True),
             ("one technician: install version 7", seven, {"Can": ("technician", 17, seven)}, 10, False),
             ("two technicians: install version 7", seven, {"Can": ("technician", 17, seven), "Eda": ("technician", 17, seven)}, 10, True),
             ("two technicians, one of them for version 6", seven, {"Can": ("technician", 17, seven), "Eda": ("technician", 17, six)}, 10, False),
             ("a nurse: change the working speed", speed, {"Ada": ("nurse", 99, speed)}, 10, False),
             ("the two technicians, after 17:00", seven, {"Can": ("technician", 17, seven), "Eda": ("technician", 17, seven)}, 18, False),
             ("the phone of a visitor: stop, by radio", stop, {"Max": ("visitor", 99, stop)}, 10, False)]
    for text, request, yes, now, want in tests:
        got = may(request, yes, now)
        print(f"{text:45s} {got}")
        assert got == want
