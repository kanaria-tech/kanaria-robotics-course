"""Braking distance of a flat cylinder in Webots, pushed with 2 m/s in four directions, friction 0.3 (C2.1 and C2.G3)."""
from controller import Supervisor
import math

robot = Supervisor()
STEP = int(robot.getBasicTimeStep())
box = robot.getFromDef("BOX")
for angle in (0, 22.5, 45, 90):
    box.getField("translation").setSFVec3f([0, 0, 0.0499])
    box.getField("rotation").setSFRotation([0, 0, 1, 0])
    box.resetPhysics()
    for _ in range(100):                       # let it come to rest
        robot.step(STEP)
    p = box.getPosition()
    box.setVelocity([2 * math.cos(math.radians(angle)), 2 * math.sin(math.radians(angle)), 0, 0, 0, 0])
    way, q = 0.0, p
    for _ in range(1500):
        robot.step(STEP)
        before, q = q, box.getPosition()
        way += math.hypot(q[0] - before[0], q[1] - before[1])
    x, y = q[0] - p[0], q[1] - p[1]
    print(f"pushed at {angle} degrees: {way:.4f} m along its way, {math.hypot(x, y):.4f} m from the start, seen at {math.degrees(math.atan2(y, x)):.1f} degrees")
print("END")
while robot.step(STEP) != -1:
    pass
