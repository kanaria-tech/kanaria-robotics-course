"""D5 - The first year at work.  A robot takes cups from a counter. Then something changes, and it has to learn again."""
import random
from controller import Supervisor
from canteen import CUPS, UNIT, WEEKS, grasped, make_cup, share, week_of
from my_alarm import my_alarm
from network import Network
from panel_setup import panel
from report import Report, exam_of_alarm

CHANGE = "blue cups"                          # what changes in week 13 (the list is in canteen.py, function situation)
LEARN = "never"                               # "never", "every week", "every 4 weeks" or "after an alarm"
ALARM = "limit"                               # "limit": more than LIMIT missed cups in one week. "mine": your rule in my_alarm.py
LIMIT = 15                                    # of the 100 cups of one week
KEEP = "missed"                               # which cups of the last 4 weeks it learns from: "any", "missed" (these first) or "grasped"
LABELS = 40                                   # so many cups each time, at most 160
OLD = 400                                     # so many pictures of the first day are mixed in. 0: only new ones
CAN_CHANGE = "all numbers"                    # "one number": only the last bias. It moves the hand to one side, and only in this canteen
GATE = False                                  # False: a new version goes to work without an exam. True: two exams decide
SEED = 1                                      # another number: another robot and another year
panel.use(globals())                          # the control panel in the browser may replace the numbers above

STEPS = 8000                                  # small changes in one learning again. Half of them use old pictures
NOTEBOOK = 160                                # so many cups from work are kept with their places, the newest ones
MAY_LOSE = 2                                  # exam 2: so many of 100 cups fewer than on the first day are allowed


def ring(missed):
    """Shall a person come and look at the robot?"""
    return my_alarm(list(missed)) if ALARM == "mine" else missed[-1] > LIMIT


def worth_keeping(cups, dice):
    """Chooses the cups from which the robot learns. With "any" and "missed" a person measures each of them. With "grasped" the
    robot takes the places from its hand."""
    cups = dice.sample(cups, len(cups))       # in random order
    if KEEP == "missed":
        cups.sort(key=lambda cup: cup.held)   # the missed ones first
    if KEEP == "grasped":
        cups = [cup for cup in cups if cup.held]
    return cups[:min(LABELS, NOTEBOOK)]       # more than the notebook holds would be lost before the training


def learn_again(network, new, old, dice):
    """Gives back a new version. The old one stays as it is."""
    version = network.copy()
    if CAN_CHANGE == "one number":
        version.last_bias += sum(cup.place - network.place(cup.picture) for cup in new) / len(new) / UNIT
        return version
    for _ in range(STEPS):
        version.learn(dice.choice(old if old and dice.random() < 0.5 else new))
    return version


def exams(old, new, today):
    """May the new version work here, and in the nine other canteens? The cups of both exams were not used for learning."""
    here = share(new, today) > share(old, today)
    there = share(new, first_day_exam) >= first_result - MAY_LOSE             # there every week is like the first day
    return here, here and there


robot = Supervisor()
robot.step(1)
dice = random.Random(SEED)
first_day = [make_cup(dice) for _ in range(400)]                # with these pictures the robot has learned its work
first_day_exam = [make_cup(dice) for _ in range(200)]           # and with these it was tested
network = Network(dice)
for step in range(60 * 400):
    network.learn(dice.choice(first_day))

first_result = share(network, first_day_exam)
others = network                              # the version at work in the nine other canteens
elsewhere = random.Random(2000 + SEED)
other_cups = [make_cup(elsewhere) for _ in range(9 * CUPS)]     # one week in the nine others, 100 dry cups each. No exam uses these cups

year = random.Random(1000 + SEED)             # the same cups for all your experiments with this SEED
notebook, last_weeks, missed = [], [], []
report = Report(panel, first_day_exam, first_result, first_result - MAY_LOSE if GATE else None, other_cups)
for week in range(1, WEEKS + 1):
    cups = week_of(year, CHANGE, week)
    for cup in cups:
        cup.held, cup.week = grasped(network, cup), week
    missed.append(sum(not cup.held for cup in cups))
    last_weeks = [cup for cup in last_weeks if cup.week > week - 4] + cups    # older cups are given up
    alarm = ring(missed)
    report.week(week, cups, network, others, alarm)
    if alarm:
        missed = []                           # somebody has looked, and the counting starts again

    if {"never": False, "every week": True, "every 4 weeks": week % 4 == 0, "after an alarm": alarm}[LEARN]:
        today = dice.sample(cups, 50) if GATE else []           # half of the newest week is kept for the exam
        free = [cup for cup in last_weeks if cup not in today]  # a cup of an exam is never used for learning
        if CAN_CHANGE == "one number":
            free = [cup for cup in free if cup.week == week]    # older cups may be from before the change
        chosen = worth_keeping(free, dice)
        if chosen:
            last_weeks = [cup for cup in last_weeks if cup not in today + chosen]            # and no cup is measured twice
            notebook = (notebook + chosen)[-NOTEBOOK:] if CAN_CHANGE == "all numbers" else chosen
            version = learn_again(network, notebook, first_day[:OLD], dice)
            here, there = exams(network, version, today) if GATE else (True, True)
            there = there and CAN_CHANGE == "all numbers"       # one moved number belongs to this one camera
            report.learned(week, chosen, notebook, today, network, version, here, there, KEEP)
            network, others = version if here else network, version if there else others
            missed = []
        else:
            report.no_cups(week)              # there is nothing to learn from, for example no grasped cup
    if robot.step(1) == -1:
        break

panel.result(**report.end(network, others, CHANGE, exam_of_alarm(ring)))
