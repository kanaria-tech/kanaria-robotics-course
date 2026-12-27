"""Room service. A robot brings something to three hotel rooms, and a behaviour tree decides.

The tree works on a perfect day. Your job: make it survive the other days.
"""
from our_trees import our_tree
from panel_setup import panel
from tools import Hotel
from trees import Check, Do, Fallback, ReactiveSequence, Sequence, Timeout

FAULT = "none"        # "none", "cart", "asleep", "battery", "laser" or "all"
IDEAS = []            # []: your tree, below. Or our tree with any of these ideas: "plan B", "note", "battery", "done", "laser"
PATIENCE = 10         # seconds, for Timeout(PATIENCE, ...)
panel.use(globals())  # the control panel in the browser may replace the values above

hotel = Hotel(FAULT, panel)


def order(room):
    return Sequence(
        Do(hotel.drive_to, room, "short"),
        Do(hotel.knock_and_wait, room),
        Do(hotel.hand_over, room))


tree = Sequence(
    order(201),
    order(202),
    order(203),
    Do(hotel.drive_to, "reception", "short"))

if IDEAS:
    tree = our_tree(hotel, IDEAS, PATIENCE)

answer = "running"
while answer == "running" and hotel.step(tree):
    answer = tree.tick()
panel.result(**hotel.report(answer))
hotel.wait()
