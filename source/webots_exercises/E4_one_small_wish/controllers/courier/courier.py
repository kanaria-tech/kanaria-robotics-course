"""Lecture E4: one small wish.

The courier brings blood samples from the ward to the laboratory: 30 metres, a ramp, and a nurse who
steps out of a door. Choose its parts here. Before it starts, budget.py calculates six budgets.
Then the robot drives, and time, way, push and energy are measured.
"""
from panel_setup import panel
from tools import Courier

SPEED = 1.2                    # metres per second

BATTERY = "medium"             # "small", "medium", "large" or "extra"
MOTOR = "small"                # "small" or "strong"
COMPUTER = "small board"       # "small board", "robot computer" or "desktop PC"
EYES = "simple"                # "simple", "good", "excellent" or "compressed"

SEE_FROM = 2.0                 # the wish: it must recognise a person from this distance (metres)

CALIBRATION = "robot_07.json"  # this robot is number 07
TROUBLE = ""                   # "" or "riddle"
panel.use(globals())           # the control panel in the browser may replace the values above

courier = Courier(panel, SPEED, BATTERY, MOTOR, COMPUTER, EYES, SEE_FROM, CALIBRATION, TROUBLE)
while courier.step():
    courier.drive()
panel.result(**courier.report())
courier.wait()
