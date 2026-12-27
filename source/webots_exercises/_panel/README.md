# The control panel of the exercises

For the people who build the exercises. Students do not get this folder.

A student opens the world, and a page opens in the browser: what the exercise is about, the experiments with "Predict first",
sliders and switches, live values, a map or a plot, and a table that compares all runs. The page talks to the running program
through Webots. No installation, no network, no library.

| File | What it is |
| --- | --- |
| `panel.py` | Master copy. The program of the robot imports it |
| `course_panel/course_panel.html` | Master copy of the page. It is the same for all exercises |
| `without_webots/start.py`, `without_webots/controller.py` | Master copies for exercises that need no Webots |
| `copy_panel.py` | Copies all of them into the exercises, checks that the copies are identical and that the delivered values are right |

Never change a copy inside an exercise. Change the master copy, run `python3 copy_panel.py`, then `python3 copy_panel.py --check`.
If you change the messages between `panel.py` and the page, raise `VERSION` in both. Browsers then load the new page.

## A complete example

`controllers/cart/cart.py`:

```python
"""Drive to the wall and stop in front of it."""
from controller import Supervisor
from panel_setup import panel

GAIN = 2.0               # how strong is the reaction?
STOP = 0.30              # metres in front of the wall
panel.use(globals())     # the control panel in the browser may replace the numbers above

robot = Supervisor()
motor, eye = robot.getDevice("motor"), robot.getDevice("eye")
motor.setPosition(float("inf"))
eye.enable(10)
while robot.step(10) != -1 and robot.getTime() < 5:
    distance = eye.getValue()
    speed = GAIN * (distance - STOP)
    motor.setVelocity(speed)
    panel.show(distance=distance, speed=speed)
panel.result(error=100 * (distance - STOP))
```

`controllers/cart/panel_setup.py`:

```python
"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Experiment, Number, Panel, Plot, Value

panel = Panel(
    lecture="A2, part 1",
    title="Stop in front of the wall",
    text="A cart drives to a wall and has to stop **30 cm** in front of it.",
    delivered={"GAIN": 2.0, "STOP": 0.30},
    parameters=[
        Number("GAIN", "Strength of the reaction", 0.0, 20.0, step=0.5, unit="1/s", live=True),
        Number("STOP", "Stop in front of the wall", 0.1, 1.0, step=0.05, unit="m"),
    ],
    experiments=[
        Experiment("As delivered", "Will it stop in time?", {}, answers=["Yes", "No"]),
        Experiment("Stronger", "What does a stronger reaction change?", [{"GAIN": 5.0}, {"GAIN": 15.0}],
                   after="Which of the two curves would you like to sit in?"),
    ],
    live=[Value("distance", "Distance to the wall", "m", 2), Value("speed", "Speed", "m/s", 2)],
    plots=[Plot("Distance to the wall", ["distance"], unit="m", marks=[("STOP", "STOP")])],
    results=[Value("error", "Error at the end", "cm", 1)],
)
```

In the world: `supervisor TRUE` and `window "course_panel"` at the robot.

## The Python interface

**In the program**

| Call | Meaning |
| --- | --- |
| `panel.use(globals())` | Right after the constants. Replaces them by the values from the page |
| `panel.use(globals(), "../flock/flock.py")` | Some constants stand in the program of another robot |
| `follow(globals())` | `from panel import follow`: in that other program, right after its constants |
| `panel.show(name=value, ...)` | In the loop, as often as you like: live values, curves, map |
| `panel.result(name=value, ...)` | At the end: a new line in the table. `more=True`: the run goes on after it |
| `panel.draw("title of the map", [...])` | Replaces the drawing of a map, for example after the boxes were read from the world |
| `panel["NAME"]` | The present value of a parameter that stands in another program |

**`delivered={"GAIN": 2.0, "STOP": 0.30}`** in `Panel(...)`: all constants of the parameters, as they stand in the program that the
student gets. Students change the program. A button of an experiment must still do what it promises, so it takes everything that it
does not name from here. Write the same values as in the program: `copy_panel.py --check` compares them. "Back to the values in
the program" and "Run with these values" have nothing to do with `delivered`. Without `delivered` a button takes the rest from the
program, as in the first version of the kit.

**Parameters.** The first word is always the name of the constant, the second is the label.

| Parameter | For |
| --- | --- |
| `Number("N", "Label", low, high, step=0.1, unit="m", help="")` | A slider. Whole numbers if `low`, `high` and `step` are whole. `off="never"` adds a tick for `None` |
| `Numbers("N", "Label", parts=[("x", 0, 5, 0.1), ("y", 0, 5, 0.1)], unit="m")` | A tuple of numbers |
| `Switch("N", "Label")` | `True` or `False` |
| `Choice("N", "Label", ["calm", "wild"])` | One of a list. `{"calm": "Calm", ...}` gives the options better names |
| `Several("N", "Label", ["ant", "bee"])` | A list, any number of the options |

`live=True` for all of them: the value changes at once, while the robot runs. Use it only if the program reads the constant
again in every step.

**Experiments:** `Experiment(title, question, runs, answers=[...], look="", after="", task="")`

- `runs`: `{"NAME": value}` for one button, `{}` for the program as delivered, a list for several buttons. A button gets its own
  text with `("fresh data", {"SPEED": 1})`. `[]`: no button, for tasks in which the student writes code.
- An experiment sets the named values, **all others are as delivered**, also if the student has changed them in the program.
  "The rest as in experiment 3" has to be written out.
- `{"world": "young_bed.wbt"}` opens another world of the same exercise. This world needs a panel too.
- `look`: what to watch. `after`: a question or a hint that appears with the result. Never put the answer into `question`.

**What is shown:** `Value(name, label, unit, digits, plus=False)`, `Plot(title, ["name", ...], unit, y=(low, high), marks=[(0.5, "limit")])`,
`Line(name, label, colour)`, `Map(title, x=(low, high), y=(low, high), tracks=[Track("x", "y", "Robot")], drawing=[...])` with
`line(points, colour, width)`, `box(x, y, width, height, colour, angle)`, `circle(x, y, radius, colour)`, `text(x, y, "words")`.
Colours: `sense`, `think`, `act`, `power`, `ok`, `grey`, `ink`. The words in `text`, `look` and `after` may have `**bold**`.

- `Value(..., plus=True)`: a positive number gets a plus sign, for changes and for things that lie on one of two sides.
- `Map(..., bar=5)`: the scale bar is 5 units long. `bar=False`: no scale bar. Without `bar` it is 1, 2 or 5 (10, 20, 50 ...) units
  long, and never longer than a quarter of the map.
- `Diagram(title, x=(low, high), y=(low, high), across="Height in m", up="Braking in m/s²", tracks=[], drawing=[])`: like `Map`, but
  for two values that are not places. It has axes with numbers and no scale bar, and both axes have a scale of their own.
- A map without `tracks` looks the same for every run, so the table has no column "Curve" for it.
- A value `None` in `panel.show` makes a gap in a curve or a track.

**Panel(..., restart="reset")** is quick, and all restarts are equal. But Webots starts the program one time step later than after
opening the world, so the last digit can differ. `restart="reload"` loads the world again and is always exactly the same. Take it
if the world loads within about two seconds, or if the program moves or changes objects that a reset does not put back.

## Exercises without Webots

An exercise without the folder `worlds` runs without Webots (A0, D0, D5). `copy_panel.py` gives it two more files: `start.py` starts
the program and opens the page, `controller.py` takes the place of the robot of Webots. The student starts `python3 start.py`. The
page does not speak of Webots then. The program looks like all others: `robot = Supervisor()`, and `robot.step(1)` for each step.

- `Panel(..., clock=Clock("week", "weeks of work", last=40))`: what one step is. The page shows "week 12" and not "12.0 s".
- `Panel(..., busy="Learning again needs a moment.")`: this sentence is on the page when the program is silent for some seconds.
- `panel.robot.pace = 0.1`: seconds for one step, so that one can watch. "Fast" does not wait.
- `panel.robot.keep = text`: the last message for an extra card. A page that is opened later gets it.
- A file `*.js` next to `start.py` is put at the end of the page: a place for an extra card (see `D0_sixteen_pixels/inside.js`).

## Checklist for one exercise

1. `python3 copy_panel.py --new C3_2_how_sure` puts the files in and writes a draft of `panel_setup.py`: all constants, and the
   experiments from the table in the README. If there are several controllers, add the name of the one that gives the result.
2. **World:** the robot of this controller needs `supervisor TRUE` and `window "course_panel"`. In worlds with several robots only
   one robot gets the window. If a script `source/<lecture>/*make_webots_world.py` makes the world, it needs the same change.
   If things move slowly in the world, read "Bodies fall asleep" below.
3. **Program:** `from panel_setup import panel`, then `panel.use(globals())` after the last constant and before the first use of one.
   Other files must not import the constants from the program. Give them the value (see `Pilot(robot, DELAY)` in B1_1).
4. Make a constant from each number that an experiment changes in the middle of the code, so that every experiment has a button.
   The program must stay readable. It is what the student reads first.
5. `panel.show(...)` in the loop, `panel.result(**report(...))` at the end. Let the function that prints the result also return it.
   Programs that run for ever need an end (see `SECONDS` in A1). After it, `while robot.step(...) != -1` is not necessary.
6. **panel_setup.py:** replace every TODO. `delivered` has the values of the program. Limits: a student should be able to break the
   robot, but not Webots. Two to four answers per question. One map or one plot, at most two. Three live values are enough.
7. **README:** start (the panel opens, what if not), the panel, the same experiments with the same numbers. Copy the wording of A1 or B1_1.
8. `python3 copy_panel.py` and `python3 copy_panel.py --check`
9. `python3 ../../tools/test_panels.py --quick C3_2_how_sure` tests the page without Webots, in a few seconds: every button, every
   drawing, a narrow window, and the buttons after the program was changed. Do this first, and after every change of `panel_setup.py`.
10. `python3 ../../tools/test_panels.py C3_2_how_sure` tests the page and makes pictures in `work/panels/`. **Look at them.**
11. `python3 ../../tools/test_panels.py C3_2_how_sure --all` presses every experiment, prints the results and makes the pictures again.
    Compare the results with "What we measured" in the README, and correct the README.

The last line of the test says if the pictures in `work/panels/` are older than the exercise. `--world step_5.wbt` takes another
world than the first one of the alphabet.

`tools/test_panels.py --situations` tests the panel itself: crash, spelling mistake, pause, reset, two pages, Webots closed and
opened. Run it after each change of `panel.py` or of the page, and `tools/test_panels.py --quick` for all exercises.

## Good to know

- **Who wins?** Values from the page are used until Webots is closed. If the student changes the same constant in the program, the
  program wins, and the page says so. Only a button of an experiment always gives the values that it promises. The file of the
  student is never changed.
- **Bodies fall asleep.** Webots stops the calculation for a body that moves very slowly, and the body then stands still in the
  air or on a slope. A world with physics in which something creeps, tips slowly or hangs on a weak spring needs these two lines
  in `WorldInfo`: `physicsDisableLinearThreshold 0` and `physicsDisableAngularThreshold 0`.
- **Long runs.** A run keeps about 1,500 points. If it gets more, only points that the shape does not need are dropped: small
  circles, corners, peaks and gaps stay. `tools/test_panel_rows.py` tests this.
- **Checked values.** Each value from the page is checked for type and limits. An experiment outside of the limits is an error at
  the start, so that you notice it.
- **Results** are kept in `panel_results.json` in the folder of the exercise. Do not give this file out, `--check` finds it.
- **Opening the page.** Webots R2027a has no field `showWindow` any more, so `panel.py` opens the page in the browser, once until
  Webots is closed. `COURSE_PANEL_BROWSER=off` in the environment switches this off. The tools in `source/tools` do that.
- **`window "course_panel"` is necessary.** Without it Webots keeps the messages of the page for its own robot window. Robots from
  the Webots library often hide this field. A1 has a copy of the TurtleBot3 model with one more line in `protos/`.
- **Never send a message to a robot while a world is loading.** Webots R2027a crashes. The page is silent until the robot has spoken.
- **A paused simulation** cannot answer. The page says so and asks for play.
- **Long calculations** before the first `robot.step` look like a pause. Call `robot.step` once before them if they take more than
  two seconds.
