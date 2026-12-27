"""Counts, prints, and sends everything to the control panel. You do not need to change this file."""
import json
import random
from canteen import CHANGE_WEEK, COUNTER, CUPS, WEEKS, make_cup, right_place, share, situation

WEEK = 0.35                                   # seconds for one week, so that you can watch the year. "Fast" does not wait
SECONDS = 15                                  # so long a person needs to measure where one cup stands (our assumption)


class Report:
    def __init__(self, panel, first_day_exam, first_result, needed, other_cups):
        """needed: what a new version must reach in exam 2, or None if there are no exams"""
        self.panel, self.first_day_exam, self.needed = panel, first_day_exam, needed
        self.nine = [other_cups[i:i + CUPS] for i in range(0, len(other_cups), CUPS)]         # each of the nine others has 100 cups of its own
        self.missed, self.alarms, self.versions, self.notebook, self.words = [], [], [], [], ""
        self.measured = self.elsewhere = self.slipped = 0
        if getattr(panel, "robot", None):
            panel.robot.pace = WEEK
        print(f"First day: the robot grasps {first_result:g} of 100 dry cups.")

    def week(self, week, cups, network, others, alarm):
        """At the end of every week."""
        self.missed.append(sum(not cup.held for cup in cups))
        slipped = sum(not cup.held and right_place(network, cup) for cup in cups)
        self.slipped += slipped
        self.others = [share(others, hundred) for hundred in self.nine]                       # every week there is like the first day, with the same cups
        self.elsewhere += round(sum(100 - result for result in self.others))
        self.here = share(network, cups)
        if alarm:
            self.alarms.append(week)
        self.words = f"Week {week}: {self.missed[-1]} of 100 cups missed" + (f", {slipped} of them {'was' if slipped == 1 else 'were'} wet and slipped." if slipped else ".") \
                     + (" Alarm: somebody should look." if alarm else "")
        self.panel.show(week=week, missed=self.missed[-1], old=share(network, self.first_day_exam), today=self.here, version=1 + sum(v["here"] for v in self.versions))
        self.send(week, cups, network)

    def learned(self, week, chosen, notebook, today, network, version, here, there, keep):
        """After the robot has learned again."""
        self.measured += (0 if keep == "grasped" else len(chosen)) + len(today)
        self.notebook = notebook
        old = [share(network, self.first_day_exam), share(version, self.first_day_exam)]
        self.versions.append({"week": week, "here": here, "there": there, "old": old, "needed": self.needed,
                              "today": [share(network, today), share(version, today)] if today else None})
        self.send_again()                                       # the card "At the counter" shows the new version at once
        colours = ", ".join(f"{sum(c.colour == name for c in chosen)} {name}" for name in ("red", "blue"))
        print(f"Week {week}: learned from {len(chosen)} new cup{'s' * (len(chosen) != 1)} ({colours}). Dry cups of the first day: {old[0]:g} -> {old[1]:g} of 100"
              + (f", needed for exam 2: {self.needed:g}" if self.needed is not None else "")
              + ". The new version goes " + ("to all ten canteens." if there else "to work here only." if here else "nowhere."))

    def no_cups(self, week):
        """It should learn, but the rule has found no cup for it."""
        words = "There is no cup to learn from, so there is no new version, and nobody measures anything."
        self.words += " " + words
        self.send_again()
        print(f"Week {week}: {words}")

    def end(self, network, others, change, exam):
        """The line under the run, and the values for the table. The versions at the end are tested with new dry cups."""
        dice = random.Random(77)
        blue = share(network, [make_cup(dice, blue=1.0) for _ in range(200)])
        here = share(network, [make_cup(dice, **situation(change, WEEKS)) for _ in range(9 * CUPS)])          # new cups like those of week 40
        there = sum(share(others, hundred) for hundred in self.nine) / len(self.nine)
        wrong = sum(w < CHANGE_WEEK or change == "nothing" for w in self.alarms)
        print(f"The year: {sum(self.missed)} of {WEEKS * CUPS} cups missed, {self.slipped} of them wet and slipped. The version at the end grasps {here:.0f} of 100 new dry cups here, "
              f"{there:.0f} of 100 on average in the nine other canteens, and {blue:.0f} of 100 blue ones. {len(self.alarms)} alarm{'s' * (len(self.alarms) != 1)}, {wrong} of them although nothing had changed. "
              f"A person measured {self.measured} cups ({self.measured * SECONDS / 60:.0f} minutes).")
        result = {"missed": sum(self.missed), "here": here, "others": there, "elsewhere": self.elsewhere, "blue": blue, "alarms": len(self.alarms), "false": wrong,
                  "measured": self.measured}
        quiet, noticed, wait = exam
        print(f"Your alarm in 200 invented quiet years: {200 * quiet:.0f} false alarms, that is {quiet:.1f} in a year. With a few blue cups it rings within ten weeks in {noticed:g} of 100 cases"
              + (f", in these cases after {wait:.1f} weeks on average. In {100 - noticed:g} of 100 cases it stays silent for all ten weeks." if wait else "."))
        result.update(quiet=quiet, noticed=noticed)
        return result

    def send(self, week, cups, network):
        """For the card "At the counter"."""
        few = []
        for c in cups[:12]:
            hand = network.place(c.picture)
            few.append({"picture": [round(v + COUNTER[i // 16], 3) for i, v in enumerate(c.picture)], "place": round(c.place, 1), "hand": round(hand, 1), "colour": c.colour, "wet": c.wet,
                        "ok": c.held, "beside": 0 if right_place(network, c) else round(abs(hand - c.place), 1)})
        self.news = {"t": "counter", "week": week, "missed": self.missed, "cups": few, "here": self.here, "others": self.others}
        self.send_again()

    def send_again(self):
        if getattr(self.panel, "robot", None):
            colours = {name: sum(c.colour == name for c in self.notebook) for name in ("red", "blue")}
            self.panel.robot.keep = json.dumps(dict(self.news, alarms=self.alarms, versions=self.versions, notebook=colours, measured=self.measured, words=self.words))
            self.panel.robot.wwiSendText(self.panel.robot.keep)


def exam_of_alarm(ring, years=200):
    """Tries the alarm in invented years, which are the same for every rule. The shares are measured: a healthy robot misses 2 of 100 cups,
    11 in a wet week, and 5 more if a few cups are blue."""
    dice = random.Random(5)

    def invented(weeks, more):
        shares = [(0.11 if dice.random() < 1 / 6 else 0.02) + more for _ in range(weeks)]
        return [sum(dice.random() < p for _ in range(CUPS)) for p in shares]
    quiet_years = [invented(WEEKS, 0.0) for _ in range(years)]
    with_blue_cups = [invented(10, 0.047) for _ in range(years)]

    def alarms(year):
        weeks, missed = [], []
        for week, number in enumerate(year, 1):
            missed.append(number)
            if ring(missed):
                weeks.append(week)
                missed = []                   # the list begins again, as in the canteen
        return weeks
    false = sum(len(alarms(year)) for year in quiet_years)
    waits = [weeks[0] for weeks in map(alarms, with_blue_cups) if weeks]
    return false / years, 100 * len(waits) / years, sum(waits) / len(waits) if waits else None
