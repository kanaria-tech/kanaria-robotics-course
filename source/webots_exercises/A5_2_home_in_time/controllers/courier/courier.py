"""A courier robot drives down the street, turns round, and must come home before its battery is empty.

How far does it dare to go? The data sheet of the robot is in the README.
"""
from panel_setup import panel
from tools import HILL, Street, plan

RULE = "turn_back"   # "turn_back": your function below. "plan": the way home, calculated piece by piece (tools.py)
RESERVE = 3.0        # Wh, for the rule "plan"

SPEED = 1.0          # m/s
LOAD = 0             # kg of parcels
COLD = False         # True: a winter day, minus 10 degrees
BATTERY = 36.0       # Wh, full and new
panel.use(globals())  # the control panel in the browser may replace the values above


def turn_back(charge, distance):
    """Is it time to go home? True or False.

    charge   : Wh, what the battery gauge shows
    distance : m from home. The first 400 m (HILL) of the street go downhill
    """
    return charge < BATTERY / 2        # half of the energy for each way


street = Street(panel, SPEED, LOAD, COLD, BATTERY)
going_home = False
while not street.finished:
    if RULE == "plan":
        time_to_go = plan(street.gauge, street.distance, SPEED, RESERVE)
    else:
        time_to_go = turn_back(street.gauge, street.distance)
    if time_to_go or street.at_the_end:
        going_home = True
    street.drive(going_home)
panel.result(**street.report())
street.wait()
