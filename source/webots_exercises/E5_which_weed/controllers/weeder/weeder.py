"""Lecture E5: a weeding robot drives over a bed of lettuce. You decide what it does.
Change the constants (one after the other!), then reload the world (Ctrl+Shift+T)."""
from tools import Bed

SPEED = 0.5       # metres per second
CUT = 0.5         # spray if the network is more sure than this (0 to 1)
LEAD = 0.0        # open the valve so many seconds earlier
NOZZLE = 10       # width of one nozzle in centimetres: 30, 10 or 5
ROWS = False      # may the robot use its planting plan (rows, every 30 cm)?

MISS = 10         # cents: a weed that stays costs this much harvest
KILL = 60         # cents: a lettuce that was hit cannot be sold


def decide(plant):
    """True: spray this plant.   plant.p is how sure the network is that it is a weed."""
    return plant.p > CUT


bed = Bed(SPEED, NOZZLE, ROWS, MISS, KILL, CUT)

while bed.step():                                   # 50 times per second
    if bed.new_picture():                           # every 0.4 seconds
        for spot in bed.find_plants():              # green areas in the picture
            bed.remember(spot, bed.network(spot))   # the same plant is seen several times
    for plant in bed.under_the_nozzles(LEAD):       # plants that have arrived at the bar
        if decide(plant):
            bed.spray(plant)

bed.report()
