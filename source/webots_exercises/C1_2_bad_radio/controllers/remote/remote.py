"""The robot is in the corridor, its brain is on a laptop. Between them: a bad radio.

  robot --/scan--> (radio) --> laptop: steer() --/cmd_vel--> (radio) --> robot
"""
from panel_setup import panel
from tools import World

LOSS = 0.0                       # how probable it is that a packet gets lost. 0.3 means: 30%
SCAN = ("best_effort", 5)        # quality of service: ("best_effort", 5) or ("reliable", 100) or ("reliable", 1).
COMMAND = ("best_effort", 5)     # the number (depth) says how many messages may wait for a reliable sender
START = ("best_effort", 1)       # the message "start!" is sent only once
CAMERA = 0                       # kB per picture, 10 pictures per second. The radio carries 250 kB/s
WATCHDOG = 0.5                   # seconds: the robot stops if no command arrives for so long. None: no watchdog
SPEED = 0.8                      # m/s
LUCK = 1                         # another number: other packets are lost
panel.use(globals())             # the control panel in the browser may replace the numbers above


def steer(ranges):
    """This runs on the laptop. Keep the same distance to the left and to the right wall."""
    left, right = min(ranges[125:140]), min(ranges[220:235])      # 40 to 55 degrees to each side, in metres
    turn = 4.0 * (min(left, 1.5) - min(right, 1.5))
    return {"v": SPEED, "w": max(-2.5, min(2.5, turn))}           # m/s forwards, rad/s to the left


world = World(LOSS, SCAN, COMMAND, START, CAMERA, WATCHDOG, LUCK)
panel.result(**world.run(steer))
world.wait()
