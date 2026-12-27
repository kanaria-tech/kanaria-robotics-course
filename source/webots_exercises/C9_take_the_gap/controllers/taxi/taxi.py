"""A taxi without a driver waits at the end of the station road. The main road has priority. Go now, or wait?"""
from panel_setup import panel
from stage import Stage

GAP = 4.0               # seconds: the next car from the left must need at least this time until it is here
RULE = "time"           # "time": the gap in seconds. "distance": in metres (4 s count as 4 * 13.9 = 55.6 m). "own": your rule, see go()
VIEW = 120              # metres: how far our car sees to the left
UNSEEN = False          # True: act as if a car comes exactly where our view ends
FOLLOWING = 1.5         # seconds: the time to the car ahead that our taxi wishes to keep
REACTION = 0.5          # seconds from our decision until the wheels obey
OTHERS = "normal"       # the other drivers react late: "alert" (0.8 s), "normal" (1.5 s) or "distracted" (2.5 s)
SURPRISE = "nothing"    # "nothing", "hard braking" (the car ahead) or "fast driver" (1 driver in 100 wishes to drive 85 to 100 km/h)
FIRST = 1               # number of the first ride. Every ride has its own traffic, and ride 7 is always the same
SHOW = 3                # number of rides that you see in Webots
COUNT = 500             # number of rides that are then calculated without pictures
panel.use(globals())    # the control panel in the browser may replace the values above

LIMIT = 13.9            # m/s, 50 km/h


def smallest_gap(cars):
    """In how many seconds is the first car here? cars: the ones that we see, (distance in metres, speed in m/s)"""
    if UNSEEN:
        cars = cars + [(VIEW, LIMIT)]
    gaps = [99]                                            # we see no car: a very large gap
    for distance, speed in cars:
        if RULE == "distance":
            gaps.append(distance / LIMIT)
        else:
            gaps.append(distance / max(speed, 0.1))
    return min(gaps)


def go(cars, waited):
    """May we go? cars: as above, the nearest one first. waited: seconds since the ride began"""
    if RULE == "own":                                      # experiment 7: change the four lines below
        for distance, speed in cars:
            if distance / max(speed, 0.1) < 1.5 + speed / 3:
                return False
        return True
    return smallest_gap(cars) >= GAP


stage = Stage(panel, go, smallest_gap, others=OTHERS, reaction=REACTION, view=VIEW, following=FOLLOWING, surprise=SURPRISE)
for number in range(FIRST, FIRST + SHOW):
    stage.show(number)
panel.result(**stage.count(FIRST, COUNT))
stage.wait()
