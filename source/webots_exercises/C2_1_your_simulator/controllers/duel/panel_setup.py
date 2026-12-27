"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Number, Panel as CoursePanel, Plot, Value


class Panel(CoursePanel):
    """This exercise has two control panels: one for the two balls, one for the robot that is built in six steps.
    Both keep their runs in the same file. Each one shows and deletes only its own runs, and it does not take over
    the experiment and the prediction from the other one."""

    def use(self, *programs):
        super().use(*programs)
        mine = bool(self.parameters)                       # a run of the balls has values, a run of the robot has none
        self.others = [r for r in self.runs if bool(r.get("values")) != mine]
        self.runs = [r for r in self.runs if bool(r.get("values")) == mine]
        if self.session.data.get("title") != self.title:
            self.session.data.update(title=self.title, experiment=None, prediction="")
            self.session.save()

    def _save_runs(self):
        mine, self.runs = self.runs, self.others + self.runs
        super()._save_runs()
        self.runs = mine


SEMI = {"METHOD": "semi"}
HARD = {**SEMI, "K": 300000.0}
MIDDLE = {**SEMI, "K": 20000.0}
THROWN = {**HARD, "FLOOR": 0.02, "START_SPEED": -40.0}

panel = Panel(
    lecture="C2, part 1",
    title="Your simulator against Webots",
    text="Two balls fall from 1 metre. The **grey** one is moved by Webots. The **orange** one is moved by a simulator of ten lines, the function **step** in duel.py. "
         "As delivered, its settings are bad. Find out why, and repair it.",
    delivered={"METHOD": "explicit", "DT": 0.004, "K": 2000.0, "D": 0.0, "START_SPEED": 0.0, "FLOOR": 10.0},
    parameters=[
        Choice("METHOD", "Which speed moves the ball?", {"explicit": "the old speed", "semi": "the new speed"},
               help="The old speed: explicit Euler method. The new speed: first the speed changes, then the ball moves with it (semi-implicit Euler method)."),
        Number("DT", "Time step of your simulator", 0.0005, 0.02, step=0.0005, unit="s", help="Webots uses 0.004 s."),
        Number("K", "Stiffness of the floor", 1000.0, 400000.0, step=1000.0, unit="N/m", help="1 mm deeper in the floor: the floor pushes with K / 1,000 newtons more."),
        Number("D", "Damping of the contact", 0.0, 400.0, step=1.0, unit="Ns/m", help="It takes energy out of the bounce. Much damping needs smaller time steps: if the step is too long, the ball trembles on the floor."),
        Number("START_SPEED", "Speed at the start", -60.0, 10.0, step=1.0, unit="m/s", help="For both balls. Upwards is positive, so a negative speed throws them down."),
        Number("FLOOR", "Thickness of the floor under your ball", 0.02, 10.0, step=0.02, unit="m", help="The floor under the ball of Webots is always 0.1 m thick."),
    ],
    experiments=[
        Experiment("As delivered", "The floor of the orange ball takes no energy out of the bounce (D = 0). The ball starts at 1 m. How high will it jump?", {},
                   answers=["Lower than 1 m", "To 1 m", "Higher than 1 m"], look="the orange curve. Compare the first jump with the next ones.",
                   after="Where does the energy come from? Look at the line below METHOD == \"explicit\" in duel.py: which speed moves the ball?"),
        Experiment("The new speed", "Now the new speed moves the ball, no longer the old one. Nothing else changes. And now?", SEMI,
                   answers=["Lower than 1 m", "To 1 m", "Higher than 1 m"], look="how deep the ball sinks into the floor. It has a radius of 10 cm.",
                   after="The jumps stay within 0.3% of 1 m. But how deep does the ball sink in? Would you call this a floor?"),
        Experiment("Harder floors", "First 10 times as stiff, then 150 times as stiff. A harder floor is more realistic, isn't it?",
                   [("K = 20,000", MIDDLE), ("K = 300,000", HARD)], answers=["The harder, the better", "Too hard is bad, too"],
                   look="the numbers beside the curve. The scale changes when a ball jumps higher.",
                   after="Calculate the limit of the time step, 2 / √(K / m), for both floors. The ball has 1 kg, and your step is 0.004 s."),
        Experiment("Smaller steps", "The hardest floor again, but with steps of 0.0005 s. How many more steps does your simulator need now?", {**HARD, "DT": 0.0005},
                   answers=["As many as before", "Twice as many", "Eight times as many"], after="Compare the column Steps with the run before."),
        Experiment("As high as Webots", "K = 20,000 again. Now find the damping D with which your ball jumps as high as the grey one. Is it nearer to 20 or to 100?",
                   [("D = 20", {**MIDDLE, "D": 20.0}), ("D = 100", {**MIDDLE, "D": 100.0})], answers=["Nearer to 20", "Nearer to 100"],
                   after="Try the middle, D = 60, under **Your own values**. It jumps too low? Then the next value is the middle between 20 and 60, and so on. A jump between 0.33 and 0.38 m is good enough."),
        Experiment("Thrown at 40 m/s", "The floor under your ball is only 2 cm thick now, and both balls are thrown down at 40 m/s. Can the ball miss the floor?",
                   [("DT = 0.004", {**THROWN, "DT": 0.004}), ("DT = 0.0005", {**THROWN, "DT": 0.0005})], answers=["With both steps", "Only with the long step", "Never"],
                   after="How far does the ball move in one step of 0.004 s? How thick are the floor and the lower half of the ball together?"),
        Experiment("Extra: build a robot in six steps", "In Webots, open the worlds step_1.wbt to step_6.wbt, one after the other. What will happen when you press play?", [],
                   task="Choose File > Open World and then worlds/step_1.wbt. These worlds have a control panel of their own."),
    ],
    live=[Value("yours", "Height of your ball", "m", 2), Value("webots", "Height of the ball of Webots", "m", 2), Value("speed", "Speed of your ball", "m/s", 1)],
    plots=[Plot("Height of the lowest point above the floor", [Line("yours", "your simulator", "act"), Line("webots", "Webots", "grey")], unit="m", marks=[(1.0, "start")])],
    results=[
        Value("end", "Your ball at the end"),
        Value("jump", "First jump", "m", 2),
        Value("webots_jump", "First jump of Webots", "m", 2),
        Value("deep", "Deepest in the floor", "mm", 0),
        Value("late", "Highest in the last 2 s", "m", 2),
        Value("steps", "Steps", "", 0),
    ],
    restart="reload",
)
