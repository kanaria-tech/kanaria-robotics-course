"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Panel as CoursePanel, Plot, Value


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


panel = Panel(
    lecture="C2, part 1",
    title="Build a robot in six steps",
    text="Six worlds show the robot of the lecture while it is being built. A world is a text file: open it in a **text editor** beside Webots, and look for the comments "
         "“step 1”, “step 2” and so on. A referee measures what happens in the first 6 seconds.",
    experiments=[
        Experiment("A box with a colour", "The box is 5 cm above the floor, and this world has gravity. What does the box do?", {"world": "step_1.wbt"},
                   answers=["It falls", "It stays in the air"], after="The simulator only draws it. What is missing in the file? Compare it with step_2.wbt."),
        Experiment("Mass and a collision shape", "Now the box weighs 2.5 kg. It has a collision shape, and the floor has one, too. What happens?", {"world": "step_2.wbt"},
                   answers=["It falls and lies on the floor", "It falls through the floor", "It stays in the air"], after="Which two words in the file make the difference? Look for **physics** and **boundingObject**."),
        Experiment("Wheels and motors", "Two wheels, each with a motor, and a smooth ball at the back. Does the robot drive?", {"world": "step_3.wbt"},
                   answers=["Yes", "No"], look="the last line of the robot in the file: controller.", after="Moved after 1 s: a fraction of a millimetre. A robot that creeps away while it stands has a problem with its contacts."),
        Experiment("A sensor", "The orange “eye” at the front measures distances. What is different when you press play?", {"world": "step_4.wbt"},
                   answers=["Nothing", "The robot drives"], after="Who would have to read the sensor?"),
        Experiment("A program", "The program first_drive.py turns the wheels at 6 rad/s. A wheel has a radius of 0.055 m. How long does the robot need for 1 metre?", {"world": "step_5.wbt"},
                   answers=["About 1 s", "About 3 s", "About 10 s"], after="Calculate: 1 / (6 · 0.055). Why does the simulation need a little longer?"),
        Experiment("A wall", "The program stops the wheels when the eye sees 0.30 m or less. At which distance does the robot stand still?", {"world": "step_6.wbt"},
                   answers=["Exactly 0.30 m", "A little less", "A little more"], after="How far does the robot drive between two looks (0.016 s)? And how long does it take to brake?"),
        Experiment("Change the file", "Make one change in step_6.wbt and predict what it does.", [("Load step_6.wbt again", {"world": "step_6.wbt"})],
                   look="Three ideas are in the README: another axis for the left wheel, a floor without a collision shape, a sandwich of 1 kg.",
                   after="Take the change back before you try the next one. If the world does not load, the console of Webots names the line with the mistake."),
    ],
    live=[Value("way", "Way forwards", "m", 2), Value("speed", "Speed", "m/s", 2), Value("height", "Body above the floor", "cm", 1)],
    plots=[Plot("Way forwards", ["way"], unit="m"), Plot("Lower side of the body above the floor", ["height"], unit="cm")],
    results=[Value("end", "The robot"), Value("height", "Body above the floor", "cm", 1), Value("second", "Moved after 1 s", "mm", 1),
             Value("metre", "Time for 1 m", "s", 2), Value("gap", "From the sensor to the wall", "m", 2)],
    restart="reload",
)
