"""Help at the elbow: a person lifts twelve boxes with each arm. One arm wears a sleeve with a motor, the other one does not."""
from controller import Supervisor
from panel_setup import panel
from tools import Hall

LISTEN = "muscle"          # what the sleeve listens to: "muscle", "movement", "spring" (to nothing, it always pulls) or "own" (your rule)
HELP = 0.5                 # share of the motor: 0 switched off, 0.5 as much as the muscle, 0.9 nearly everything
LATE = 0.0                 # seconds: the help comes so much later
FITTED = False             # True: the sleeve knows without any error how strong the muscle signal of each person is
AS_NEEDED = False          # True: HELP is only the start. After each lift 15 % less of it, and more if the hand was far below the shelf
STRENGTH = 45.0            # Nm: the most that the elbow of the average person can do. A 2 kg box needs about 9
BATTERY = 12               # the battery lasts for so many of the twelve lifts. 0: the motor never pulls
PEOPLE = 1                 # 1: the average person. Up to 12: people who are all different
GROUP = 1                  # which people, and which pauses. The same number gives the same run again
panel.use(globals())       # the control panel in the browser may replace the numbers above


def help_now(arm, share):
    """The torque of the motor in Nm, pulling up. Runs 250 times per second.
    arm.muscle: estimated torque of the muscle in Nm. arm.angle, arm.speed: degrees, degrees per second.
    arm.heavy: Nm that arm, sleeve and a box of 2 kg need at this angle. The sleeve does not know if there is a box."""
    if LISTEN == "own":
        return own_rule(arm, share)
    if LISTEN == "muscle":
        return share / (1 - share) * arm.muscle
    if LISTEN == "movement":
        return share * arm.heavy if arm.speed > 10 else 0.0
    return share * arm.heavy                                  # "spring"


def own_rule(arm, share):
    """Experiment 9: write your own rule here. It starts as a copy of "movement", the rule to beat."""
    return share * arm.heavy if arm.speed > 10 else 0.0


def next_share(share, missing):
    """The help for the next lift. missing: degrees between the hand and the shelf at the end of this lift."""
    if AS_NEEDED and share > 0:                               # 0 stays 0: switched off
        return min(0.85, 0.85 * share + 0.02 * max(0.0, missing - 10))
    return share


hall = Hall(Supervisor(), panel, PEOPLE, GROUP, STRENGTH, HELP, LATE, FITTED, BATTERY)

while hall.step(help_now, next_share):
    panel.show(**hall.now())

panel.result(**hall.report())
hall.wait()
