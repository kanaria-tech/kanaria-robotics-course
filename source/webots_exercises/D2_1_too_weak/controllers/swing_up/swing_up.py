"""D2 part 1 - An arm that is too weak learns to stand up.
It practises in its own small simulation first, then it moves the arm of Webots."""
from controller import Supervisor
from panel_setup import panel
from practice import Table, practise
from screen import Report, Screen

ROUNDS = 1000              # rounds of practice, 6 seconds each
CURIOSITY = 0.1            # share of moves that are tried at random
PATIENCE = 0.95            # how much the points of the next moment count (gamma)
REWARD = "height"          # "height", "top" or "speed"
FIRST_GUESS = 0.0          # value of a move that was never tried
BELIEVED_MASS = 1.2        # kg, the arm in the practice simulation. In Webots it is always 1.2 kg
SEED = 5                   # another number: other random moves and other starts in the practice
panel.use(globals())       # the control panel in the browser may replace the numbers above

robot = Supervisor()
STEP = int(robot.getBasicTimeStep())                 # 2 ms
motor = robot.getDevice("motor")
motor.setTorque(0)
sensor = robot.getDevice("angle")
sensor.enable(STEP)
screen = Screen(robot, panel)
screen.wait()                                        # one step: then the sensor has its first value

# 1. Practise in the small simulation of practice.py. Webots waits.
table = Table(FIRST_GUESS)
curve = practise(table, ROUNDS, CURIOSITY, PATIENCE, REWARD, BELIEVED_MASS, SEED, screen.practice)
screen.learned(table, curve, ROUNDS)

# 2. Use the table in Webots for 20 seconds. It does not learn any more.
report = Report(table, panel)
old = sensor.getValue()
for k in range(20000 // STEP):
    angle = sensor.getValue()                        # -1.57 hangs down, 1.57 stands up
    speed = (angle - old) / STEP * 1000
    old = angle
    if k * STEP % 50 == 0:                           # a decision every 50 ms
        cell = table.cell(angle, speed)              # where am I?
        motor.setTorque(table.best(cell))            # what was best here? -2, 0 or 2 Nm
        screen.dot(cell)
        report.look(k * STEP / 1000, angle, speed)
    if robot.step(STEP) == -1:
        raise SystemExit                             # Webots stops this run: no result
panel.result(**report.result(ROUNDS, curve, sensor.getValue()))
