"""Our tree for the six experiments, built from up to five ideas. Try it yourself first!"""
from trees import Check, Do, Fallback, ReactiveSequence, Sequence, Timeout


def our_tree(hotel, ideas, patience):
    def go(place):
        """Experiment 1, "plan B": the corridor is a ring. If the short way fails, take the long one."""
        short, long = Do(hotel.drive_to, place, "short"), Do(hotel.drive_to, place, "long")
        return Fallback(short, long) if "plan B" in ideas else short

    def bring(room):
        """Experiment 2, "note": patience has an end. If nobody opens, leave a note."""
        knock, give = Do(hotel.knock_and_wait, room), Do(hotel.hand_over, room)
        if "note" in ideas:
            return Fallback(Sequence(Timeout(patience, knock), give), Do(hotel.leave_note, room))
        return Sequence(knock, give)

    def order(room):
        """Experiment 4, "done": first ask if there is still something to do."""
        visit = Sequence(go(room), bring(room))
        return Fallback(Check(hotel.done, room), visit) if "done" in ideas else visit

    tree = Sequence(order(201), order(202), order(203), go("reception"))

    guards = []                                 # they stand on the left and are asked at every tick
    if "laser" in ideas:                        # experiment 5: if the laser is silent, drive slowly
        guards.append(Fallback(Check(hotel.laser_ok), Do(hotel.slow_down)))
    if "battery" in ideas:                      # experiment 3: if the battery is low, drive home and charge
        guards.append(Fallback(Check(hotel.battery_ok), Sequence(go("reception"), Do(hotel.charge))))
    return ReactiveSequence(*guards, tree) if guards else tree
