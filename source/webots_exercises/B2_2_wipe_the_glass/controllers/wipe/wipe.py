"""Wipe a pane of glass. It is not exactly where the drawing says.

A motor moves the tool up and down. You decide how strongly it pushes.
"""
from panel_setup import panel
from tools import Wiper

MODE = "position"       # "position" (a spring to a planned height) or "force"
STIFFNESS = 20000       # N/m: how hard the arm insists on its planned height
PUSH = 2                # mm: how far below the drawn surface the arm wants to be
FORCE = 15              # N: used in the mode "force"
DAMPING = 200           # Ns/m: brakes every movement up or down
SPEED = 0.10            # m/s along the glass
END = 0.78              # m: where the way ends. The glass ends at 0.80
panel.use(globals())    # the control panel in the browser may replace the numbers above


def press(planned, height, speed):
    """The force that you order for the tool, in newtons, upwards positive. tools.py allows at most 250 N.
    The weight of the tool is not in it: tools.py adds the force that carries it.

    planned : planned height of the tool: 0 on the glass of the drawing, on the way down to it up to 0.025 (m)
    height  : measured height of the tool (m)
    speed   : its speed, upwards positive (m/s). No force is measured here
    """
    if MODE == "force":
        return -FORCE - DAMPING * speed
    target = planned - PUSH / 1000
    return STIFFNESS * (target - height) - DAMPING * speed


wiper = Wiper(panel, SPEED, END)
while wiper.working():
    wiper.apply(press(wiper.planned, wiper.height, wiper.vertical_speed))
panel.result(**wiper.report())
wiper.wait()
