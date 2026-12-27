"""Bring the load to the top of the ramp. Choose the gear.

The robot has two electric motors, one for each rear wheel. All numbers below are for ONE motor.
"""
from controller import Supervisor
from panel_setup import panel
from tools import Robot

GEAR = 10              # the motor turns this many times for one turn of the wheel
SPEED = 1.0            # m/s, wanted
LOAD = 20.0            # kg, the robot itself weighs 20 kg
BATTERY = 24.0         # volts

RESISTANCE = 1.2       # ohm, the wire in the motor
K = 0.05               # Nm per ampere, and also volts per rad/s
EFFICIENCY = 0.8       # of the gear: 80% of the torque arrives
GAIN = 0.3             # volts more for each rad/s that the motor turns too slowly
panel.use(globals())   # the control panel in the browser may replace the first four numbers


def motor(voltage, wheel_speed):
    """The physics of motor and gear. voltage in volts, wheel_speed in rad/s. Returns the torque at the wheel (Nm) and the current (A)."""
    motor_speed = GEAR * wheel_speed
    current = (voltage - K * motor_speed) / RESISTANCE
    torque_at_wheel = K * current * GEAR * EFFICIENCY
    if torque_at_wheel * wheel_speed < 0:            # the wheel turns the motor, for example when the robot slips back:
        torque_at_wheel /= EFFICIENCY ** 2           # now the friction in the gear helps to brake
    return torque_at_wheel, current


robot = Robot(Supervisor(), panel, GEAR, EFFICIENCY, LOAD)
wanted = SPEED / robot.WHEEL_RADIUS                  # rad/s of the wheel

while robot.step():
    error = wanted - robot.wheel_speed
    voltage = K * GEAR * wanted + GAIN * GEAR * error
    voltage = max(-BATTERY, min(BATTERY, voltage))   # the battery cannot give more
    if robot.too_hot:                                # above 125 °C the driver switches off
        torque, current = 0.0, 0.0
    else:
        torque, current = motor(voltage, robot.wheel_speed)
    robot.drive(torque, current, RESISTANCE)
    panel.show(**robot.now())

panel.result(**robot.report())
robot.wait()
