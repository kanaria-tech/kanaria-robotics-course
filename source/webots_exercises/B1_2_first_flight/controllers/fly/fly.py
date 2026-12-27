"""Four loops, one inside the other, keep a drone in the air and bring it to its goal."""
from math import cos, sin

from controller import Supervisor
from panel_setup import panel
from tools import Board, Drone, clip, report

KP_POSITION = 1.2       # 1/s:   1 m too far away  ->  fly at 1.2 m/s
KP_SPEED = 2.5          # 1/s:   1 m/s too slow    ->  accelerate with 2.5 m/s^2
KI_SPEED = 0.0          # 1/s^2: adds up a lasting error (wind, load). It can add at most 2.0 m x this number
KP_ANGLE = 8.0          # 1/s:   1 rad wrong       ->  turn at 8 rad/s
KP_RATE = 25.0          # 1/s:   1 rad/s wrong     ->  turn faster by 25 rad/s^2

INNER_RATE = 250        # how often per second the two inner loops run: every step (250), every second one (125), ...
WIND = 0.0              # m/s, from the left side of the hall (the top of the map)
LOAD = 0.0              # kg, a parcel on the drone. The four loops do not know about it
MOTOR_OFF = None        # seconds: when the front left motor stops. None: never
PATH = "corners"        # way of the goal: "corners" of a square, or "circle" with 1 m radius and 1 m/s
panel.use(globals())    # the control panel in the browser may replace the numbers above


def goal_at(t):
    """Where the drone should be after t seconds: x, y and z in metres. The nose points along x, the left side along y, z is up."""
    if PATH == "circle":
        return (cos(t - 4), sin(t - 4), 1) if t > 4 else (1, 0, 1)      # four seconds to get to the start of the circle
    corners = [(0, 0, 1), (1, 1, 1), (-1, 1, 1), (-1, -1, 1), (0, 0, 1)]
    return corners[min(int(t / 4), 4)]                      # the next one every four seconds


robot = Supervisor()
drone, board = Drone(robot, WIND, LOAD, MOTOR_OFF), Board(robot)
memory, angles, lift, log = [0.0, 0.0, 0.0], (0.0, 0.0), 9.81, []

while drone.step():
    goal = goal_at(drone.time)
    if drone.every(50):                                     # OUTER LOOPS, 50 times per second
        push = [0.0, 0.0, 0.0]
        for i in range(3):                                  # x, y, z
            speed = clip(KP_POSITION * (goal[i] - drone.position[i]), 1.5)
            error = speed - drone.speed[i]
            memory[i] = clip(memory[i] + error / 50, 2.0) if KI_SPEED else 0.0     # metres, at most 2.0, or it grows for ever
            push[i] = KP_SPEED * error + KI_SPEED * memory[i]
        angles = clip(-push[1] / 9.81, 0.5), clip(push[0] / 9.81, 0.5)      # lean to the side, lean forwards (the nose stays along x)
        lift = 9.81 + push[2]
    if drone.every(INNER_RATE):                             # INNER LOOPS
        rates = [KP_ANGLE * (angles[0] - drone.angle[0]), KP_ANGLE * (angles[1] - drone.angle[1]), -2 * drone.angle[2]]
        turn = [KP_RATE * (rates[i] - drone.rate[i]) for i in range(3)]
        drone.motors(lift, turn)                            # the mixer: four wishes become four motor speeds
    log.append((drone.time, goal, drone.position, angles, drone.angle))
    board.plot(log)
    panel.show(**drone.now(goal, angles))
    if drone.trouble() or drone.time >= 20:
        break

panel.result(**report(log, drone.trouble()))
drone.end()
