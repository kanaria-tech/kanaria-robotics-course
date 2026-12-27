"""The five tests of C2.4 with the cart of step_6.wbt. A Supervisor, so that it knows the exact places."""
from controller import Supervisor

RADIUS, WALL, EYE = 0.055, 1.55, 0.18          # m: wheel, front of the wall, sensor in front of the middle of the cart
robot = Supervisor()
STEP = int(robot.getBasicTimeStep())
eye = robot.getDevice("eye")
eye.enable(STEP)
motors = [robot.getDevice("left motor"), robot.getDevice("right motor")]
encoder = robot.getDevice("left encoder")
encoder.enable(STEP)
for motor in motors:
    motor.setPosition(float("inf"))
    motor.setVelocity(0)
me = robot.getSelf()

start = me.getPosition()
while robot.step(STEP) != -1 and robot.getTime() < 1.0:
    pass
rest = me.getPosition()
print(f"1 stand still: moved {1000 * ((rest[0] - start[0]) ** 2 + (rest[1] - start[1]) ** 2) ** 0.5:.2f} mm, sunk in {1000 * (start[2] - rest[2]):.2f} mm")

t0, e0, metre, stop = robot.getTime(), encoder.getValue(), False, None
while True:                                    # the clock t0 starts with the first command, and the step comes after the command
    speed = 6.0 if eye.getValue() > 0.30 else 0.0
    for motor in motors:
        motor.setVelocity(speed)
    if robot.step(STEP) == -1:
        break
    x, y = me.getPosition()[:2]
    way = x - rest[0]
    if not metre and way >= 1.0:               # the first step after 1 m; the wheel is compared with the way at this moment
        metre = True
        print(f"2 drive 1 m: {robot.getTime() - t0:.3f} s")
        print(f"3 the wheel has rolled {(encoder.getValue() - e0) * RADIUS / way:.4f} m for 1 m of the cart")
        print(f"4 to the side: {1000 * (y - rest[1]):.3f} mm")
    if speed == 0.0 and stop is None and robot.getTime() > 1.5:
        stop = robot.getTime()
    if stop and robot.getTime() > stop + 1:
        print(f"5 stands {WALL - x - EYE:.4f} m in front of the wall, measured from the sensor")
        break
print("END")
while robot.step(STEP) != -1:
    pass
