"""Step 5: the first program. Drive forwards. Stop the wheels when the eye sees 30 cm or less."""
from controller import Robot

robot = Robot()
STEP = int(robot.getBasicTimeStep())
eye = robot.getDevice("eye")
eye.enable(STEP)
motors = [robot.getDevice("left motor"), robot.getDevice("right motor")]
for motor in motors:
    motor.setPosition(float("inf"))
    motor.setVelocity(0.0)

while robot.step(STEP) != -1:
    speed = 6.0 if eye.getValue() > 0.30 else 0.0      # rad/s
    for motor in motors:
        motor.setVelocity(speed)
