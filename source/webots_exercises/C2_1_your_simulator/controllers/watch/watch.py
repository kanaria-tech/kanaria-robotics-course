"""The referee of the six building steps. It knows the exact place of the robot, measures and reports.
The program of the robot is first_drive.py. It knows only what its sensor says. You do not need to change this file."""
from math import hypot

from controller import Supervisor
from panel_setup import panel

panel.use(globals())

SECONDS = 6
BODY = 0.035                       # metres from the middle of the body to its lower side
EYE = 0.18                         # metres from the middle of the body to the sensor in front

world = Supervisor()
STEP = int(world.getBasicTimeStep())
robot, wall = world.getFromDef("CART"), world.getFromDef("WALL")
front = wall.getPosition()[0] - 0.05 if wall else None       # the side of the wall that the robot sees
start = robot.getPosition()
time, x, y, z = 0.0, *start
second = metre = None              # where was it after 1 s? When had it driven 1 m?

while time < SECONDS - 1e-9:
    if world.step(STEP) == -1:
        raise SystemExit           # Webots was closed or loads another world
    time += STEP / 1000
    before = x, y
    x, y, z = robot.getPosition()
    speed = hypot(x - before[0], y - before[1]) / (STEP / 1000)
    if second is None and time >= 1:
        second = 1000 * hypot(x - start[0], y - start[1])
    if metre is None and x - start[0] >= 1:
        metre = time
    panel.show(way=x - start[0], height=100 * (z - BODY), speed=speed)

if z < -0.5:
    end = "fell down, there was no floor to hold it"
elif speed > 0.01:
    end = "still drives"
elif x - start[0] > 0.01:
    end = "drove and stopped"
elif start[2] - z > 0.01:
    end = "fell onto the floor"
else:
    end = "stayed where it was"
gap = front - (x + EYE) if front and end == "drove and stopped" else None
print(f"After {SECONDS} s: the robot {end}. Lower side of the body {100 * (z - BODY):.1f} cm above the floor, moved after 1 s: {second:.1f} mm.")
if metre:
    print(f"One metre took {metre:.2f} s.")
if gap is not None:
    print(f"From the sensor to the wall: {gap:.2f} m.")
panel.result(end=end, height=100 * (z - BODY), second=second, metre=metre, gap=gap)
